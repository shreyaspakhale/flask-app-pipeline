variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "ap-south-1"
}

variable "app_name" {
  description = "Application name used for resource names"
  type        = string
  default     = "flask-devsecops-app"
}

variable "image_tag" {
  description = "Image tag to deploy (use the Git commit SHA, ECR tags are immutable)"
  type        = string
  default     = "initial"
}

variable "desired_count" {
  description = "Number of running containers"
  type        = number
  default     = 2
}
