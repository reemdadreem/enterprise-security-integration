resource "azurerm_resource_group" "hr" {
  name     = "rg-${var.company_name}-${var.environment}"
  location = var.location

  tags = {
    Company     = var.company_name
    Environment = var.environment
    ManagedBy   = "Terraform"
    DataClass   = "Confidential"
  }
}