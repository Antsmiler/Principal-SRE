# RULES.md

## YAML Rule Schema
```yaml
- id: error_rate
  description: "Alert on error rate > 5/min"
  type: threshold
  pattern: "ERROR"
  window: "1m"
  threshold: 5
  alert: slack

- id: regex_match
  description: "Match specific error pattern"
  type: regex
  pattern: "Timeout occurred"
  window: "5m"
  threshold: 1
  alert: email

- id: anomaly_detection
  description: "Detect anomaly in error rate"
  type: anomaly
  pattern: "ERROR"
  window: "10m"
  zscore: 2.5
  alert: teams
```

## Examples
- Thresholds, regex, aggregations, anomaly detection
- Each rule can specify alert destination and cooldown
