#!/usr/bin/env python3
"""
Kali MCP Server - Security Tools Integration
Full Kali Linux installation with 50+ essential tools wrapped as MCP functions
"""

import subprocess
import shlex
import re
import os
from typing import Optional
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("kali-mcp")

# Configuration
TIMEOUT = int(os.getenv("SCAN_TIMEOUT", "600"))  # 10 minutes default
MAX_OUTPUT_SIZE = int(os.getenv("MAX_OUTPUT_SIZE", "1048576"))  # 1MB

def sanitize_input(value: str) -> str:
    """Sanitize input to prevent command injection"""
    # Remove dangerous characters
    dangerous = [";", "&", "|", "`", "$", "(", ")", "<", ">", "\n", "\r"]
    for char in dangerous:
        value = value.replace(char, "")
    return value.strip()

def run_command(cmd: list, timeout: int = TIMEOUT) -> dict:
    """Execute command safely and return results"""
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False
        )
        
        output = result.stdout + result.stderr
        if len(output) > MAX_OUTPUT_SIZE:
            output = output[:MAX_OUTPUT_SIZE] + "\n[OUTPUT TRUNCATED]"
        
        return {
            "success": result.returncode == 0,
            "output": output,
            "returncode": result.returncode
        }
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "output": f"Command timed out after {timeout} seconds",
            "returncode": -1
        }
    except Exception as e:
        return {
            "success": False,
            "output": f"Error executing command: {str(e)}",
            "returncode": -1
        }

# =============================================================================
# INFORMATION GATHERING TOOLS
# =============================================================================

@mcp.tool()
def nmap_scan(target: str, scan_type: str = "basic", ports: str = "1-1000") -> str:
    """
    Run nmap port scan
    
    Args:
        target: Target IP or domain (e.g., "192.168.1.1" or "example.com")
        scan_type: Type of scan - "basic", "service", "os", "vuln", "full"
        ports: Port range (e.g., "80,443" or "1-65535")
    """
    target = sanitize_input(target)
    ports = sanitize_input(ports)
    
    scan_options = {
        "basic": ["-Pn"],
        "service": ["-Pn", "-sV"],
        "os": ["-Pn", "-O"],
        "vuln": ["-Pn", "--script=vuln"],
        "full": ["-Pn", "-sV", "-sC", "-O", "-A"]
    }
    
    options = scan_options.get(scan_type, ["-Pn"])
    cmd = ["nmap"] + options + ["-p", ports, target]
    
    result = run_command(cmd)
    return result["output"]

@mcp.tool()
def masscan_scan(target: str, ports: str = "80,443", rate: str = "1000") -> str:
    """
    Fast port scanner using masscan
    
    Args:
        target: Target IP or CIDR range (e.g., "192.168.1.0/24")
        ports: Ports to scan (e.g., "80,443" or "1-1000")
        rate: Packets per second (default: 1000)
    """
    target = sanitize_input(target)
    ports = sanitize_input(ports)
    rate = sanitize_input(rate)
    
    cmd = ["masscan", target, "-p", ports, "--rate", rate]
    result = run_command(cmd)
    return result["output"]

@mcp.tool()
def dnsenum_scan(domain: str) -> str:
    """
    DNS enumeration using dnsenum
    
    Args:
        domain: Target domain (e.g., "example.com")
    """
    domain = sanitize_input(domain)
    cmd = ["dnsenum", domain]
    result = run_command(cmd)
    return result["output"]

@mcp.tool()
def dnsrecon_scan(domain: str, scan_type: str = "std") -> str:
    """
    DNS reconnaissance using dnsrecon
    
    Args:
        domain: Target domain
        scan_type: Type - "std" (standard), "axfr" (zone transfer), "bing" (bing search)
    """
    domain = sanitize_input(domain)
    cmd = ["dnsrecon", "-d", domain, "-t", scan_type]
    result = run_command(cmd)
    return result["output"]

@mcp.tool()
def whois_lookup(target: str) -> str:
    """
    WHOIS lookup for domain or IP
    
    Args:
        target: Domain or IP address
    """
    target = sanitize_input(target)
    cmd = ["whois", target]
    result = run_command(cmd)
    return result["output"]

