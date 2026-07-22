output "vpc_id" {
  value = aws_vpc.main.id
}

output "lambda_function_name" {
  value = aws_lambda_function.weather_report.function_name
}

output "lambda_function_arn" {
  value = aws_lambda_function.weather_report.arn
}

output "cloudwatch_schedule_rule" {
  value = aws_cloudwatch_event_rule.daily.name
}
