output "ecr_repository_url" {
  description = "Push your image here"
  value       = aws_ecr_repository.app.repository_url
}

output "alb_dns_name" {
  description = "Open http://<this> in a browser"
  value       = aws_lb.main.dns_name
}
