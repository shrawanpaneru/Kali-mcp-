# Kali MCP Server - Quick Reference

## 🚀 Quick Start

```bash
# One-time setup
./setup.sh

# Run MCP server
docker-compose run --rm kali-mcp

# Interactive shell
docker-compose run --rm kali-mcp /bin/bash

# Run tests
docker-compose run --rm kali-mcp python3 /home/kaliuser/test_server.py
```

## 🔧 Essential Commands

### Docker Management
```bash
# Build image
docker-compose build

# Build without cache
docker-compose build --no-cache

# View logs
docker-compose logs -f

# Stop all containers
docker-compose down

# Remove everything
docker-compose down -v
docker system prune -a
```

### Server Operations
```bash
# Start server (stdio mode)
docker-compose run --rm kali-mcp

# Start with custom timeout
SCAN_TIMEOUT=1200 docker-compose run --rm kali-mcp

# Run specific tool directly
docker-compose run --rm kali-mcp nmap -sn 192.168.1.0/24
```

## 🛠️ MCP Tool Functions

### Information Gathering

| Function | Example | Description |
|----------|---------|-------------|
| `nmap_scan()` | `nmap_scan(target="192.168.1.1", scan_type="service", ports="1-1000")` | Port scanning |
| `masscan_scan()` | `masscan_scan(target="192.168.1.0/24", ports="80,443", rate="1000")` | Fast port scan |
| `whois_lookup()` | `whois_lookup(target="example.com")` | WHOIS lookup |
| `dnsenum_scan()` | `dnsenum_scan(domain="example.com")` | DNS enumeration |
| `sublist3r_scan()` | `sublist3r_scan(domain="example.com")` | Subdomain enum |

### Web Application Analysis

| Function | Example | Description |
|----------|---------|-------------|
| `nikto_scan()` | `nikto_scan(target="example.com", port="80", ssl=False)` | Web vuln scan |
| `sqlmap_scan()` | `sqlmap_scan(url="http://example.com/page.php?id=1")` | SQL injection |
| `wpscan_scan()` | `wpscan_scan(url="http://example.com", enumerate="vp,vt,u")` | WordPress scan |
| `dirb_scan()` | `dirb_scan(url="http://example.com")` | Directory brute-force |
| `gobuster_scan()` | `gobuster_scan(url="http://example.com", mode="dir")` | Fast dir scan |
| `whatweb_scan()` | `whatweb_scan(target="http://example.com")` | Tech detection |
| `wafw00f_scan()` | `wafw00f_scan(url="http://example.com")` | WAF detection |

### Vulnerability Analysis

| Function | Example | Description |
|----------|---------|-------------|
| `searchsploit_search()` | `searchsploit_search(query="apache", search_type="term")` | Exploit search |
| `searchsploit_search()` | `searchsploit_search(query="2024-1234", search_type="cve")` | CVE search |
| `lynis_audit()` | `lynis_audit(scan_type="system")` | System audit |

### Password Attacks

| Function | Example | Description |
|----------|---------|-------------|
| `john_crack()` | `john_crack(hash_file="/path/to/hashes.txt")` | Hash cracking |
| `hydra_attack()` | `hydra_attack(target="192.168.1.1", service="ssh", username="admin", passlist="/path/to/passwords.txt")` | Network brute-force |
| `medusa_attack()` | `medusa_attack(target="192.168.1.1", service="ssh", username="admin", passlist="/path/to/passwords.txt")` | Fast brute-force |
| `cewl_wordlist()` | `cewl_wordlist(url="http://example.com", depth="2")` | Generate wordlist |

### Network Tools

| Function | Example | Description |
|----------|---------|-------------|
| `tshark_capture()` | `tshark_capture(interface="eth0", count="100", filter="http")` | Packet capture |
| `tcpdump_capture()` | `tcpdump_capture(interface="eth0", count="100", filter="port 80")` | Packet capture |
| `netcat_connect()` | `netcat_connect(host="192.168.1.1", port="80")` | Network utility |

### Utilities

| Function | Example | Description |
|----------|---------|-------------|
| `curl_request()` | `curl_request(url="http://example.com", method="GET")` | HTTP request |
| `list_available_tools()` | `list_available_tools()` | List all tools |
| `get_network_info()` | `get_network_info()` | Network info |

## 📊 Scan Types

### nmap scan_type Options
- `basic` - Basic port scan
- `service` - Service version detection
- `os` - OS detection
- `vuln` - Vulnerability scan
- `full` - Complete scan (slow)

### gobuster mode Options
- `dir` - Directory brute-forcing
- `dns` - DNS subdomain brute-forcing
- `vhost` - Virtual host brute-forcing

### wpscan enumerate Options
- `vp` - Vulnerable plugins
- `vt` - Vulnerable themes
- `u` - Users
- `vp,vt,u` - All of the above

## 🔐 Common Workflows

