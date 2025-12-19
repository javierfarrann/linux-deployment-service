## Service running but not accessible

### Checklist
1. systemctl status linux-depyloyment
2. ss -tulnp | grep 3000
3. ufw status

### Common Mistakes
- App binds to 127.0.0.1
- Firewall blocks port
- Wrong ExecStart path
