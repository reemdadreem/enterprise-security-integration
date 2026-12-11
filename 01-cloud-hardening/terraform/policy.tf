
# ==================================================
# STORAGE ACCOUNT SECURITY POLICY DEFINITION
# ==================================================

resource "azurerm_policy_definition" "storage_private" {
  name         = "require-private-storage"
  policy_type  = "Custom"
  mode         = "All"
  display_name = "Require private storage accounts"

  description = "Prevents storage accounts from enabling public network access."

  metadata = jsonencode({
    category = "Storage"
  })

  parameters = jsonencode({
    effect = {
      type = "String"

      allowedValues = [
        "Audit",
        "Deny",
        "Disabled"
      ]

      defaultValue = "Audit"
    }
  })

  policy_rule = jsonencode({
    "if" = {
      allOf = [
        {
          field  = "type"
          equals = "Microsoft.Storage/storageAccounts"
        },
        {
          field     = "Microsoft.Storage/storageAccounts/publicNetworkAccess"
          notEquals = "Disabled"
        }
      ]
    }

    "then" = {
      effect = "[parameters('effect')]"
    }
  })
}

# ==================================================
# STORAGE SECURITY POLICY ASSIGNMENT
# ==================================================

resource "azurerm_resource_group_policy_assignment" "storage_private" {
  name                 = "require-private-storage"
  resource_group_id    = azurerm_resource_group.hr.id
  policy_definition_id = azurerm_policy_definition.storage_private.id

  display_name = "PeopleCore Storage Security Guardrail"

  enforce = true

  parameters = jsonencode({
    effect = {
      value = "Deny"
    }
  })
}
