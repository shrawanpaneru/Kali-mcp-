# Kali MCP Server - Deployment Guide

This guide covers different deployment scenarios for the Kali MCP Server.

## 📋 Deployment Scenarios

### 1. Local Development (Single User)
### 2. Team Environment (Multiple Users)
### 3. Claude Desktop Integration
### 4. API Integration
### 5. CI/CD Pipeline Integration

---

## 1️⃣ Local Development (Single User)

**Best for:** Individual security researchers, students, personal learning

### Quick Setup

```bash
# Clone/create project
mkdir kali-mcp && cd kali-mcp

# Add all files
# ... (copy all 13 files)

# Run setup
./setup.sh

# Start using
docker-compose run --rm kali-mcp
```

### Configuration

**`.env` file:**
```bash
SCAN_TIMEOUT=600
MAX_OUTPUT_SIZE=1048576
WPSCAN_API_TOKEN=your_token_here
```

**`docker-compose.yml` adjustments:**
```yaml
# No changes needed for local dev
# Default configuration is optimal
```

### Usage Pattern

```bash
# Interactive work
docker-compose run --rm kali-mcp /bin/bash

# One-off scans
docker-compose run --rm kali-mcp nmap -sn 192.168.1.0/24

# MCP mode
docker-compose run --rm kali-mcp
```

### Pros & Cons

✅ **Pros:**
- Simple setup
- Full control
- No networking complexity
- Fast iteration

❌ **Cons:**
- Single user only
- No collaboration features
- Results not shared

---

## 2️⃣ Team Environment (Multiple Users)

**Best for:** Security teams, penetration testing firms, research labs

### Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Team       │     │  Team       │     │  Team       │
│  Member 1   │     │  Member 2   │     │  Member 3   │
└──────┬──────┘     └──────┬──────┘     └──────┬──────┘
       │                   │                   │
       └───────────────────┼───────────────────┘
                           │
                    ┌──────▼──────┐
                    │   Shared    │
                    │   Storage   │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  Kali MCP   │
                    │   Server    │
                    └─────────────┘
```

### Setup

#### Option A: Shared File System

**docker-compose.yml:**
```yaml
version: '3.8'

services:
  kali-mcp:
    build: .
    volumes:
      - /shared/results:/home/kaliuser/results
      - /shared/wordlists:/home/kaliuser/wordlists:ro
      - /shared/targets:/home/kaliuser/targets:ro
    environment:
      - TEAM_MEMBER=${USER}
      - SCAN_TIMEOUT=600
```

**Usage:**
```bash
# Each team member
export USER="alice"
docker-compose run --rm kali-mcp
```

#### Option B: Network Share

**docker-compose.yml:**
```yaml
volumes:
  results:
    driver: local
    driver_opts:
      type: nfs
      o: addr=your-nas-ip,rw
      device: ":/path/to/results"
```

### Team Coordination

**Create `TEAM_GUIDELINES.md`:**
```markdown
# Team Scanning Guidelines

## Naming Convention
- Results: `results/YYYY-MM-DD_PROJECT_MEMBER/`
- Targets: `targets/PROJECT_NAME.txt`

## Communication
- Slack channel: #security-scans
- Log scans: `scan-log.md`

## Scan Schedule
- Production: Weekends only
- Staging: Anytime
- Development: Anytime

## Approval Required
- External IPs: Yes
- Production systems: Yes
- Internal dev: No
```

### Access Control

```bash
# Set up groups
sudo groupadd pentesting
sudo usermod -aG pentesting alice
sudo usermod -aG pentesting bob

# Set permissions
sudo chown -R :pentesting /shared/kali-mcp
sudo chmod -R 775 /shared/kali-mcp/results
sudo chmod -R 755 /shared/kali-mcp/wordlists
```

### Pros & Cons

✅ **Pros:**
- Shared results
- Team collaboration
- Centralized wordlists
- Consistent environment

❌ **Cons:**
- More complex setup
- Requires shared storage
- Potential conflicts

---

## 3️⃣ Claude Desktop Integration

**Best for:** AI-assisted pentesting, natural language tool access

### Setup

1. **Build and verify server:**
```bash
docker-compose build
docker-compose run --rm kali-mcp python3 /home/kaliuser/test_server.py
```

2. **Locate Claude Desktop config:**
```bash
# macOS
~/Library/Application Support/Claude/claude_desktop_config.json

# Windows
%APPDATA%\Claude\claude_desktop_config.json

