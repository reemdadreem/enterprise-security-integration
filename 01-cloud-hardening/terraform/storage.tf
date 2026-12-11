
resource "azurerm_storage_account" "hr" {
  name                = "stpeoplecorehr001"
  resource_group_name = azurerm_resource_group.hr.name
  location            = azurerm_resource_group.hr.location
  account_tier        = "Standard"

  # Data resilience
  account_replication_type = "GRS"

  # Network and transport security
  public_network_access_enabled   = false
  allow_nested_items_to_be_public = false
  https_traffic_only_enabled      = true
  min_tls_version                 = "TLS1_2"

  # Identity and access security
  shared_access_key_enabled = false

  identity {
    type = "UserAssigned"

    identity_ids = [
      azurerm_user_assigned_identity.storage_encryption.id
    ]
  }

  # Network access restrictions
  network_rules {
    default_action = "Deny"
    bypass         = ["AzureServices"]
  }

  # Temporary delegated access policy
  sas_policy {
    expiration_period = "0.01:00:00"
    expiration_action = "Log"
  }

  # Data protection and recovery
  blob_properties {
    delete_retention_policy {
      days = 14
    }

    container_delete_retention_policy {
      days = 14
    }
  }

  # CMK configuration is managed separately
  lifecycle {
    ignore_changes = [
      customer_managed_key
    ]
  }

  # Logging is managed in monitoring.tf
  # using Azure Monitor diagnostic settings.

  tags = {
    Company     = var.company_name
    Environment = var.environment
    DataClass   = "Confidential"
  }
}
