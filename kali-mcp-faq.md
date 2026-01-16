# Kali MCP Server - Frequently Asked Questions

## 📚 Table of Contents

1. [General Questions](#general-questions)
2. [Installation & Setup](#installation--setup)
3. [Usage & Features](#usage--features)
4. [Troubleshooting](#troubleshooting)
5. [Security & Legal](#security--legal)
6. [Performance & Resources](#performance--resources)
7. [Integration](#integration)
8. [Advanced Topics](#advanced-topics)

---

## General Questions

### Q: What is Kali MCP Server?

**A:** Kali MCP Server is a Model Context Protocol (MCP) server that provides programmatic access to 50+ Kali Linux security tools through a standardized interface. It allows AI assistants like Claude and other MCP clients to execute penetration testing tools in an isolated Docker environment.

### Q: Who is this for?

**A:** 
- Security professionals doing authorized pentesting
- Students learning ethical hacking
- Security researchers
- DevSecOps teams
- Anyone needing programmatic access to security tools

### Q: Is this legal to use?

**A:** Yes, but ONLY on systems you own or have explicit written permission to test. Unauthorized computer access is illegal worldwide. See [Security & Legal](#security--legal) section.

### Q: How is this different from regular Kali Linux?

**A:**
- **MCP Interface:** Tools accessible via standardized protocol
- **AI Integration:** Works with Claude and other AI assistants
- **Isolation:** Runs in Docker container
- **Automation:** Easy to integrate with workflows
- **Regular Kali:** Full OS, interactive tools, more manual

### Q: What's included in the package?

**A:** 
- Complete MCP server (`server.py`)
- Docker container with full Kali Linux
- 50+ wrapped security tools
- Setup and test scripts
- Comprehensive documentation (5 guides)
- Configuration templates
- Claude Desktop integration

---

## Installation & Setup

### Q: How long does installation take?

**A:** 
- Setup script: 5 minutes
- Docker build (first time): 20-40 minutes
- Testing: 2-5 minutes
- **Total:** ~30-50 minutes

### Q: How much disk space do I need?

**A:**
- Docker image: ~8GB
- Container overhead: ~1GB
- Results/logs: ~2-5GB (grows over time)
- **Recommended:** 20GB free

### Q: What are the minimum system requirements?

**A:**
```
Minimum:
- 2 CPU cores
- 4GB RAM
- 10GB disk
- Docker 20.10+

Recommended:
- 4+ CPU cores
- 8GB+ RAM
- 20GB+ disk
- Fast SSD
```

### Q: Can I run this on Windows/macOS?

**A:** Yes! As long as you have Docker Desktop installed:
- **Windows:** Docker Desktop for Windows
- **macOS:** Docker Desktop for Mac
- **Linux:** Native Docker

### Q: Do I need to install Kali Linux first?

**A:** No! Everything runs inside Docker. You don't need Kali Linux installed on your host system.

### Q: Setup.sh failed. What do I do?

**A:**
1. Check Docker is running: `docker ps`
2. Ensure enough disk space: `df -h`
3. Check internet connection
4. Try manual build: `docker-compose build`
5. Review error messages in output

### Q: Can I customize which tools are installed?

**A:** Yes! Edit the `Dockerfile`:
```dockerfile
# Add specific tools
RUN apt-get install -y your-tool-name

# Or use different metapackages
RUN apt-get install -y kali-linux-everything
```

---

## Usage & Features

### Q: How do I start the MCP server?

**A:**
```bash
# Stdio mode (for MCP clients)
docker-compose run --rm kali-mcp

# Interactive shell
docker-compose run --rm kali-mcp /bin/bash

# With Claude Desktop (auto-starts when needed)
# Just use Claude normally after configuration
```

### Q: What tools are available?

**A:** 50+ tools across categories:
- **Information Gathering:** nmap, masscan, dnsenum, whois, etc.
- **Web Analysis:** nikto, sqlmap, wpscan, dirb, gobuster, etc.
- **Vulnerability:** searchsploit, lynis, metasploit, etc.
- **Password:** john, hashcat, hydra, medusa, etc.
- **Network:** tshark, tcpdump, netcat, etc.

Full list: Run `list_available_tools()`

### Q: Can I add custom tools?

**A:** Yes! See PROJECT_STRUCTURE.md "Adding New Tools":
1. Install in Dockerfile
2. Create wrapper function in server.py
3. Add @mcp.tool() decorator
4. Rebuild container

### Q: Where are scan results saved?

**A:** 
- **Inside container:** `/home/kaliuser/results/`
- **On host:** `./results/` (mounted volume)
- Results persist between container runs

### Q: Can I use custom wordlists?

**A:** Yes!
```bash
# Place wordlists in project directory
cp my-wordlist.txt wordlists/

# Use in scans
dirb_scan(url="http://target", wordlist="/home/kaliuser/wordlists/my-wordlist.txt")
```

### Q: How do I scan multiple targets?

**A:** Multiple approaches:
```python
# Loop in MCP client
targets = ["192.168.1.1", "192.168.1.2"]
for target in targets:
    nmap_scan(target=target)

# CIDR range (some tools support this)
nmap_scan(target="192.168.1.0/24")

# Target file
# Create targets/list.txt with one target per line
```

### Q: Can I schedule scans?

**A:** Yes! Use cron or systemd timers:
```bash
# Crontab entry
0 2 * * * cd /path/to/kali-mcp && docker-compose run --rm kali-mcp python3 -c "from server import *; nmap_scan(target='192.168.1.100')"
```

---

## Troubleshooting

### Q: Container fails to build

**Common causes:**
1. **Insufficient disk space:** Free up space
2. **Network timeout:** Retry or use VPN
3. **Docker daemon not running:** Start Docker
4. **Corrupted download:** `docker-compose build --no-cache`

### Q: "Permission denied" errors

**Solutions:**
```bash
# Make scripts executable
chmod +x setup.sh test_server.py

# Fix volume permissions
sudo chown -R $USER:$USER results/ wordlists/ targets/

# Run with sudo (if needed)
sudo docker-compose run --rm kali-mcp
```

### Q: Tools not found in container

**Fix:**
```bash
# Rebuild without cache
docker-compose build --no-cache

# Or install manually
docker-compose run --rm kali-mcp /bin/bash
sudo apt-get update
sudo apt-get install -y missing-tool
```

### Q: Scans timeout or hang

**Solutions:**
```bash
# Increase timeout in .env
SCAN_TIMEOUT=1200

# Or per-run
SCAN_TIMEOUT=1800 docker-compose run --rm kali-mcp

# Check target is reachable
docker-compose run --rm kali-mcp ping target-ip
```

### Q: Out of memory errors

**Fix in docker-compose.yml:**
```yaml
deploy:
  resources:
    limits:
      memory: 16G  # Increase from 8G
```

### Q: Network tools don't work

**Ensure capabilities:**
```yaml
# docker-compose.yml
cap_add:
  - NET_ADMIN
  - NET_RAW
  - NET_BIND_SERVICE
```

For some tools, may need:
```yaml
privileged: true  # Use with caution
```

### Q: Claude Desktop doesn't see the server

**Checklist:**
- [ ] Config file in correct location
- [ ] Valid JSON syntax
- [ ] Absolute path in `cwd`
- [ ] Docker running
- [ ] Claude Desktop restarted

Test manually:
```bash
docker compose run --rm kali-mcp
```

---

## Security & Legal

### Q: Is it legal to use this?

**A:** Using the tools is legal. What's illegal is:
❌ Scanning systems without permission
❌ Accessing computer systems you don't own
❌ Bypassing security controls without authorization

✅ Legal uses:
- Your own systems
- Authorized penetration tests
- Lab environments
- Educational purposes (in controlled environment)

### Q: Do I need permission to scan?

**A:** **YES! ALWAYS!**
- Written authorization required
- Document scope and limitations
- Know the legal framework in your jurisdiction
- Consider liability and insurance

### Q: How is the container secured?

**A:**
- Non-root user execution
- Capability-based permissions (not privileged)
- Resource limits
- Network isolation options
- Input sanitization
- Command injection prevention

### Q: Can this be used maliciously?

**A:** Like any security tool, it *could* be misused. However:
- We strongly discourage illegal use
- Include multiple warnings
- Implement safety features
- Educational purpose only

**Users are responsible for legal compliance.**

### Q: What data is collected/logged?

**A:**
- Scan commands and results (local only)
- Container logs (local only)
- No data sent to external servers
- No telemetry or analytics

### Q: Should I use this in production?

**A:** Depends on use case:
✅ **Yes:** Authorized security testing, DevSecOps pipelines
❌ **No:** Unauthorized scanning, production systems without approval

Always:
- Get approvals
- Test in staging first
- Use appropriate scan profiles
- Monitor impact

---

## Performance & Resources

### Q: Why is the first build so slow?

**A:** Downloads ~8GB of packages:
- Kali Linux base
- 600+ security tools
- Python packages
- Dependencies

Subsequent builds use cache and are much faster.

### Q: Can I make it faster?

**A:**
```bash
# Use smaller metapackage
# In Dockerfile, replace:
RUN apt-get install -y kali-linux-large
# With:
RUN apt-get install -y kali-linux-default

# Pre-build image
docker-compose build
# Then use pre-built image

# Use faster disk (SSD vs HDD)
```

### Q: How much RAM does it use?

**A:**
- Idle: 1-2GB
- Light scanning: 2-4GB
- Heavy scanning: 4-8GB
- Resource-intensive tools (hashcat): 8GB+

Monitor: `docker stats`

### Q: Can I run multiple instances?

**A:** Yes, but consider:
```bash
# Different projects
docker-compose -p project1 run --rm kali-mcp
docker-compose -p project2 run --rm kali-mcp

# Resource considerations
# Each instance uses memory/CPU
# Don't overwhelm network targets
```

### Q: How do I clean up old results?

**A:**
```bash
# Clean results directory
rm -rf results/*

# Clean Docker
docker system prune -a

# Keep specific results
mv results/important-scan results-backup/
rm -rf results/*
mv results-backup/important-scan results/
```

---

## Integration

### Q: Can I use this with Claude Desktop?

**A:** Yes! That's a primary use case. See DEPLOYMENT_GUIDE.md section 3.

### Q: Can I integrate with my API?

**A:** Yes! Create REST wrapper. See DEPLOYMENT_GUIDE.md section 4.

### Q: Can I use in CI/CD?

**A:** Absolutely! Examples for GitHub Actions, GitLab CI, Jenkins in DEPLOYMENT_GUIDE.md section 5.

### Q: Can I call this from Python/JavaScript/etc?

**A:** Yes! Multiple approaches:
```python
# Python subprocess
import subprocess
result = subprocess.run([
    'docker', 'compose', 'run', '--rm', 'kali-mcp',
    'nmap', '-sn', '192.168.1.0/24'
], capture_output=True)

# Or use MCP SDK
# Or use REST API wrapper
```

### Q: Can multiple users share one server?

**A:** Yes! See DEPLOYMENT_GUIDE.md "Team Environment" section.

### Q: Can I expose this over network?

**A:** Possible but **NOT RECOMMENDED** without:
- Strong authentication
- Encryption (TLS/SSL)
- Rate limiting
- Audit logging
- Network isolation
- Legal review

---

## Advanced Topics

### Q: Can I use GPU acceleration?

**A:** For hashcat and similar:
```yaml
# docker-compose.yml
services:
  kali-mcp:
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]
```

Requires: NVIDIA Docker runtime

### Q: Can I use wireless tools?

**A:** Limited. Requires:
- Physical wireless adapter
- Passthrough to container
- Privileged mode
- Monitor mode support

Not recommended for container use.

### Q: How do I add commercial tools?

**A:**
1. Add to Dockerfile
2. Mount license files
3. Configure activation
4. Create wrapper functions

Example (Burp Suite Pro):
```dockerfile
RUN apt-get install -y burpsuite
COPY burp-license.key /opt/
```

### Q: Can I cluster multiple servers?

**A:** Yes, for distributed scanning:
- Use shared storage (NFS/S3)
- Coordinate via queue (RabbitMQ/Redis)
- Load balance with reverse proxy
- Aggregate results centrally

### Q: How do I implement rate limiting?

**A:** Multiple approaches:
```python
# In server.py
from ratelimit import limits, sleep_and_retry

@sleep_and_retry
@limits(calls=10, period=60)
@mcp.tool()
def nmap_scan(...):
    # Tool logic
```

### Q: Can I add authentication?

**A:** Yes, via API wrapper:
```python
from fastapi.security import HTTPBearer
# See DEPLOYMENT_GUIDE.md for details
```

### Q: How do I backup/restore?

**A:**
```bash
# Backup
tar -czf kali-mcp-backup-$(date +%Y%m%d).tar.gz \
    results/ wordlists/ .env

# Restore
tar -xzf kali-mcp-backup-YYYYMMDD.tar.gz

# Or use volumes
docker run -v kali-results:/backup ...
```

---

## Quick Troubleshooting Guide

| Problem | Solution |
|---------|----------|
| Build fails | Check disk space, internet, Docker running |
| Can't start container | Verify Docker, check logs, rebuild |
| Tools not found | Rebuild without cache |
| Permission denied | Fix file permissions, check user |
| Timeout errors | Increase SCAN_TIMEOUT |
| Out of memory | Increase memory limit |
| Network issues | Check capabilities, target reachability |
| Results not saving | Check volume mounts, permissions |
| Claude integration fails | Verify config, restart Claude Desktop |
| Slow performance | Check resources, optimize scans |

---

## Getting Help

1. **Read documentation:**
   - README.md
   - QUICK_REFERENCE.md
   - PROJECT_STRUCTURE.md
   - DEPLOYMENT_GUIDE.md

2. **Check logs:**
   ```bash
   docker-compose logs
   docker logs kali-mcp-server
   ```

3. **Test manually:**
   ```bash
   docker-compose run --rm kali-mcp /bin/bash
   # Test tools directly
   ```

4. **Search online:**
   - Kali Linux forums
   - Docker documentation
   - MCP protocol docs
   - Stack Overflow

5. **Review code:**
   - server.py for tool implementations
   - Dockerfile for build process
   - docker-compose.yml for configuration

---

## Common Workflows

### First Time Setup
```bash
./setup.sh → docker-compose build → test_server.py → first scan
```

### Daily Usage
```bash
docker-compose run --rm kali-mcp → use tools → review results
```

### Maintenance
```bash
Weekly: review logs
Monthly: update tools (docker-compose build --no-cache)
Quarterly: security audit
```

---

**Still have questions?** 
- Review the documentation files
- Check Kali Linux official docs
- Test in interactive shell
- Examine the code

**Remember:** Always get authorization before scanning!