### Basic Web Pentest
```python
# 1. Technology detection
whatweb_scan(target="http://target.com")

# 2. WAF detection
wafw00f_scan(url="http://target.com")

# 3. Web vulnerability scan
nikto_scan(target="target.com", port="80")

# 4. Directory discovery
gobuster_scan(url="http://target.com", mode="dir")

# 5. SQL injection testing
sqlmap_scan(url="http://target.com/page.php?id=1")
```

### Network Discovery & Scanning
```python
# 1. Network discovery
netdiscover_scan(interface="eth0", range="192.168.1.0/24")

# 2. Port scan
nmap_scan(target="192.168.1.100", scan_type="service", ports="1-65535")

# 3. Exploit search
searchsploit_search(query="service_name version")

# 4. Service brute-force
hydra_attack(target="192.168.1.100", service="ssh", userlist="/path/to/users.txt", passlist="/path/to/passwords.txt")
```

### WordPress Assessment
```python
# 1. WordPress detection
whatweb_scan(target="http://wordpress-site.com")

# 2. Full WordPress scan
wpscan_scan(url="http://wordpress-site.com", enumerate="vp,vt,u")

# 3. Brute-force login
hydra_attack(target="wordpress-site.com", service="http-post-form", username="admin", passlist="/path/to/passwords.txt")
```

## 📁 File Locations

### Inside Container
```
/home/kaliuser/
├── kali_mcp_server.py      # MCP server
├── results/                 # Scan outputs
├── wordlists/              # Custom wordlists
└── targets/                # Target definitions

/usr/share/wordlists/       # Kali default wordlists
├── dirb/
├── dirbuster/
├── wfuzz/
└── rockyou.txt.gz
```

### On Host
```
./results/      → /home/kaliuser/results
./wordlists/    → /home/kaliuser/wordlists
./targets/      → /home/kaliuser/targets
```

## 🌐 Environment Variables

```bash
# In .env file
SCAN_TIMEOUT=600                # Scan timeout (seconds)
MAX_OUTPUT_SIZE=1048576         # Max output (bytes)
WPSCAN_API_TOKEN=your_token     # WPScan API token
```

## 🔍 Troubleshooting

### "Tool not found"
```bash
# Update container
docker-compose build --no-cache

# Check if installed
docker-compose run --rm kali-mcp which tool_name
```

### "Permission denied"
```bash
# Run with sudo inside container
docker-compose run --rm kali-mcp /bin/bash
sudo tool_name args
```

### "Timeout expired"
```bash
# Increase timeout
SCAN_TIMEOUT=1200 docker-compose run --rm kali-mcp
```

### "Out of memory"
```bash
# Increase memory limit in docker-compose.yml
deploy:
  resources:
    limits:
      memory: 16G
```

## 📝 Best Practices

### ✅ DO
- Test only authorized systems
- Document all scan activity
- Use rate limiting on production
- Back up important results
- Keep tools updated
- Review logs regularly

### ❌ DON'T
- Scan public IPs without permission
- Run aggressive scans on production
- Store sensitive data in results
- Share scan results publicly
- Ignore legal restrictions
- Skip logging and documentation

## 🎯 Common Target Formats

```python
# Single IP
target="192.168.1.100"

# IP range (CIDR)
target="192.168.1.0/24"

# Hostname
target="example.com"

# URL
url="http://example.com"
url="https://example.com:8443"

# Multiple targets (comma-separated in file)
# targets.txt:
# 192.168.1.100
# 192.168.1.101
# example.com
```

## 📚 Useful Wordlists

### Default Locations
```bash
# Dirb
/usr/share/wordlists/dirb/common.txt
/usr/share/wordlists/dirb/big.txt

# Wfuzz
/usr/share/wordlists/wfuzz/general/common.txt

# Rockyou (must extract first)
/usr/share/wordlists/rockyou.txt.gz
```

### Custom Wordlists
```bash
# Place in project wordlists/ directory
./wordlists/passwords/custom.txt
./wordlists/directories/custom.txt
```

## 🔗 Useful Resources

- [Kali Docs](https://www.kali.org/docs/)
- [Exploit-DB](https://www.exploit-db.com/)
- [SecLists](https://github.com/danielmiessler/SecLists)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [MCP Protocol](https://modelcontextprotocol.io/)

## ⚡ Performance Tips

- Use `masscan` for fast port discovery, then `nmap` for detailed scans
- Set appropriate timeouts based on target responsiveness
- Use smaller wordlists first, expand if needed
- Run resource-intensive scans during off-hours
- Monitor container resource usage: `docker stats`
- Clean up old results regularly

## 🆘 Emergency Commands

```bash
# Kill all running scans
docker-compose down

# Force remove container
docker rm -f kali-mcp-server

# Reset everything
docker-compose down -v
rm -rf results/*
docker system prune -a
```

---

**Remember: Always get written authorization before testing!**