# Linux
~/.config/Claude/claude_desktop_config.json
```

3. **Add MCP server configuration:**
```json
{
  "mcpServers": {
    "kali-mcp": {
      "command": "docker",
      "args": [
        "compose",
        "run",
        "--rm",
        "kali-mcp"
      ],
      "cwd": "/absolute/path/to/kali-mcp",
      "env": {
        "SCAN_TIMEOUT": "600",
        "MAX_OUTPUT_SIZE": "1048576"
      }
    }
  }
}
```

4. **Restart Claude Desktop**

### Usage Examples

**Natural language commands to Claude:**

```
"Scan 192.168.1.100 for open ports"
→ Claude calls: nmap_scan(target="192.168.1.100", scan_type="basic")

"Check example.com for web vulnerabilities"
→ Claude calls: nikto_scan(target="example.com")

"Find WordPress plugins on mysite.com"
→ Claude calls: wpscan_scan(url="http://mysite.com", enumerate="vp")

"Search for Apache exploits"
→ Claude calls: searchsploit_search(query="apache", search_type="term")
```

### Advanced Workflows

**Multi-step reconnaissance:**
```
User: "Do a complete recon on testsite.local"

Claude executes:
1. whatweb_scan(target="http://testsite.local")
2. nikto_scan(target="testsite.local", port="80")
3. dirb_scan(url="http://testsite.local")
4. nmap_scan(target="testsite.local", scan_type="service")
5. Synthesizes results into report
```

### Troubleshooting

**Server not appearing in Claude:**
- Check config file syntax (valid JSON)
- Verify absolute path in `cwd`
- Ensure Docker is running
- Check Claude Desktop logs

**Tools failing:**
- Verify with: `docker-compose run --rm kali-mcp which nmap`
- Check container logs: `docker-compose logs`
- Test manually: `docker-compose run --rm kali-mcp /bin/bash`

### Pros & Cons

✅ **Pros:**
- Natural language interface
- AI-assisted analysis
- Automated workflows
- Context-aware suggestions

❌ **Cons:**
- Requires Claude Desktop
- Startup latency
- Limited real-time feedback

---

## 4️⃣ API Integration

**Best for:** Custom applications, automation, programmatic access

### REST API Wrapper

**Create `api_server.py`:**
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import subprocess
import json

app = FastAPI(title="Kali MCP API")

class ScanRequest(BaseModel):
    target: str
    tool: str
    options: dict = {}

@app.post("/scan")
async def run_scan(request: ScanRequest):
    """Execute a scan via Kali MCP"""
    try:
        cmd = [
            "docker", "compose", "run", "--rm", "kali-mcp",
            "python3", "-c",
            f"""
from server import *
result = {request.tool}('{request.target}', **{request.options})
print(result)
            """
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        return {"status": "success", "output": result.stdout}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tools")
async def list_tools():
    """List available tools"""
    return {
        "tools": [
            "nmap_scan", "nikto_scan", "sqlmap_scan",
            "wpscan_scan", "dirb_scan", "gobuster_scan",
            # ... all 50+ tools
        ]
    }
```

**Run API server:**
```bash
pip install fastapi uvicorn
uvicorn api_server:app --host 0.0.0.0 --port 8000
```

**Usage:**
```bash
curl -X POST http://localhost:8000/scan \
  -H "Content-Type: application/json" \
  -d '{
    "target": "192.168.1.100",
    "tool": "nmap_scan",
    "options": {"scan_type": "basic", "ports": "1-1000"}
  }'
```

### Pros & Cons

✅ **Pros:**
- RESTful interface
- Language-agnostic
- Easy integration
- Scalable

❌ **Cons:**
- Additional complexity
- Security considerations
- Authentication needed
- Rate limiting required

---

## 5️⃣ CI/CD Pipeline Integration

**Best for:** Automated security testing, DevSecOps, continuous scanning

### GitHub Actions Example

**`.github/workflows/security-scan.yml`:**
```yaml
name: Security Scan

on:
  push:
    branches: [main, staging]
  schedule:
    - cron: '0 2 * * 0'  # Weekly Sunday 2am

jobs:
  security-scan:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Docker
        uses: docker/setup-buildx-action@v2
      
      - name: Build Kali MCP
        run: |
          cd kali-mcp
          docker-compose build
      
      - name: Run Security Scans
        env:
          TARGET_URL: ${{ secrets.STAGING_URL }}
        run: |
          # Web vulnerability scan
          docker-compose run --rm kali-mcp python3 -c "
          from server import *
          print(nikto_scan(target='$TARGET_URL'))
          " > nikto-results.txt
          
          # Directory enumeration
          docker-compose run --rm kali-mcp python3 -c "
          from server import *
          print(dirb_scan(url='$TARGET_URL'))
          " > dirb-results.txt
      
      - name: Upload Results
        uses: actions/upload-artifact@v3
        with:
          name: security-scan-results
          path: |
            nikto-results.txt
            dirb-results.txt
      
      - name: Check for Critical Findings
        run: |
          if grep -i "critical\|high" nikto-results.txt; then
            echo "Critical vulnerabilities found!"
            exit 1
          fi
```