@mcp.tool()
def theharvester_scan(domain: str, source: str = "google") -> str:
    """
    Email and subdomain harvesting
    
    Args:
        domain: Target domain
        source: Data source - "google", "bing", "linkedin", "twitter"
    """
    domain = sanitize_input(domain)
    cmd = ["theHarvester", "-d", domain, "-b", source]
    result = run_command(cmd, timeout=300)
    return result["output"]

@mcp.tool()
def sublist3r_scan(domain: str) -> str:
    """
    Subdomain enumeration using Sublist3r
    
    Args:
        domain: Target domain
    """
    domain = sanitize_input(domain)
    cmd = ["sublist3r", "-d", domain]
    result = run_command(cmd, timeout=300)
    return result["output"]

@mcp.tool()
def netdiscover_scan(interface: str = "eth0", range: str = "") -> str:
    """
    Network discovery tool
    
    Args:
        interface: Network interface (e.g., "eth0")
        range: IP range to scan (e.g., "192.168.1.0/24")
    """
    interface = sanitize_input(interface)
    cmd = ["netdiscover", "-i", interface, "-P"]
    if range:
        range = sanitize_input(range)
        cmd.extend(["-r", range])
    result = run_command(cmd, timeout=120)
    return result["output"]

# =============================================================================
# WEB APPLICATION ANALYSIS TOOLS
# =============================================================================

@mcp.tool()
def nikto_scan(target: str, port: str = "80", ssl: bool = False) -> str:
    """
    Web server vulnerability scanner
    
    Args:
        target: Target host (IP or domain)
        port: Target port (default: 80)
        ssl: Use SSL/TLS (default: False)
    """
    target = sanitize_input(target)
    port = sanitize_input(port)
    
    cmd = ["nikto", "-h", target, "-p", port]
    if ssl:
        cmd.append("-ssl")
    
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def sqlmap_scan(url: str, data: str = "", cookie: str = "") -> str:
    """
    SQL injection detection and exploitation
    
    Args:
        url: Target URL
        data: POST data (optional)
        cookie: Cookie value (optional)
    """
    url = sanitize_input(url)
    cmd = ["sqlmap", "-u", url, "--batch", "--risk=1", "--level=1"]
    
    if data:
        data = sanitize_input(data)
        cmd.extend(["--data", data])
    if cookie:
        cookie = sanitize_input(cookie)
        cmd.extend(["--cookie", cookie])
    
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def wpscan_scan(url: str, enumerate: str = "vp,vt,u") -> str:
    """
    WordPress vulnerability scanner
    
    Args:
        url: WordPress site URL
        enumerate: What to enumerate - "vp" (plugins), "vt" (themes), "u" (users)
    """
    url = sanitize_input(url)
    cmd = ["wpscan", "--url", url, "--enumerate", enumerate]
    
    api_token = os.getenv("WPSCAN_API_TOKEN")
    if api_token:
        cmd.extend(["--api-token", api_token])
    
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def dirb_scan(url: str, wordlist: str = "/usr/share/wordlists/dirb/common.txt") -> str:
    """
    Web content scanner / directory brute-forcer
    
    Args:
        url: Target URL
        wordlist: Path to wordlist file
    """
    url = sanitize_input(url)
    cmd = ["dirb", url, wordlist]
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def gobuster_scan(url: str, wordlist: str = "/usr/share/wordlists/dirb/common.txt", mode: str = "dir") -> str:
    """
    Directory/file & DNS brute-forcing tool
    
    Args:
        url: Target URL or domain
        wordlist: Path to wordlist
        mode: Scan mode - "dir" (directory), "dns" (subdomain), "vhost" (virtual host)
    """
    url = sanitize_input(url)
    cmd = ["gobuster", mode, "-u", url, "-w", wordlist, "-q"]
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def wfuzz_scan(url: str, wordlist: str = "/usr/share/wordlists/wfuzz/general/common.txt") -> str:
    """
    Web application fuzzer
    
    Args:
        url: Target URL with FUZZ keyword (e.g., "http://example.com/FUZZ")
        wordlist: Path to wordlist
    """
    url = sanitize_input(url)
    cmd = ["wfuzz", "-w", wordlist, "--hc", "404", url]
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def whatweb_scan(target: str) -> str:
    """
    Web technology identifier
    
    Args:
        target: Target URL or IP
    """
    target = sanitize_input(target)
    cmd = ["whatweb", target, "-v"]
    result = run_command(cmd)
    return result["output"]

