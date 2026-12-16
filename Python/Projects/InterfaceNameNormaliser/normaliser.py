import re

INT_MAPPING = {
    "Gi": "GigabitEthernet",
    "Te": "TenGigabitEthernet",
    "Eth": "Ethernet",
    "Po": "Port-channel",
    "Lo": "Loopback",
    "Vl": "Vlan",
    "Mgmt": "Managament"
}

name = input("Input interface name:")

def normalise(name):
    clean_intf = re.split(r'[0|1]', name, maxsplit=1)
    for short, long in INT_MAPPING.items():
        if clean_intf[0].lower() == short:
            return long, number


if __name__ == "__main__":
    normalise(name)