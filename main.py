from utils.logger import setup_logger
from utils.config_loader import load_config
from utils.ssh_client import connect_to_server
from checks.disk import check_disk
from checks.memory import check_memory
from checks.service import check_services
from reports.report_generator import generate_html_report
from reports.email_sender import send_email
from checks.load import check_load

#calls the setup_logger() function from utils.logger and assigns the returned object to the variable "logger"
logger = setup_logger(); 
logger.info("DeployVigil Started") 

config = load_config() #Load the configuration from servers.yaml
servers = config["servers"] #Extract the list of servers from the config dictionary
email_config = config["email"] #Extract the email settings from the config dictionary

final_report = []

for server in servers:
    try:
        logger.info(f"Connecting to {server['name']}")
        client = connect_to_server(server["host"],server["username"],server["password"])
        disk_output = check_disk(client)
        memory_output = check_memory(client)
        load_output = check_load(client)
        service_output = check_services(client,server)
        print(f"==== {server['name']} ====")
        print("\n===== DISK =====")
        print(disk_output)
        print("\n===== MEMORY =====")
        print(memory_output)
        print("\n===== LOAD =====")
        print(load_output)
        print("\n===== SERVICES =====")
        print(service_output)
        server_report = {
            "server": server["name"],
            "disk":disk_output,
            "memory":memory_output,
            "load": load_output,
            "services": service_output,
            "status": ""
        }
        failed_services=[]
        for service, status in service_output.items():
            normalized = status.strip().lower()
            if "running" in normalized or normalized == "active":
                pass
            else:
                failed_services.append(service)
        if not failed_services :
            server_report["status"] = "HEALTHY"
        else:
            server_report["status"] = "UNHEALTHY"
        final_report.append(server_report)
        logger.info(f"Completed checks for {server['name']}")
        client.close()
    except Exception as e:
        logger.error(f"Failed to process {server['name']}: {e}")

print("\n===== FINAL SUMMARY =====")
for report in final_report:
    print(f"{report['server']} → {report['status']}")

html_report = generate_html_report(final_report)
with open("report.html", "w") as file:
    file.write(html_report)
logger.info("HTML report generated!")

send_email(email_config["sender_email"],email_config["smtp_password"],email_config["receiver_email"],email_config["smtp_server"],email_config["smtp_port"],html_report)

logger.info("DeployVigil Completed")
        
