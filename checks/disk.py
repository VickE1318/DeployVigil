def check_disk(client):
    stdin, stdout, stderr = client.exec_command(
        "df -h / | awk 'NR==2 {print $5}'"
    )
    output = stdout.read().decode()
    return output