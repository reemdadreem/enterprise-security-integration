
# ==================================================
# CENTRALIZED LOG ANALYTICS WORKSPACE
# ==================================================

resource "azurerm_log_analytics_workspace" "security" {
  name                = "law-peoplecore-security"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name
  sku                 = "PerGB2018"
  retention_in_days   = 90

  tags = {
    Company     = var.company_name
    Environment = var.environment
    ManagedBy   = "Terraform"
  }
}

# ==================================================
# KEY VAULT DIAGNOSTIC SETTINGS
# ==================================================

resource "azurerm_monitor_diagnostic_setting" "keyvault" {
  name                       = "diag-keyvault-security"
  target_resource_id         = azurerm_key_vault.hr.id
  log_analytics_workspace_id = azurerm_log_analytics_workspace.security.id

  enabled_log {
    category = "AuditEvent"
  }
}

# ==================================================
# STORAGE BLOB DIAGNOSTIC SETTINGS
# ==================================================

resource "azurerm_monitor_diagnostic_setting" "storage_blob" {
  name                       = "diag-storage-blob"
  target_resource_id         = "${azurerm_storage_account.hr.id}/blobServices/default"
  log_analytics_workspace_id = azurerm_log_analytics_workspace.security.id

  enabled_log {
    category = "StorageRead"
  }

  enabled_log {
    category = "StorageWrite"
  }

  enabled_log {
    category = "StorageDelete"
  }
}

# ==================================================
# STORAGE QUEUE DIAGNOSTIC SETTINGS
# ==================================================

resource "azurerm_monitor_diagnostic_setting" "storage_queue" {
  name                       = "diag-storage-queue"
  target_resource_id         = "${azurerm_storage_account.hr.id}/queueServices/default"
  log_analytics_workspace_id = azurerm_log_analytics_workspace.security.id

  enabled_log {
    category = "StorageRead"
  }

  enabled_log {
    category = "StorageWrite"
  }

  enabled_log {
    category = "StorageDelete"
  }
}
