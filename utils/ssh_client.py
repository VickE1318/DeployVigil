import paramiko

def connect_to_server(host, username, password):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy( #Remove this if you want to restrict the connections from unknow hosts
        paramiko.AutoAddPolicy()
    )
    client.connect(
        hostname=host,
        username=username,
        password=password
    )
    return client