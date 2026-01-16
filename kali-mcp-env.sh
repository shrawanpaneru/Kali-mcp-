# Kali MCP Server Environment Configuration
# Copy this file to .env and update with your values

# Scan timeout in seconds (default: 600 = 10 minutes)
SCAN_TIMEOUT=600

# Maximum output size in bytes (default: 1048576 = 1MB)
MAX_OUTPUT_SIZE=1048576

# WPScan API Token (optional)
# Get your free token at: https://wpscan.com/api
# Free tier: 25 requests/day
WPSCAN_API_TOKEN=

# Network configuration
# Uncomment and configure if needed
# PROXY_HOST=
# PROXY_PORT=

# Container resource limits (adjust based on your system)
# CPU_LIMIT=4
# MEMORY_LIMIT=8G

# Logging level (DEBUG, INFO, WARNING, ERROR)
LOG_LEVEL=INFO

# Custom wordlist paths (optional)
# CUSTOM_WORDLIST_DIR=/path/to/wordlists

# Target validation (comma-separated allowed IP ranges)
# ALLOWED_TARGETS=192.168.1.0/24,10.0.0.0/8

# Enable/disable specific tool categories
ENABLE_WEB_TOOLS=true
ENABLE_PASSWORD_TOOLS=true
ENABLE_NETWORK_TOOLS=true
ENABLE_WIRELESS_TOOLS=false