services = {
    "HTTPD": "sudo systemctl is-active httpd",
    "JBoss": "", #Replace with proper command
    "Postgres": "sudo systemctl is-active postgres"
}

def check_services(client,server):
    results = {}
    #Decide which command to be checked based on the server name
    if "db" in server["name"].lower():
        selected_services = {"Postgres": services["Postgres"]}
    else:
        selected_services = {
            "HTTPD": services["HTTPD"],
            "JBoss": services["JBoss"]
        }
    for service, command in selected_services.items():
        stdin, stdout, stderr = client.exec_command(
            command
        )
        status = stdout.read().decode().strip()
        results[service] = status
    return results