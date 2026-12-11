
# ==================================================
# VIRTUAL NETWORK
# ==================================================

resource "azurerm_virtual_network" "hr" {
  name                = "vnet-peoplecore-prod"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name
  address_space       = ["10.10.0.0/16"]
}

# ==================================================
# SUBNETS
# ==================================================

resource "azurerm_subnet" "workload" {
  name                 = "snet-workload"
  resource_group_name  = azurerm_resource_group.hr.name
  virtual_network_name = azurerm_virtual_network.hr.name
  address_prefixes     = ["10.10.1.0/24"]
}

resource "azurerm_subnet" "management" {
  name                 = "snet-management"
  resource_group_name  = azurerm_resource_group.hr.name
  virtual_network_name = azurerm_virtual_network.hr.name
  address_prefixes     = ["10.10.2.0/24"]
}

resource "azurerm_subnet" "private_endpoints" {
  name                 = "snet-private-endpoints"
  resource_group_name  = azurerm_resource_group.hr.name
  virtual_network_name = azurerm_virtual_network.hr.name
  address_prefixes     = ["10.10.3.0/24"]

  private_endpoint_network_policies = "NetworkSecurityGroupEnabled"
}

# ==================================================
# WORKLOAD NETWORK SECURITY GROUP
# ==================================================

resource "azurerm_network_security_group" "hr" {
  name                = "nsg-peoplecore-prod"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name

  security_rule {
    name                       = "Allow-Management-SSH"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = "10.10.2.0/24"
    destination_address_prefix = "10.10.1.0/24"
  }

  security_rule {
    name                       = "Allow-Management-RDP"
    priority                   = 110
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "3389"
    source_address_prefix      = "10.10.2.0/24"
    destination_address_prefix = "10.10.1.0/24"
  }

  security_rule {
    name                       = "Deny-Other-Admin-Access"
    priority                   = 120
    direction                  = "Inbound"
    access                     = "Deny"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_ranges    = ["22", "3389"]
    source_address_prefix      = "*"
    destination_address_prefix = "10.10.1.0/24"
  }
}

# ==================================================
# MANAGEMENT NETWORK SECURITY GROUP
# ==================================================

resource "azurerm_network_security_group" "management" {
  name                = "nsg-peoplecore-management"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name

  security_rule {
    name                       = "Deny-Inbound-Access"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Deny"
    protocol                   = "*"
    source_port_range          = "*"
    destination_port_range     = "*"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }
}

# ==================================================
# PRIVATE ENDPOINT NETWORK SECURITY GROUP
# ==================================================

resource "azurerm_network_security_group" "private_endpoints" {
  name                = "nsg-peoplecore-private-endpoints"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name

  security_rule {
    name                       = "Allow-Workload-HTTPS"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "443"
    source_address_prefix      = "10.10.1.0/24"
    destination_address_prefix = "10.10.3.0/24"
  }

  security_rule {
    name                       = "Deny-Other-Inbound-Access"
    priority                   = 110
    direction                  = "Inbound"
    access                     = "Deny"
    protocol                   = "*"
    source_port_range          = "*"
    destination_port_range     = "*"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }
}

# ==================================================
# SUBNET AND NSG ASSOCIATIONS
# ==================================================

resource "azurerm_subnet_network_security_group_association" "hr" {
  subnet_id                 = azurerm_subnet.workload.id
  network_security_group_id = azurerm_network_security_group.hr.id
}

resource "azurerm_subnet_network_security_group_association" "management" {
  subnet_id                 = azurerm_subnet.management.id
  network_security_group_id = azurerm_network_security_group.management.id
}

resource "azurerm_subnet_network_security_group_association" "private_endpoints" {
  subnet_id                 = azurerm_subnet.private_endpoints.id
  network_security_group_id = azurerm_network_security_group.private_endpoints.id
}
