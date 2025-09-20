# ALERTS.md

## Alert Destinations
- Slack webhook
- Email (SMTP)
- MS Teams webhook

## Setup
### Slack
- Add webhook URL to config YAML
- Example:
```yaml
slack:
  webhook_url: "https://hooks.slack.com/services/..."
  template: "Alert: {message}"
  cooldown: 60
```

### Email
- SMTP server, port, credentials in config
- Example:
```yaml
email:
  smtp_host: "smtp.example.com"
  smtp_port: 587
  username: "user@example.com"
  password: "secret"
  to: "alerts@example.com"
  template: "Alert: {message}"
  cooldown: 120
```

### MS Teams
- Add webhook URL to config YAML
- Example:
```yaml
teams:
  webhook_url: "https://outlook.office.com/webhook/..."
  template: "Alert: {message}"
  cooldown: 90
```
