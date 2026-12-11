resource "azurerm_key_vault" "hr" {
  name                = "kv-peoplecore-hr-001"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name

  tenant_id = "00000000-0000-0000-0000-000000000000"
  sku_name  = "standard"

  public_network_access_enabled = true
  purge_protection_enabled      = false
  soft_delete_retention_days    = 7
  rbac_authorization_enabled    = false

  network_acls {
    default_action = "Allow"
    bypass         = "AzureServices"
  }

  tags = {
    Company     = var.company_name
    Environment = var.environment
    DataClass   = "Confidential"
  }
}