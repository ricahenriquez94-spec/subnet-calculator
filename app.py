from flask import Flask, render_template, request
import ipaddress

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def inicio():

    result = None
    ip = ""
    mascara = ""

    if request.method == "POST":

        ip = request.form["ip"]
        mascara = request.form["mask"]

        try:

            red = ipaddress.ip_network(f"{ip}/{mascara}", strict=False)

            hosts = list(red.hosts())

            if len(hosts) > 0:
                primer_host = str(hosts[0])
                ultimo_host = str(hosts[-1])
                hosts_utilizables = len(hosts)
            else:
                primer_host = "N/A"
                ultimo_host = "N/A"
                hosts_utilizables = 0

            wildcard = ipaddress.IPv4Address(
                int(ipaddress.IPv4Address("255.255.255.255"))
                - int(red.netmask)
            )

            result = {

                "network": str(red.network_address),

                "broadcast": str(red.broadcast_address),

                "first_host": primer_host,

                "last_host": ultimo_host,

                "subnet_mask": str(red.netmask),

                "wildcard": str(wildcard),

                "total_hosts": red.num_addresses,

                "usable_hosts": hosts_utilizables,

                "cidr": mascara

            }

        except ValueError:

            result = {

                "network": "Invalid IP",

                "broadcast": "-",

                "first_host": "-",

                "last_host": "-",

                "subnet_mask": "-",

                "wildcard": "-",

                "total_hosts": "-",

                "usable_hosts": "-",

                "cidr": "-"

            }

    return render_template(
        "index.html",
        result=result,
        ip=ip,
        mask=mascara
    )


if __name__ == "__main__":
    app.run(debug=True)