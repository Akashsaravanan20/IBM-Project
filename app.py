from flask import Flask, render_template, request
import json

app = Flask(__name__)


def check_cloud_security(config):
    findings = []

    security_rules = {
        "storage_public": {
            "risk": "Public Storage Access",
            "recommendation": "Make cloud storage private."
        },
        "ssh_open_to_world": {
            "risk": "Unrestricted SSH Access",
            "recommendation": "Restrict SSH access to trusted IP addresses."
        },
        "encryption_enabled": {
            "risk": "Data Encryption Disabled",
            "recommendation": "Enable encryption for stored data."
        },
        "mfa_enabled": {
            "risk": "MFA Disabled",
            "recommendation": "Enable multi-factor authentication."
        },
        "audit_logging_enabled": {
            "risk": "Audit Logging Disabled",
            "recommendation": "Enable audit logging."
        }
    }

    for key, rule in security_rules.items():
        value = config[key]

        if key in ("storage_public", "ssh_open_to_world"):
            if value is True:
                findings.append({
                    "risk": rule["risk"],
                    "recommendation": rule["recommendation"]
                })
        elif value is False:
            findings.append({
                "risk": rule["risk"],
                "recommendation": rule["recommendation"]
            })

    return findings


@app.route("/", methods=["GET", "POST"])
def home():
    findings = []
    error = None
    scanned = False

    sample_config = {
        "storage_public": True,
        "ssh_open_to_world": True,
        "encryption_enabled": False,
        "mfa_enabled": False,
        "audit_logging_enabled": True
    }
    config_text = json.dumps(sample_config, indent=4)

    if request.method == "POST":
        config_text = request.form.get("config", "")

        try:
            config = json.loads(config_text)

            if not isinstance(config, dict):
                raise ValueError("Configuration must be a JSON object.")

            required_keys = [
                "storage_public",
                "ssh_open_to_world",
                "encryption_enabled",
                "mfa_enabled",
                "audit_logging_enabled"
            ]

            for key in required_keys:
                if key not in config:
                    raise ValueError("Missing configuration field: " + key)
                if type(config[key]) is not bool:
                    raise ValueError(key + " must contain true or false.")

            findings = check_cloud_security(config)
            scanned = True

        except (json.JSONDecodeError, ValueError) as exc:
            error = str(exc)

    return render_template(
        "index.html",
        findings=findings,
        error=error,
        scanned=scanned,
        config_text=config_text
    )


if __name__ == "__main__":
    app.run(debug=True)
