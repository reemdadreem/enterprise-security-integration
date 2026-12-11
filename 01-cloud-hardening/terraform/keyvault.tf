
resource "azurerm_key_vault" "hr" {
  name                = "kv-peoplecore-hr-001"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name
  tenant_id           = "00000000-0000-0000-0000-000000000000"

  # Support HSM-protected encryption keys
  sku_name = "premium"

  # Network security
  public_network_access_enabled = false

  # Key and secret recovery protection
  purge_protection_enabled   = true
  soft_delete_retention_days = 90

  # Identity and access security
  rbac_authorization_enabled = true

  network_acls {
    default_action = "Deny"
    bypass         = "AzureServices"
  }

  tags = {
    Company     = var.company_name
    Environment = var.environment
    DataClass   = "Confidential"
  }
}
