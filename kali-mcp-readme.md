# Kali MCP Server

A comprehensive Model Context Protocol (MCP) server that provides access to 50+ essential Kali Linux security tools through a standardized interface. Built for educational web penetration testing in controlled environments.

## 🚨 Legal Disclaimer

**WARNING: This tool is for EDUCATIONAL PURPOSES ONLY**

- Only use on systems you own or have explicit written permission to test
- Unauthorized access to computer systems is illegal
- The authors assume NO liability for misuse
- Always comply with applicable laws and regulations
- Ensure you have proper authorization before conducting any security testing

## 📋 Features

### Tool Categories Included

**Information Gathering (10 tools)**
- nmap, masscan, dnsenum, dnsrecon, whois
- theharvester, sublist3r, fierce, dmitry, netdiscover

**Web Application Analysis (12 tools)**
- nikto, sqlmap, wpscan, dirb, dirbuster, gobuster
- wfuzz, whatweb, wafw00f, commix, skipfish, uniscan

**Vulnerability Analysis (8 tools)**
- searchsploit, metasploit, lynis, unix-privesc-check
- linpeas, wapiti, and more

**Password Attacks (8 tools)**
- john, hashcat, hydra, medusa, ncrack
- crowbar, patator, cewl

**Sniffing & Spoofing (5 tools)**
- tshark, tcpdump, ettercap, bettercap, responder

**Additional Utilities**
- netcat, socat, proxychains, tor, curl

### Security Features

✅ Input sanitization to prevent command injection
✅ Configurable timeouts to prevent hanging
✅ Output size limits to prevent memory issues
✅ Non-root execution with capability-based permissions
✅ Resource limits via Docker
✅ Comprehensive logging

## 🚀 Quick Start

### Prerequisites

- Docker (20.10+)
- Docker Compose (2.0+)
- At least 10GB free disk space
- 8GB RAM recommended

### Installation

1. **Clone or create the project directory:**

```bash
mkdir kali-mcp && cd kali-mcp
```

2. **Create the required files:**

Save the following files in your project directory:
- `server.py` - Main MCP server code
- `Dockerfile` - Container build instructions
- `docker-compose.yml` - Container orchestration

3. **Create required directories:**

```bash
mkdir -p results wordlists targets
```

4. **Build the Docker image:**

```bash
docker-compose build
```

⚠️ **Note:** First build will take 20-40 minutes as it downloads ~8GB of Kali Linux tools.

### Running the Server

#### Option 1: Stdio Mode (for MCP clients like Claude Desktop)

```bash
docker-compose run --rm kali-mcp
```

#### Option 2: Interactive Shell

```bash
docker-compose run --rm kali-mcp /bin/bash
```

Then run the server manually:
```bash
python3 kali_mcp_server.py
```

#### Option 3: Detached Mode

```bash
docker-compose up -d
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```bash
# Scan timeout in seconds (default: 600)
SCAN_TIMEOUT=600

# Max output size in bytes (default: 1MB)
MAX_OUTPUT_SIZE=1048576

# WPScan API token (optional, get from https://wpscan.com/)
WPSCAN_API_TOKEN=your_token_here
```

### Custom Wordlists

Place custom wordlists in the `./wordlists` directory:

```bash
# Download popular wordlists
cd wordlists
wget https://github.com/danielmiessler/SecLists/raw/master/Passwords/Common-Credentials/10-million-password-list-top-1000000.txt
```

## 📖 Usage Examples

### Using with Claude Desktop

Add to your Claude Desktop MCP configuration (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "kali-mcp": {
      "command": "docker",
      "args": ["compose", "run", "--rm", "kali-mcp"],
      "cwd": "/path/to/kali-mcp"
    }
  }
}
```

### Example Commands

**Port Scanning:**
```python
# Basic nmap scan
nmap_scan(target="192.168.1.100", scan_type="basic", ports="1-1000")

# Service detection
nmap_scan(target="192.168.1.100", scan_type="service", ports="1-65535")
```

**Web Vulnerability Scanning:**
```python
# Nikto web server scan
nikto_scan(target="example.com", port="80", ssl=False)

# SQL injection testing
sqlmap_scan(url="http://example.com/page.php?id=1")

# WordPress scan
wpscan_scan(url="http://example.com", enumerate="vp,vt,u")
```

**Directory Brute-forcing:**
```python
# Using dirb
dirb_scan(url="http://example.com", wordlist="/usr/share/wordlists/dirb/common.txt")

# Using gobuster
gobuster_scan(url="http://example.com", wordlist="/usr/share/wordlists/dirb/common.txt", mode="dir")
```

