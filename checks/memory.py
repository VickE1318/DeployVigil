def check_memory(client):
    stdin, stdout, stderr = client.exec_command(
        "free -h | awk 'NR==2 {print $7}'"
    )
    output = stdout.read().decode()
    return output