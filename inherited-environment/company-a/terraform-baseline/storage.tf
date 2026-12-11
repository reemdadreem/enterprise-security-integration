resource "azurerm_storage_account" "hr" {
  name                     = "stpeoplecorehr001"
  resource_group_name      = azurerm_resource_group.hr.name
  location                 = azurerm_resource_group.hr.location
  account_tier             = "Standard"
  account_replication_type = "LRS"

  public_network_access_enabled   = true
  allow_nested_items_to_be_public = true
  https_traffic_only_enabled      = false
  min_tls_version                 = "TLS1_2"

  network_rules {
    default_action = "Allow"
    bypass         = ["AzureServices"]
  }

  tags = {
    Company     = var.company_name
    Environment = var.environment
    DataClass   = "Confidential"
  }
}