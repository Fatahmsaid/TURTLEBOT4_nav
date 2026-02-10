#include <rclcpp/rclcpp.hpp>
#include <sensor_msgs/msg/laser_scan.hpp>
#include <std_msgs/msg/float32.hpp>

using std::placeholders::_1;

class ScanDetect : public rclcpp::Node
{
public:
    ScanDetect() : Node("scan_detect")
    {
        scan_sub_ = this->create_subscription<sensor_msgs::msg::LaserScan>(
            "/scan", 10,
            std::bind(&ScanDetect::scanCallback, this, _1));

        min_pub_ = this->create_publisher<std_msgs::msg::Float32>(
            "/closest_obstacle", 10);

        RCLCPP_INFO(this->get_logger(), "scan_detect node started");
    }

private:
    rclcpp::Subscription<sensor_msgs::msg::LaserScan>::SharedPtr scan_sub_;
    rclcpp::Publisher<std_msgs::msg::Float32>::SharedPtr min_pub_;

    void scanCallback(const sensor_msgs::msg::LaserScan::SharedPtr msg)
    {
        float min_dist = msg->range_max;

        for (float r : msg->ranges)
        {
            if (std::isfinite(r) && r >= msg->range_min && r <= msg->range_max)
            {
                if (r < min_dist)
                    min_dist = r;
            }
        }

        std_msgs::msg::Float32 out;
        out.data = min_dist;
        min_pub_->publish(out);

        RCLCPP_DEBUG(this->get_logger(),
            "Closest obstacle: %.4f m", min_dist);
    }
};

int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<ScanDetect>());
    rclcpp::shutdown();
    return 0;
}
