#include <rclcpp/rclcpp.hpp>

#include <nav_msgs/msg/path.hpp>
#include <geometry_msgs/msg/twist.hpp>
#include <geometry_msgs/msg/pose_stamped.hpp>

#include <tf2_ros/transform_listener.h>
#include <tf2_ros/buffer.h>
#include <tf2_geometry_msgs/tf2_geometry_msgs.hpp>

#include <cmath>
#include <vector>
#include <iostream>

#include <tf2/utils.h>
#include <tf2/LinearMath/Quaternion.h>


class PathFollower : public rclcpp::Node
{
public:
    PathFollower() : Node("path_follower")
    {
        path_sub_ = this->create_subscription<nav_msgs::msg::Path>(
            "/a_star_path", 10,
            std::bind(&PathFollower::pathCallback, this, std::placeholders::_1));

        cmd_pub_ = this->create_publisher<geometry_msgs::msg::Twist>(
            "/cmd_vel", 10);

        timer_ = this->create_wall_timer(
            std::chrono::milliseconds(50),
            std::bind(&PathFollower::controlLoop, this));

        tf_buffer_ = std::make_unique<tf2_ros::Buffer>(this->get_clock());
        tf_listener_ = std::make_shared<tf2_ros::TransformListener>(*tf_buffer_);

        RCLCPP_INFO(this->get_logger(), "Path follower node started");
    }

private:
    /* -------------------- PARAMÈTRES -------------------- */
    double path_percentage_ = 0.3;   // % de points conservés
    double goal_tolerance_ = 0.05;   // m
    double linear_speed_  = 0.1;    // m/s
    double kp_ang_        = 1.2;     // gain angulaire
    //double kp_ang_        = 0.7;     // gain angulaire

    /* -------------------- ÉTAT -------------------- */
    bool path_approved_ = false;
    bool waiting_for_confirmation_ = false;

    /* -------------------- ROS -------------------- */
    rclcpp::Subscription<nav_msgs::msg::Path>::SharedPtr path_sub_;
    rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr cmd_pub_;
    rclcpp::TimerBase::SharedPtr timer_;

    std::unique_ptr<tf2_ros::Buffer> tf_buffer_;
    std::shared_ptr<tf2_ros::TransformListener> tf_listener_;

    /* -------------------- DONNÉES -------------------- */
    std::vector<geometry_msgs::msg::PoseStamped> waypoints_;
    size_t current_wp_ = 0;

    /* -------------------- CALLBACK PATH -------------------- */
    void pathCallback(const nav_msgs::msg::Path::SharedPtr msg)
    {
        stopRobot();

        waypoints_.clear();
        current_wp_ = 0;
        path_approved_ = false;
        waiting_for_confirmation_ = true;

        size_t total = msg->poses.size();
        size_t step = std::max<size_t>(1, static_cast<size_t>(1.0 / path_percentage_));

        for (size_t i = 0; i < total; i += step)
            waypoints_.push_back(msg->poses[i]);


            // Toujours ajouter le dernier point
        if (!msg->poses.empty())
        {
            if (waypoints_.empty() || waypoints_.back().pose.position.x != msg->poses.back().pose.position.x
            || waypoints_.back().pose.position.y != msg->poses.back().pose.position.y)
            {
            waypoints_.push_back(msg->poses.back());
            }
        }


        RCLCPP_INFO(this->get_logger(),
            "Nouveau path reçu : %zu points -> %zu retenus",
            total, waypoints_.size());

        int user_input = -1;
        std::cout << "\nNouveau path reçu.\n"
                  << "Taper 1 pour suivre le chemin, 0 pour annuler : ";
        std::cin >> user_input;

        if (user_input == 1)
        {
            path_approved_ = true;
            RCLCPP_INFO(this->get_logger(), "Path VALIDÉ par l'utilisateur");
        }
        else
        {
            waypoints_.clear();
            RCLCPP_WARN(this->get_logger(), "Path REFUSÉ par l'utilisateur");
        }

        waiting_for_confirmation_ = false;
    }

    /* -------------------- BOUCLE DE CONTRÔLE -------------------- */
    void controlLoop()
    {
        if (!path_approved_ || waiting_for_confirmation_)
        {
            stopRobot();
            return;
        }

        if (waypoints_.empty() || current_wp_ >= waypoints_.size())
        {
            stopRobot();
            return;
        }

        geometry_msgs::msg::TransformStamped tf;
        try
        {
            tf = tf_buffer_->lookupTransform(
                "map", "base_link", tf2::TimePointZero);
        }
        catch (tf2::TransformException &ex)
        {
            RCLCPP_WARN(this->get_logger(), "%s", ex.what());
            return;
        }

        double rx = tf.transform.translation.x;
        double ry = tf.transform.translation.y;

        /*
        tf2::Quaternion q(
            tf.transform.rotation.x,
            tf.transform.rotation.y,
            tf.transform.rotation.z,
            tf.transform.rotation.w);*/

        tf2::Quaternion q;
        tf2::fromMsg(tf.transform.rotation, q);

        double yaw = tf2::getYaw(q);

        auto &goal = waypoints_[current_wp_].pose.position;

        double dx = goal.x - rx;
        double dy = goal.y - ry;
        double dist = std::sqrt(dx * dx + dy * dy);

        if (dist < goal_tolerance_)
        {
            current_wp_++;
            return;
        }

        double target_yaw = std::atan2(dy, dx);
        double yaw_error = normalizeAngle(target_yaw - yaw);

        geometry_msgs::msg::Twist cmd;
        cmd.linear.x = linear_speed_;
        cmd.angular.z = kp_ang_ * yaw_error;

        cmd_pub_->publish(cmd);
    }

    /* -------------------- UTILS -------------------- */
    void stopRobot()
    {
        geometry_msgs::msg::Twist cmd;
        cmd_pub_->publish(cmd);
    }

    double normalizeAngle(double a)
    {
        while (a > M_PI) a -= 2.0 * M_PI;
        while (a < -M_PI) a += 2.0 * M_PI;
        return a;
    }
};

/* -------------------- MAIN -------------------- */
int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<PathFollower>());
    rclcpp::shutdown();
    return 0;
}
