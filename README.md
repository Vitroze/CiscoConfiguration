# Cisco Network Configuration Generator

A Python command-line tool that generates Cisco IOS configuration commands for:

- A router
- A primary switch
- A secondary switch

The generated configuration is copied automatically to the clipboard with `pyperclip`.

## Features

- Router subinterfaces with 802.1Q VLAN encapsulation
- Router IP address and subnet mask configuration
- VLAN creation on primary and secondary switches
- Trunk ports between switches
- Access ports assigned to VLANs
- Automatic clipboard copy of the complete command sequence

## Requirements

- Python 3.8 or newer
- A supported operating environment for the system clipboard
- `pyperclip`

## Installation

Clone the repository and install the dependency:

```powershell
git clone https://github.com/Vitroze/CiscoConfiguration.git
cd CiscoConfiguration
python -m pip install -r requirements.txt
```

## Usage

Run the script from a terminal:

```powershell
python "Configuration d'un Réseau.py"
```

Choose one of the three configuration modes:

1. Router
2. Primary switch
3. Secondary switch

Enter the requested VLAN, interface, IP address, and gateway details. After configuration is complete, the Cisco IOS command sequence is copied to the clipboard.

## Example

The generated router commands follow this general structure:

```text
enable
conf t
interface GigabitEthernet0/0
no shutdown
interface GigabitEthernet0/0.10
encapsulation dot1Q 10
ip address 192.168.10.1 255.255.255.0
do w
```

## Notes

- Review all generated commands before applying them to a network device.
- Some interface names may need to be adapted to the actual Cisco IOS device.
- Clipboard access is required. Linux users may need an additional clipboard utility or package such as `xclip` or `xsel`.
