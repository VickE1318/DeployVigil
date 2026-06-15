from datetime import datetime

generated_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def generate_html_report(final_report):
    html = """
    <html>
     <head>
        <title>DeployVigil Report</title>
        <style>
            body {
                font-family: 'Segoe UI', Arial, sans-serif; 
                padding: 20px;
                font-size: 14px;
            }
            .card {
                border-radius: 8px;
                box-shadow: 0 3px 5px rgba(0,0,0,0.2);
                margin-bottom: 20px;
                background-color: #f4f4f4;
                padding: 20px;
            }
            .card h2 {
                font-size: 18px;
                font-weight: bold;
                color: #051c49;
                background-color: rgba(0,11,11,0.2);
                padding: 8px 12px;
                border-radius: 6px;
                display: inline-block;
                margin-bottom: 10px;
            }
            .status {
                font-weight: bold;
            }
            .healthy {
                padding: 8px 12px;
                border-radius: 6px;
                background-color: rgba(163,255,117,0.2);
                box-shadow: 0 2px 5px rgba(0,0,0,0.1);
                display: inline-block;
                color: green;
                font-weight: bold;
                font-weight: 600;
            }
            .unhealthy {
                padding: 8px 12px;
                border-radius: 6px;
                background-color: rgba(253,114,114,0.2);
                box-shadow: 0 2px 5px rgba(0,0,0,0.1);
                display: inline-block;
                color: red;
                font-weight: bold;
                font-weight: 600;
            }
        </style>
    </head>
    <body>
    <h1>DeployVigil Report</h1>
    """
    html += f"""<p><b>Generated:</b> {generated_time}</p>
    <table border='1' cellpadding='10'>
    """

    for report in final_report:
        services = report["services"]
        disk = report["disk"]
        memory = report["memory"]
        load = report["load"]
        status_color = "healthy" if report["status"] == "HEALTHY" else "unhealthy"

        html += f"""
        <div class="card">
            <h2>{report['server']}</h2>
        """

        if "db" in report["server"].lower():
            html += f"<p><span class='status'>Disk Utilized:</span> {disk}</p>"
            html += f"<p><span class='status'>Memory Available:</span> {memory}</p>"
            html += f"<p><span class='status'>Load Average:</span> 1 Min : {report["load"]["1min"]} | 5 Min : {report["load"]["5min"]} | 15 Min : {report["load"]["15min"]}</p>"
            html += f"<p><span class='status'>Postgres:</span> {services.get("Postgres","N/A")}</p>"
        else:
            html += f"<p><span class='status'>Disk Utilized:</span> {disk}</p>"
            html += f"<p><span class='status'>Memory Available:</span> {memory}</p>"
            html += f"<p><span class='status'>Load Average:</span> 1 Min : {report["load"]["1min"]} | 5 Min : {report["load"]["5min"]} | 15 Min : {report["load"]["15min"]}</p>"
            html += f"<p><span class='status'>JBoss:</span> {services.get("JBoss", "N/A")}</p>"
            html += f"<p><span class='status'>HTTPD:</span> {services.get("HTTPD", "N/A")}</p>"

        html += f"<p class='{status_color}'>Status: {report['status']}</p>"
        html+= "</div>"
       
    html += """
    </table>
    </body>
    </html>
    """
    return html