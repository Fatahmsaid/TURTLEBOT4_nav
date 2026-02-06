#include <rclcpp/rclcpp.hpp>
#include <nav_msgs/msg/occupancy_grid.hpp>
#include <geometry_msgs/msg/pose_stamped.hpp>
#include <geometry_msgs/msg/point_stamped.hpp>


#include <tf2_ros/buffer.h>
#include <tf2_ros/transform_listener.h>

#include <vector>
#include <cmath>

using std::placeholders::_1;

class SimpleExplorer : public rclcpp::Node
{
public:
    SimpleExplorer()
    : Node("simple_explorer"),
      tf_buffer_(this->get_clock()),
      tf_listener_(tf_buffer_)
    {
        map_sub_ = this->create_subscription<nav_msgs::msg::OccupancyGrid>(
            "/map", 10, std::bind(&SimpleExplorer::mapCallback, this, _1));

        goal_pub_ = this->create_publisher<geometry_msgs::msg::PoseStamped>(
            "/move_base_simple/goal", 10);
            
        point_pub_ = this->create_publisher<geometry_msgs::msg::PointStamped>(
    		"/goal_point", 10);


        timer_ = this->create_wall_timer(
            std::chrono::milliseconds(200),
            std::bind(&SimpleExplorer::loop, this));

        RCLCPP_INFO(this->get_logger(), "Simple frontier explorer started");
    }

private:
    // ================= ROS =================
    nav_msgs::msg::OccupancyGrid::SharedPtr map_msg_;
    std::vector<int8_t> inflated_map_;

    rclcpp::Subscription<nav_msgs::msg::OccupancyGrid>::SharedPtr map_sub_;
    rclcpp::Publisher<geometry_msgs::msg::PoseStamped>::SharedPtr goal_pub_;
    rclcpp::Publisher<geometry_msgs::msg::PointStamped>::SharedPtr point_pub_;
    rclcpp::TimerBase::SharedPtr timer_;

    tf2_ros::Buffer tf_buffer_;
    tf2_ros::TransformListener tf_listener_;

    // ================= PARAMS =================
    const int8_t UNKNOWN = -1;
    const int SEUIL = 50;
    const double robot_radius_ = 0.3;
    const double goal_tolerance_ = 0.15;

    // ================= STATE =================
    enum class State { SEARCH, MOVING, WAITING };
    State state_ = State::SEARCH;

    geometry_msgs::msg::PoseStamped current_goal_;
    rclcpp::Time wait_start_;

    // ================= MAP =================
    void mapCallback(const nav_msgs::msg::OccupancyGrid::SharedPtr msg)
    {
        map_msg_ = msg;
        inflateMap();
    }

    int index(int x, int y) const
    {
        return y * map_msg_->info.width + x;
    }

    bool isValid(int x, int y) const
    {
        return x >= 0 && y >= 0 &&
               x < (int)map_msg_->info.width &&
               y < (int)map_msg_->info.height;
    }

    bool isFree(int x, int y) const
    {
    
        // Vérification des bornes
    	if (!map_msg_ || x < 0 || y < 0 || x >= static_cast<int>(map_msg_->info.width) || y >= static_cast<int>(map_msg_->info.height)){
        	return false;}
        int v = inflated_map_[index(x, y)];
        return v >= 0 && v < SEUIL;
    }

/*
    bool hasUnknownNeighbor(int x, int y) const
    {
        for (int dx = -1; dx <= 1; dx++)
        for (int dy = -1; dy <= 1; dy++)
        {
            if (dx == 0 && dy == 0) continue;
            int nx = x + dx;
            int ny = y + dy;
            if (!isValid(nx, ny)) continue;

            if (map_msg_->data[index(nx, ny)] == UNKNOWN)
                return true;
        }
        return false;
    }
*/

    bool hasUnknownNeighbor(int x, int y) const
{
    if (!map_msg_) return false;

    for(int dx=-1; dx<=1; dx++)
    for(int dy=-1; dy<=1; dy++)
    {
        if(dx==0 && dy==0) continue;

        int nx = x + dx;
        int ny = y + dy;

        if(!isValid(nx, ny)) continue;

        int neighbor_val = inflated_map_[index(nx, ny)];

        // frontier = au moins un voisin qui n'est pas libre dans map inflatée
        //if(neighbor_val < 0 || neighbor_val >= SEUIL)
        if(neighbor_val < 0)
            return true;
    }

    return false;
}


