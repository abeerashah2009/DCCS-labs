# Elastic SOC Pipeline

A hands-on Security Operations Center (SOC) lab built with the Elastic Stack. This project demonstrates log collection, ingestion, attack simulation, security-event analysis, and detection-rule creation.

## Technology Stack

- Elasticsearch 8.14.3
- Kibana 8.14.3
- Logstash 8.14.3
- Filebeat 8.14.3
- Docker Compose
- Ubuntu-based victim container
- SSH, rsyslog, and auditd
- Query DSL, ES|QL, and EQL

## Architecture

1. The victim container generates SSH authentication and audit logs.
2. Filebeat collects the victim logs.
3. Filebeat forwards events to Logstash.
4. Logstash parses and enriches events.
5. Logstash sends events to Elasticsearch.
6. Kibana is used for investigation, queries, and detection rules.

## Lab Tasks

### Task 1 - Elastic Stack Deployment
Deployed Elasticsearch and Kibana 8.14.3 using Docker Compose and verified service health.

### Task 2 - Victim Host and Logging
Prepared the Ubuntu victim environment with analyst and low-privilege accounts, SSH, rsyslog, and audit logging.

### Task 3 - Log Ingestion Pipeline
Configured Filebeat and Logstash to collect, parse, and forward SSH authentication and audit events into Elasticsearch.

### Task 4 - Attack Simulation
Performed SSH scanning and password-guessing exercises, generated failed and successful login events, and simulated sudoers-file modification.

### Task 5 - Query DSL and ES|QL
Used Elasticsearch Query DSL and ES|QL to investigate authentication failures, successful logins, source IP addresses, and users.

### Task 6 - EQL Detection
Used EQL to identify repeated authentication failures followed by a successful login and investigated privilege-escalation-related events.

**Environment limitation:** The container environment restricts loading dedicated auditd rules. Available audit records did not provide a structured `sudoers_change` key.

### Task 7 - SSH Brute-Force Detection Rule
Created and enabled a Kibana EQL detection rule for repeated SSH authentication failures followed by a successful login. Verified successful execution and generated alerts.

### Task 8 - Privilege-Escalation Detection Rule
Created and enabled a Kibana query-based detection rule for auditd records containing `sudoers_change`. Kibana execution succeeded, but no matching alerts were generated because the required auditd event was unavailable. The SSH re-trigger attempt also did not create the test sudoers file. These limitations are documented in the evidence.

## Evidence

All task evidence is stored in `evidence/`:

- `task-01-deployment.txt`
- `task-02-victim-host.txt`
- `task-03-ingestion-pipeline.txt`
- `task-04-attack-simulation.txt`
- `task-05-query-dsl-esql.txt`
- `task-06-eql-detection.txt`
- `task-07-detection-engine.txt`
- `task-08-privesc-detection.txt`

## Project Structure

```text
Elastic-SOC-Pipeline/
├── .gitignore
├── docker-compose.yml
├── create_privesc_rule.sh
├── filebeat/
│   └── filebeat.yml
├── logstash/
│   ├── pipeline/
│   └── task3-pipeline/
├── victim/
│   ├── Dockerfile
│   └── start.sh
└── evidence/
    ├── task-01-deployment.txt
    ├── task-02-victim-host.txt
    ├── task-03-ingestion-pipeline.txt
    ├── task-04-attack-simulation.txt
    ├── task-05-query-dsl-esql.txt
    ├── task-06-eql-detection.txt
    ├── task-07-detection-engine.txt
    └── task-08-privesc-detection.txt
```

## Running the Lab

From this project directory:

```bash
docker compose up -d --build
docker compose ps
```

Kibana: `http://localhost:5601`
Elasticsearch: `http://localhost:9200`

Keep credentials in the local `.env` file. Never commit passwords, private keys, certificates, or generated log data.

## Security and Lab Notes

This project is intended for an isolated learning environment. Attack simulations were performed against the lab victim container only. Protect credentials and do not expose lab services publicly.
