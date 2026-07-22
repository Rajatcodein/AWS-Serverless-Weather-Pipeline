variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "openweather_api_key" {
  type = string
}

variable "ses_sender_email" {
  type = string
}

variable "default_receiver_email" {
  type = string
  default = "receiver@example.com"
}

variable "lambda_subnet_cidr" {
  type    = string
  default = "10.0.1.0/24"
}

variable "public_subnet_cidr" {
  type    = string
  default = "10.0.0.0/24"
}

variable "vpc_cidr" {
  type    = string
  default = "10.0.0.0/16"
}
