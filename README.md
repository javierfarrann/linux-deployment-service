# Linux Service Deployment with systemd and UFW

## Overview
This project demonstrates how to run a Linux app as a systemd service securely,
accessible from network, and firewall (UFW) controlled.

## Why this Project?
This project was built to demonstrate fundamental DevOps practices:
- Running applications as managed Linux services
- Applying the principle of least privilege (non-root service user)
- Exposing services securely using firewall rules
- Troubleshooting common service and networking issues  

The focus is on operational reliability and clarity, not application complexity.

## What This Project Is NOT

- This is not a containerized application
- This is not a production-grade system
- This project focuses on Linux service fundamentals before introducing Docker or CI/CD

## Architecture
Client → Firewall (UFW) → Linux Server → systemd → Application

## Tech Stack
- Ubuntu 24.04
- systemd
- Python 3
- UFW

## Features
- Application runs as non-root user
- Exposed via configurable port
- Firewall-secured access
- Auto-restart on failure

## How to Run
1. Open your CLI
2. navigate to the project root directory
3. navigate to systemd, inside you will see a file named linux-deployment.service
4. you need to register the service, so in your CLI type these commands:

```bash

sudo cp linux-deployment.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable linux-deployment

```

5. start the service with "sudo systemctl start linux-deployment"

## Verification & Validation
The following steps validate that the service is running, exposed correctly, and not blocked by firewall rules.

check the port the service is running on:
1. use your CLI and navigate to the project root directory
2. type 
```bash 
systemctl status linux-deployment
```
to see if the linux-deployment service is active or not
3. type 
```bash 
ss -tulnp
```
to see if there's 0.0.0.0:3000 port

check the firewall status:
1. type 
```bash 
sudo ufw status
```
2. allow the service to 3000/tcp port by typing 
```bash 
sudo ufw allow 3000/tcp
```
3. final check by typing 
```bash 
curl localhost:3000
```


## Common Issues
Refer to [Troubleshooting Guide](docs/troubleshooting.md) for common problems and debugging steps.
