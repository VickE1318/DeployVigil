import re

def check_load(client):
    stdin, stdout, stderr = client.exec_command("uptime")
    output = stdout.read().decode().strip()
    match = re.search(
        r'load average[s]?:\s*([\d\.]+),\s*([\d\.]+),\s*([\d\.]+)',
        output
    )
    if match:
        return {
            "1min": match.group(1),
            "5min": match.group(2),
            "15min": match.group(3)
        }
    return {
        "1min": "N/A",
        "5min": "N/A",
        "15min": "N/A"
    }