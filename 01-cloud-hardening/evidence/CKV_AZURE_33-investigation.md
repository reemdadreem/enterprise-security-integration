# CKV_AZURE_33 Investigation

## Finding
Storage queue service logging flagged as noncompliant.

## Root Cause
Checkov version 3.4.3 evaluates the nested
queue_properties logging block within the
azurerm_storage_account resource.

The rule does not evaluate separate Azure Monitor
diagnostic settings.

## Investigation
Terraform validation identified that the nested
queue_properties block is deprecated and scheduled
for removal in AzureRM provider version 5.0.

## Remediation
Configured Azure Monitor diagnostic settings for:

- StorageRead
- StorageWrite
- StorageDelete

Logs are configured to be sent to a centralized
Log Analytics workspace with 90-day retention.

## Validation
Terraform configuration validation: PASSED
Checkov CKV_AZURE_33: FAILED
Scanner coverage limitation: CONFIRMED
Runtime log ingestion: NOT VERIFIED

## Disposition
Retain modern diagnostic settings.
Document scanner coverage limitation.
Pending runtime validation and exception review.

