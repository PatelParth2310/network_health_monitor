from netmiko import ConnectHandler

def get_router_info():

    router = {
        "device_type": "cisco_ios",
        "host": "192.168.1.1",
        "username": "admin",
        "password": "admin123",
    }

    connection = ConnectHandler(**router)

    version = connection.send_command("show version")

    interfaces = connection.send_command("show ip interface brief")

    connection.disconnect()

    return version, interfaces