**Password Attacks:**
```python
# Hydra SSH brute-force
hydra_attack(target="192.168.1.100", service="ssh", username="admin", passlist="/home/kaliuser/wordlists/passwords.txt")

# John the Ripper
john_crack(hash_file="/home/kaliuser/hashes.txt", wordlist="/usr/share/wordlists/rockyou.txt")
```

**Exploit Search:**
```python
# Search by keyword
searchsploit_search(query="apache", search_type="term")

# Search by CVE
searchsploit_search(query="2024-1234", search_type="cve")
```

## 🛠️ Available MCP Tools

Run `list_available_tools()` to see all installed tools and their status.

### Core Tools (with MCP wrappers)

| Tool | Function | Purpose |
|------|----------|---------|
| nmap | `nmap_scan()` | Port scanning and service detection |
| nikto | `nikto_scan()` | Web server vulnerability scanning |
| sqlmap | `sqlmap_scan()` | SQL injection detection |
| wpscan | `wpscan_scan()` | WordPress vulnerability scanning |
| dirb | `dirb_scan()` | Directory brute-forcing |
| gobuster | `gobuster_scan()` | Fast directory/DNS brute-forcing |
| hydra | `hydra_attack()` | Network login cracking |
| john | `john_crack()` | Password hash cracking |
| searchsploit | `searchsploit_search()` | Exploit database search |
| tshark | `tshark_capture()` | Network packet capture |

...and 40+ more tools!

## 🔒 Security Best Practices

### Target Validation

Always validate targets before scanning:

```python
# Good: Specific internal IP
nmap_scan(target="192.168.1.100")

# Bad: Public IP without permission
# nmap_scan(target="8.8.8.8")  # DON'T DO THIS
```

### Rate Limiting

Use appropriate scan rates to avoid overwhelming targets:

```python
# Slower, more polite scan
masscan_scan(target="192.168.1.0/24", ports="80,443", rate="100")
```

### Log Everything

All scan results are automatically saved. Check the `results` directory:

```bash
ls -la results/
```

## 🐛 Troubleshooting

### Build Issues

**Problem:** Build fails due to network timeouts
```bash
# Solution: Retry with longer timeout
docker-compose build --build-arg BUILDKIT_PROGRESS=plain
```

**Problem:** Insufficient disk space
```bash
# Check available space
df -h

# Clean up Docker
docker system prune -a
```

### Runtime Issues

**Problem:** Tools require root/sudo
```bash
# Run specific commands with sudo inside container
docker-compose run --rm kali-mcp /bin/bash
sudo nmap -O target
```

**Problem:** Network tools not working
```bash
# Ensure proper capabilities
docker-compose run --cap-add=NET_ADMIN --cap-add=NET_RAW --rm kali-mcp
```

**Problem:** Timeout errors
```bash
# Increase timeout in .env
SCAN_TIMEOUT=1200
```

## 📊 Resource Requirements

### Minimum Requirements
- **CPU:** 2 cores
- **RAM:** 4GB
- **Disk:** 10GB free space
- **Network:** Internet for initial build

### Recommended Requirements
- **CPU:** 4+ cores
- **RAM:** 8GB+
- **Disk:** 20GB+ free space
- **Network:** Fast connection for tool updates

## 🔄 Updates

Update tools regularly:

```bash
# Rebuild with latest Kali packages
docker-compose build --no-cache

# Or update inside running container
docker-compose run --rm kali-mcp /bin/bash
sudo apt-get update && sudo apt-get dist-upgrade -y
```

## 📝 Logging

View logs:

```bash
# Follow logs in real-time
docker-compose logs -f

# View last 100 lines
docker-compose logs --tail=100
```

## 🤝 Contributing

Contributions welcome! To add new tools:

1. Add tool installation to `Dockerfile`
2. Create wrapper function in `server.py`
3. Add MCP `@mcp.tool()` decorator
4. Update documentation
5. Test thoroughly

## 📄 License

Educational use only. See LICENSE file for details.

## ⚠️ Known Limitations

- **GPU tools** (hashcat) may not work without GPU passthrough
- **Wireless tools** require physical wireless adapters
- **Metasploit** requires additional configuration
- **Some tools** need privileged mode (add `privileged: true` to docker-compose.yml)

## 📚 Additional Resources

- [Kali Linux Documentation](https://www.kali.org/docs/)
- [MCP Protocol Specification](https://modelcontextprotocol.io/)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [Penetration Testing Execution Standard](http://www.pentest-standard.org/)

## 🙏 Acknowledgments

- Kali Linux Team for the amazing security distribution
- Anthropic for the MCP protocol
- The open-source security community

---

**Remember: With great power comes great responsibility. Always get permission before testing.**