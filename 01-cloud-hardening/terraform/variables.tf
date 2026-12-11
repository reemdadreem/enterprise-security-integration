variable "location" {
  description = "Azure deployment region"
  type        = string
  default     = "eastus"
}

variable "company_name" {
  description = "Acquired company identifier"
  type        = string
  default     = "peoplecore"
}

variable "environment" {
  description = "Workload environment"
  type        = string
  default     = "prod"
}