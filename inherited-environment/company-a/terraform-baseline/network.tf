resource "azurerm_virtual_network" "hr" {
  name                = "vnet-peoplecore-prod"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name
  address_space       = ["10.10.0.0/16"]
}

resource "azurerm_subnet" "workload" {
  name                 = "snet-workload"
  resource_group_name  = azurerm_resource_group.hr.name
  virtual_network_name = azurerm_virtual_network.hr.name
  address_prefixes     = ["10.10.1.0/24"]
}

resource "azurerm_network_security_group" "hr" {
  name                = "nsg-peoplecore-prod"
  location            = azurerm_resource_group.hr.location
  resource_group_name = azurerm_resource_group.hr.name

  security_rule {
    name                       = "Allow-SSH"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }

  security_rule {
    name                       = "Allow-RDP"
    priority                   = 110
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "3389"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }
}

resource "azurerm_subnet_network_security_group_association" "hr" {
  subnet_id                 = azurerm_subnet.workload.id
  network_security_group_id = azurerm_network_security_group.hr.id
}