    // ================= INFLATION =================
    void inflateMap()
    {
        inflated_map_ = map_msg_->data;

        int w = map_msg_->info.width;
        int h = map_msg_->info.height;
        int cells =
            static_cast<int>(robot_radius_ / map_msg_->info.resolution);

        for (int y = 0; y < h; y++)
        for (int x = 0; x < w; x++)
        {
            if (map_msg_->data[index(x, y)] < SEUIL) continue;

            for (int dy = -cells; dy <= cells; dy++)
            for (int dx = -cells; dx <= cells; dx++)
            {
                int nx = x + dx;
                int ny = y + dy;
                if (!isValid(nx, ny)) continue;

                if (dx*dx + dy*dy <= cells*cells)
                    inflated_map_[index(nx, ny)] = 100;
            }
        }
    }

    // ================= TF =================
    bool getRobotPose(double &x, double &y)
    {
        try
        {
            auto tf = tf_buffer_.lookupTransform(
                "map", "base_link", tf2::TimePointZero);

            x = tf.transform.translation.x;
            y = tf.transform.translation.y;
            return true;
        }
        catch (...)
        {
            return false;
        }
    }

    bool goalReached()
    {
        double rx, ry;
        if (!getRobotPose(rx, ry)) return false;

        double dx = rx - current_goal_.pose.position.x;
        double dy = ry - current_goal_.pose.position.y;
        return std::hypot(dx, dy) <= goal_tolerance_;
    }

    // ================= MAIN LOOP =================
    void loop()
    {
        if (!map_msg_) return;

        if (state_ == State::MOVING)
        {
            if (goalReached())
            {
                RCLCPP_INFO(this->get_logger(), "Goal atteint -> pause");
                state_ = State::WAITING;
                wait_start_ = now();
            }
            return;
        }

        if (state_ == State::WAITING)
        {
            if ((now() - wait_start_).seconds() >= 5.0)
            {
                state_ = State::SEARCH;
            }
            return;
        }

        searchAndPublish();
    }

    // ================= FRONTIER SEARCH =================
    void searchAndPublish()
    {
        int w = map_msg_->info.width;
        int h = map_msg_->info.height;

        for (int y = 0; y < h; y++)
        for (int x = 0; x < w; x++)
        {
            if (!isFree(x, y)) continue;
            if (!hasUnknownNeighbor(x, y)) continue;

            publishGoal(x, y);
            state_ = State::MOVING;
            return;
        }

        RCLCPP_INFO(this->get_logger(), "Exploration terminée ");
    }

    // ================= GOAL =================
    void publishGoal(int mx, int my)
    {
        current_goal_.header.frame_id = "map";
        current_goal_.header.stamp = now();

        current_goal_.pose.position.x =
            mx * map_msg_->info.resolution +
            map_msg_->info.origin.position.x;

        current_goal_.pose.position.y =
            my * map_msg_->info.resolution +
            map_msg_->info.origin.position.y;

        current_goal_.pose.orientation.w = 1.0;

        goal_pub_->publish(current_goal_);
        
        
        // --- Nouvelle publication PointStamped ---
        geometry_msgs::msg::PointStamped pt_msg;
        pt_msg.header.frame_id = "map";
        pt_msg.header.stamp = now();
        pt_msg.point.x = current_goal_.pose.position.x;
        pt_msg.point.y = current_goal_.pose.position.y;
        pt_msg.point.z = 0.0; // optionnel si tu veux rester en 2D

        point_pub_->publish(pt_msg);
        
        int temp = inflated_map_[index(mx, my)];

        RCLCPP_INFO(this->get_logger(),
            "Nouveau goal (%d, %d) -> frontière simple, et valeur du goal : %d ", mx, my,temp);
    }
};

int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<SimpleExplorer>());
    rclcpp::shutdown();
    return 0;
}