@mcp.tool()
def wafw00f_scan(url: str) -> str:
    """
    Web Application Firewall detection
    
    Args:
        url: Target URL
    """
    url = sanitize_input(url)
    cmd = ["wafw00f", url]
    result = run_command(cmd)
    return result["output"]

@mcp.tool()
def commix_scan(url: str, data: str = "") -> str:
    """
    Command injection vulnerability scanner
    
    Args:
        url: Target URL
        data: POST data (optional)
    """
    url = sanitize_input(url)
    cmd = ["commix", "--url", url, "--batch"]
    
    if data:
        data = sanitize_input(data)
        cmd.extend(["--data", data])
    
    result = run_command(cmd, timeout=600)
    return result["output"]

# =============================================================================
# VULNERABILITY ANALYSIS TOOLS
# =============================================================================

@mcp.tool()
def searchsploit_search(query: str, search_type: str = "term") -> str:
    """
    Search exploit database
    
    Args:
        query: Search term or CVE number
        search_type: "term" (keyword) or "cve" (CVE number)
    """
    query = sanitize_input(query)
    
    if search_type == "cve":
        cmd = ["searchsploit", "--cve", query]
    else:
        cmd = ["searchsploit", query]
    
    result = run_command(cmd)
    return result["output"]

@mcp.tool()
def lynis_audit(scan_type: str = "system") -> str:
    """
    Security auditing tool for Unix systems
    
    Args:
        scan_type: "system" (full system audit) or "quick" (quick scan)
    """
    cmd = ["lynis", "audit", scan_type, "--quick"]
    result = run_command(cmd, timeout=300)
    return result["output"]

# =============================================================================
# PASSWORD ATTACK TOOLS
# =============================================================================

@mcp.tool()
def john_crack(hash_file: str, wordlist: str = "/usr/share/wordlists/rockyou.txt") -> str:
    """
    John the Ripper password cracker
    
    Args:
        hash_file: Path to file containing password hashes
        wordlist: Path to wordlist
    """
    cmd = ["john", "--wordlist=" + wordlist, hash_file]
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def hydra_attack(target: str, service: str, username: str = "", userlist: str = "", 
                 password: str = "", passlist: str = "") -> str:
    """
    Network login cracker
    
    Args:
        target: Target IP or hostname
        service: Service to attack (ssh, ftp, http-get, etc.)
        username: Single username (optional)
        userlist: Path to username list (optional)
        password: Single password (optional)
        passlist: Path to password list (optional)
    """
    target = sanitize_input(target)
    service = sanitize_input(service)
    
    cmd = ["hydra"]
    
    if username:
        cmd.extend(["-l", sanitize_input(username)])
    elif userlist:
        cmd.extend(["-L", userlist])
    
    if password:
        cmd.extend(["-p", sanitize_input(password)])
    elif passlist:
        cmd.extend(["-P", passlist])
    
    cmd.extend([target, service])
    
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def medusa_attack(target: str, service: str, username: str = "", passlist: str = "") -> str:
    """
    Speedy parallel password cracker
    
    Args:
        target: Target IP or hostname
        service: Service module (ssh, ftp, http, etc.)
        username: Username to test
        passlist: Path to password list
    """
    target = sanitize_input(target)
    service = sanitize_input(service)
    username = sanitize_input(username)
    
    cmd = ["medusa", "-h", target, "-M", service, "-u", username, "-P", passlist]
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def hashcat_crack(hash_value: str, hash_type: str, wordlist: str) -> str:
    """
    Advanced password recovery (Note: requires GPU, may not work in container)
    
    Args:
        hash_value: Hash to crack
        hash_type: Hash type code (e.g., "0" for MD5, "1000" for NTLM)
        wordlist: Path to wordlist
    """
    hash_value = sanitize_input(hash_value)
    hash_type = sanitize_input(hash_type)
    
    cmd = ["hashcat", "-m", hash_type, "-a", "0", hash_value, wordlist]
    result = run_command(cmd, timeout=600)
    return result["output"]

@mcp.tool()
def cewl_wordlist(url: str, depth: str = "2", min_length: str = "6") -> str:
    """
    Generate custom wordlist from website
    
    Args:
        url: Target URL
        depth: Crawl depth
        min_length: Minimum word length
    """
    url = sanitize_input(url)
    depth = sanitize_input(depth)
    min_length = sanitize_input(min_length)
    
    cmd = ["cewl", "-d", depth, "-m", min_length, url]
    result = run_command(cmd, timeout=300)
    return result["output"]

