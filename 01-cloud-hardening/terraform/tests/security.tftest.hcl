
# ==================================================
# MOCK AZURE PROVIDER
# ==================================================

mock_provider "azurerm" {}

# ==================================================
# TEST 1: STORAGE ACCOUNT SECURITY
# ==================================================

run "validate_storage_security" {
  command = plan

  assert {
    condition = (
      azurerm_storage_account.hr.public_network_access_enabled == false
    )

    error_message = "Storage public network access must be disabled."
  }

  assert {
    condition = (
      azurerm_storage_account.hr.allow_nested_items_to_be_public == false
    )

    error_message = "Anonymous blob access must be prohibited."
  }

  assert {
    condition = (
      azurerm_storage_account.hr.https_traffic_only_enabled == true
    )

    error_message = "Storage must require HTTPS."
  }

  assert {
    condition = (
      azurerm_storage_account.hr.shared_access_key_enabled == false
    )

    error_message = "Shared Key authorization must be disabled."
  }
}

# ==================================================
# TEST 2: KEY VAULT SECURITY
# ==================================================

run "validate_key_vault_security" {
  command = plan

  assert {
    condition = (
      azurerm_key_vault.hr.public_network_access_enabled == false
    )

    error_message = "Key Vault public access must be disabled."
  }

  assert {
    condition = (
      azurerm_key_vault.hr.purge_protection_enabled == true
    )

    error_message = "Key Vault purge protection must be enabled."
  }

  assert {
    condition = (
      azurerm_key_vault.hr.rbac_authorization_enabled == true
    )

    error_message = "Key Vault must use RBAC authorization."
  }

  assert {
    condition = (
      azurerm_key_vault_key.storage.key_type == "RSA-HSM"
    )

    error_message = "Encryption key must be HSM-backed."
  }
}

# ==================================================
# TEST 3: PREVENTIVE POLICY GUARDRAILS
# ==================================================

run "validate_policy_guardrails" {
  command = plan

  assert {
    condition = (
      azurerm_resource_group_policy_assignment.storage_private.enforce == true
    )

    error_message = "Policy enforcement must be enabled."
  }

  assert {
    condition = (
      jsondecode(
        azurerm_resource_group_policy_assignment.storage_private.parameters
      ).effect.value == "Deny"
    )

    error_message = "Policy assignment must use the Deny effect."
  }

  assert {
    condition = (
      jsondecode(
        azurerm_policy_definition.storage_private.policy_rule
      )["if"].allOf[0].equals == "Microsoft.Storage/storageAccounts"
    )

    error_message = "Policy must target storage accounts."
  }

  assert {
    condition = (
      jsondecode(
        azurerm_policy_definition.storage_private.policy_rule
      )["if"].allOf[1].field == "Microsoft.Storage/storageAccounts/publicNetworkAccess"
    )

    error_message = "Policy must evaluate public network access."
  }

  assert {
    condition = (
      jsondecode(
        azurerm_policy_definition.storage_private.policy_rule
      )["if"].allOf[1].notEquals == "Disabled"
    )

    error_message = "Policy must identify noncompliant public access."
  }

  assert {
    condition = (
      jsondecode(
        azurerm_policy_definition.storage_private.policy_rule
      )["then"].effect == "[parameters('effect')]"
    )

    error_message = "Policy must reference the assigned effect."
  }
}