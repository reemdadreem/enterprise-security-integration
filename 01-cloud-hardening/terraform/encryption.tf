
# ==================================================
# STORAGE ENCRYPTION MANAGED IDENTITY
# ==================================================

resource "azurerm_user_assigned_identity" "storage_encryption" {
  name                = "id-peoplecore-storage-encryption"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name
}

# ==================================================
# CUSTOMER-MANAGED ENCRYPTION KEY
# ==================================================

resource "azurerm_key_vault_key" "storage" {
  name         = "key-peoplecore-storage"
  key_vault_id = azurerm_key_vault.hr.id

  # Hardware-backed cryptographic protection
  key_type = "RSA-HSM"
  key_size = 2048

  # Key lifecycle management
  expiration_date = "2027-12-10T00:00:00Z"

  key_opts = [
    "wrapKey",
    "unwrapKey"
  ]

  # Automated key rotation
  rotation_policy {
    automatic {
      time_before_expiry = "P30D"
    }

    expire_after         = "P1Y"
    notify_before_expiry = "P30D"
  }
}

# ==================================================
# LEAST-PRIVILEGE ROLE ASSIGNMENT
# ==================================================

resource "azurerm_role_assignment" "storage_encryption" {
  scope                = azurerm_key_vault.hr.id
  role_definition_name = "Key Vault Crypto Service Encryption User"
  principal_id         = azurerm_user_assigned_identity.storage_encryption.principal_id
}

# ==================================================
# STORAGE CUSTOMER-MANAGED KEY ASSOCIATION
# ==================================================

resource "azurerm_storage_account_customer_managed_key" "hr" {
  storage_account_id        = azurerm_storage_account.hr.id
  key_vault_id              = azurerm_key_vault.hr.id
  key_name                  = azurerm_key_vault_key.storage.name
  user_assigned_identity_id = azurerm_user_assigned_identity.storage_encryption.id

  depends_on = [
    azurerm_role_assignment.storage_encryption
  ]
}
