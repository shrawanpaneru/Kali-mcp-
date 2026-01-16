# Kali MCP Server .gitignore

# Environment and secrets
.env
*.key
*.pem
*.crt

# Scan results and outputs
results/
*.log
*.pcap
*.cap

# Wordlists (large files)
wordlists/*.txt
wordlists/*.gz
wordlists/passwords/
wordlists/directories/

# Target files (may contain sensitive info)
targets/
authorized-targets.txt

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/
*.egg-info/
dist/
build/

# Docker
.dockerignore

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# Logs
*.log
logs/

# Temporary files
*.tmp
*.temp
temp/
tmp/

# Backup files
*.bak
*.backup
backup/
*~

# Test outputs
test-results/
coverage/
.coverage
htmlcov/

# OS specific
Thumbs.db
.DS_Store
.Spotlight-V100
.Trashes

# Credentials and sensitive data
credentials.txt
passwords.txt
hashes.txt
secrets/
private/

# MCP Server specific
mcp-server.log
fastmcp.log

# Claude Desktop config (contains paths)
# Uncomment if you don't want to share your config
# claude_desktop_config.json

# Database files
*.db
*.sqlite
*.sqlite3

# Archives
*.zip
*.tar
*.tar.gz
*.rar
*.7z

# Keep directory structure but ignore contents
!results/.gitkeep
!wordlists/.gitkeep
!targets/.gitkeep