### GitLab CI Example

**`.gitlab-ci.yml`:**
```yaml
security-scan:
  stage: test
  image: docker:latest
  services:
    - docker:dind
  script:
    - cd kali-mcp
    - docker-compose build
    - docker-compose run --rm kali-mcp python3 -c "
      from server import *;
      print(nmap_scan(target='$CI_ENVIRONMENT_URL'))
      " | tee scan-results.txt
  artifacts:
    paths:
      - scan-results.txt
    expire_in: 30 days
  only:
    - main
    - staging
```

### Jenkins Pipeline Example

**`Jenkinsfile`:**
```groovy
pipeline {
    agent any
    
    environment {
        TARGET = credentials('scan-target')
    }
    
    stages {
        stage('Build') {
            steps {
                dir('kali-mcp') {
                    sh 'docker-compose build'
                }
            }
        }
        
        stage('Scan') {
            steps {
                dir('kali-mcp') {
                    sh '''
                        docker-compose run --rm kali-mcp python3 -c "
                        from server import *
                        print(nikto_scan(target='${TARGET}'))
                        " > ${WORKSPACE}/scan-results.txt
                    '''
                }
            }
        }
        
        stage('Report') {
            steps {
                archiveArtifacts artifacts: 'scan-results.txt'
                publishHTML([
                    reportName: 'Security Scan',
                    reportDir: '.',
                    reportFiles: 'scan-results.txt'
                ])
            }
        }
    }
}
```

### Pros & Cons

✅ **Pros:**
- Automated testing
- Continuous security
- Version controlled
- Reproducible results

❌ **Cons:**
- Setup complexity
- Resource intensive
- May slow CI/CD
- False positives

---

## 🔒 Security Considerations

### Network Isolation

**Production deployment:**
```yaml
# docker-compose.yml
services:
  kali-mcp:
    networks:
      - scan-network
    cap_drop:
      - ALL
    cap_add:
      - NET_RAW
      - NET_ADMIN

networks:
  scan-network:
    driver: bridge
    internal: false  # or true for complete isolation
```

### Authentication

**Add basic auth to API:**
```python
from fastapi.security import HTTPBasic, HTTPBasicCredentials
import secrets

security = HTTPBasic()

def verify_credentials(credentials: HTTPBasicCredentials):
    correct_username = secrets.compare_digest(
        credentials.username, "admin"
    )
    correct_password = secrets.compare_digest(
        credentials.password, os.getenv("API_PASSWORD")
    )
    if not (correct_username and correct_password):
        raise HTTPException(status_code=401)
```

### Rate Limiting

**Add rate limiting:**
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/scan")
@limiter.limit("10/minute")
async def run_scan(request: ScanRequest):
    # ... scan logic
```

---

## 📊 Monitoring & Logging

### Centralized Logging

**Configure logging:**
```yaml
# docker-compose.yml
services:
  kali-mcp:
    logging:
      driver: "syslog"
      options:
        syslog-address: "tcp://logserver:514"
        tag: "kali-mcp"
```

### Metrics Collection

**Add Prometheus metrics:**
```python
from prometheus_client import Counter, Histogram, generate_latest

scan_counter = Counter('scans_total', 'Total scans', ['tool', 'status'])
scan_duration = Histogram('scan_duration_seconds', 'Scan duration')

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")
```

---

## 🎯 Deployment Checklist

- [ ] Choose deployment scenario
- [ ] Configure networking
- [ ] Set up storage/volumes
- [ ] Configure authentication
- [ ] Set up logging
- [ ] Configure monitoring
- [ ] Document procedures
- [ ] Train team
- [ ] Test thoroughly
- [ ] Obtain legal approval
- [ ] Deploy to production

---

## 📞 Support

For deployment issues:
1. Review relevant section above
2. Check main README.md
3. Consult QUICK_REFERENCE.md
4. Review Docker/CI logs
5. Test in isolation

---

**Remember:** Always ensure legal compliance and proper authorization regardless of deployment method!