# =============================================================================
# WIRELESS ATTACK TOOLS (Limited in container environment)
# =============================================================================

@mcp.tool()
def aircrack_info() -> str:
    """
    Display aircrack-ng suite information and availability
    Note: Wireless tools require proper hardware and may not work in containers
    """
    cmd = ["aircrack-ng", "--help"]
    result = run_command(cmd)
    return result["output"]

# =============================================================================
# SNIFFING & SPOOFING TOOLS
# =============================================================================

@mcp.tool()
def tshark_capture(interface: str = "eth0", count: str = "100", filter: str = "") -> str:
    """
    Capture network packets using tshark
    
    Args:
        interface: Network interface
        count: Number of packets to capture
        filter: Display filter (e.g., "http", "tcp.port==80")
    """
    interface = sanitize_input(interface)
    count = sanitize_input(count)
    
    cmd = ["tshark", "-i", interface, "-c", count]
    if filter:
        filter = sanitize_input(filter)
        cmd.extend(["-Y", filter])
    
    result = run_command(cmd, timeout=120)
    return result["output"]

@mcp.tool()
def tcpdump_capture(interface: str = "eth0", count: str = "100", filter: str = "") -> str:
    """
    Capture network packets using tcpdump
    
    Args:
        interface: Network interface
        count: Number of packets to capture
        filter: BPF filter (e.g., "port 80", "host 192.168.1.1")
    """
    interface = sanitize_input(interface)
    count = sanitize_input(count)
    
    cmd = ["tcpdump", "-i", interface, "-c", count]
    if filter:
        filter = sanitize_input(filter)
        cmd.append(filter)
    
    result = run_command(cmd, timeout=120)
    return result["output"]

# =============================================================================
# UTILITY TOOLS
# =============================================================================

@mcp.tool()
def netcat_connect(host: str, port: str, send_data: str = "") -> str:
    """
    Network utility for reading/writing network connections
    
    Args:
        host: Target host
        port: Target port
        send_data: Data to send (optional)
    """
    host = sanitize_input(host)
    port = sanitize_input(port)
    
    cmd = ["nc", "-v", "-w", "5", host, port]
    
    if send_data:
        result = subprocess.run(
            cmd,
            input=send_data,
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout + result.stderr
    
    result = run_command(cmd, timeout=10)
    return result["output"]

@mcp.tool()
def curl_request(url: str, method: str = "GET", headers: str = "", data: str = "") -> str:
    """
    Make HTTP request using curl
    
    Args:
        url: Target URL
        method: HTTP method (GET, POST, PUT, DELETE)
        headers: Headers as comma-separated KEY:VALUE pairs
        data: Request body data
    """
    url = sanitize_input(url)
    method = sanitize_input(method).upper()
    
    cmd = ["curl", "-X", method, "-i", url]
    
    if headers:
        for header in headers.split(","):
            cmd.extend(["-H", header.strip()])
    
    if data:
        cmd.extend(["-d", data])
    
    result = run_command(cmd, timeout=30)
    return result["output"]

# =============================================================================
# SYSTEM INFORMATION
# =============================================================================

@mcp.tool()
def list_available_tools() -> str:
    """
    List all available security tools in the container
    """
    tools = [
        "nmap", "masscan", "nikto", "sqlmap", "wpscan", "dirb", "gobuster",
        "wfuzz", "hydra", "john", "hashcat", "aircrack-ng", "wireshark",
        "metasploit", "burpsuite", "zaproxy", "searchsploit", "exploitdb",
        "theharvester", "sublist3r", "dnsenum", "dnsrecon", "fierce",
        "whatweb", "wafw00f", "commix", "netcat", "socat", "proxychains"
    ]
    
    output = "Available Security Tools:\n\n"
    for tool in tools:
        cmd = ["which", tool]
        result = subprocess.run(cmd, capture_output=True, text=True)
        status = "✓ Installed" if result.returncode == 0 else "✗ Not found"
        output += f"{tool:20s} {status}\n"
    
    return output

@mcp.tool()
def get_network_info() -> str:
    """
    Get container network information
    """
    cmd = ["ip", "addr", "show"]
    result = run_command(cmd)
    return result["output"]

if __name__ == "__main__":
    mcp.run()