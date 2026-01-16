# Kali MCP Server - Project Structure

## Directory Layout

```
kali-mcp/
├── server.py                      # Main MCP server with tool wrappers
├── Dockerfile                     # Container build instructions
├── docker-compose.yml             # Container orchestration
├── .env.example                   # Environment variables template
├── .env                          # Your local environment config (create from .env.example)
├── setup.sh                      # Automated setup script
├── test_server.py                # Test suite for validation
├── claude_desktop_config.json    # Claude Desktop MCP configuration
├── README.md                     # Main documentation
├── PROJECT_STRUCTURE.md          # This file
│
├── results/                      # Scan results (auto-created)
│   ├── nmap/
│   ├── nikto/
│   └── ...
│
├── wordlists/                    # Custom wordlists (auto-created)
│   ├── passwords/
│   │   ├── rockyou.txt
│   │   └── common-passwords.txt
│   └── directories/
│       └── common.txt
│
└── targets/                      # Target definitions (auto-created)
    └── authorized-targets.txt
```

## File Descriptions

### Core Files

#### `server.py`
- **Purpose**: Main MCP server implementation
- **Size**: ~1000 lines
- **Contains**:
  - 50+ tool wrapper functions
  - Input sanitization
  - Command execution logic
  - Error handling
  - FastMCP integration

#### `Dockerfile`
- **Purpose**: Defines the container image
- **Base Image**: kalilinux/kali-rolling:latest
- **Installs**:
  - kali-linux-large metapackage (600+ tools)
  - Python 3 + pip
  - FastMCP and dependencies
  - Security tools and utilities

#### `docker-compose.yml`
- **Purpose**: Container orchestration
- **Configures**:
  - Network settings
  - Volume mounts
  - Capabilities (NET_ADMIN, NET_RAW)
  - Resource limits
  - Environment variables

### Configuration Files

#### `.env.example`
- **Purpose**: Template for environment variables
- **Copy to**: `.env` and customize
- **Contains**:
  - Scan timeouts
  - Output limits
  - API tokens
  - Feature flags

#### `claude_desktop_config.json`
- **Purpose**: Claude Desktop MCP configuration
- **Location**: 
  - macOS: `~/Library/Application Support/Claude/`
  - Windows: `%APPDATA%\Claude\`
  - Linux: `~/.config/Claude/`
- **Contains**: MCP server connection details

### Scripts

#### `setup.sh`
- **Purpose**: Automated setup and installation
- **Functions**:
  - Checks prerequisites (Docker, Docker Compose)
  - Creates required directories
  - Downloads common wordlists
  - Builds Docker image
  - Runs basic tests

#### `test_server.py`
- **Purpose**: Test suite for validation
- **Tests**:
  - Tool availability
  - Python environment
  - Network functionality
  - Individual tools (nmap, searchsploit, etc.)

### Documentation

#### `README.md`
- **Purpose**: Main documentation
- **Sections**:
  - Legal disclaimer
  - Features overview
  - Installation instructions
  - Usage examples
  - Troubleshooting
  - Security best practices

## Data Directories

### `results/`
- **Purpose**: Store scan outputs
- **Auto-created**: Yes
- **Structure**: Organized by tool
- **Permissions**: Read/write for kaliuser

### `wordlists/`
- **Purpose**: Custom password/directory lists
- **Auto-created**: Yes
- **Default Lists**:
  - rockyou.txt (common passwords)
  - SecLists common passwords
  - Dirb wordlists (from Kali)

### `targets/`
- **Purpose**: Authorized target definitions
- **Auto-created**: Yes
- **Usage**: Document approved scan targets
- **Format**: Plain text, one target per line

## Docker Volumes

Defined in `docker-compose.yml`:

```yaml
volumes:
  - ./results:/home/kaliuser/results        # Scan outputs
  - ./wordlists:/home/kaliuser/wordlists:ro # Read-only wordlists
  - ./targets:/home/kaliuser/targets:ro     # Read-only targets
```

## Installation Steps

1. **Create project directory**:
   ```bash
   mkdir kali-mcp && cd kali-mcp
   ```

2. **Add all files**:
   - Copy all provided files into the directory
   - Ensure proper permissions on scripts:
     ```bash
     chmod +x setup.sh test_server.py
     ```

3. **Run setup**:
   ```bash
   ./setup.sh
   ```

4. **Configure Claude Desktop** (optional):
   - Copy `claude_desktop_config.json` to appropriate location
   - Update `cwd` path to your project directory
   - Restart Claude Desktop

## Usage Workflow

### 1. Start Server
```bash
docker-compose run --rm kali-mcp
```

### 2. Use Tools via MCP
Claude Desktop or other MCP clients can now call tools:
- `nmap_scan(target="192.168.1.1")`
- `nikto_scan(target="example.com")`
- etc.

### 3. View Results
```bash
ls -la results/
```

### 4. Update Tools
```bash
docker-compose build --no-cache
```

## Security Model

### Input Sanitization
- All user inputs sanitized in `server.py`
- Dangerous characters removed
- Command injection prevention

### Container Isolation
- Non-root user (kaliuser)
- Capability-based permissions
- Resource limits
- Network isolation options

### Access Control
- Volume mounts read-only where appropriate
- Results directory for output only
- No write access to system directories

## Extending the Server

### Adding New Tools

1. **Install in Dockerfile**:
   ```dockerfile
   RUN apt-get install -y your-tool
   ```

2. **Create wrapper in server.py**:
   ```python
   @mcp.tool()
   def your_tool(target: str) -> str:
       target = sanitize_input(target)
       cmd = ["your-tool", target]
       result = run_command(cmd)
       return result["output"]
   ```

3. **Rebuild container**:
   ```bash
   docker-compose build
   ```

### Adding Custom Wordlists

```bash
# Add to wordlists directory
cp /path/to/custom-list.txt wordlists/

# Use in scans
dirb_scan(url="http://target", wordlist="/home/kaliuser/wordlists/custom-list.txt")
```

## Maintenance

### Regular Updates
```bash
# Update Kali packages
docker-compose run --rm kali-mcp /bin/bash
sudo apt-get update && sudo apt-get dist-upgrade -y

# Or rebuild entirely
docker-compose build --no-cache
```

### Clean Up
```bash
# Remove old results
rm -rf results/*

# Clean Docker
docker system prune -a

# Remove volumes
docker-compose down -v
```

### Backup
```bash
# Backup important data
tar -czf kali-mcp-backup.tar.gz results/ wordlists/ .env

# Restore
tar -xzf kali-mcp-backup.tar.gz
```

## Troubleshooting

### Build Issues
- Check Docker version: `docker --version`
- Ensure sufficient disk space: `df -h`
- Clear Docker cache: `docker system prune -a`

### Runtime Issues
- Check logs: `docker-compose logs`
- Test tools manually: `docker-compose run --rm kali-mcp /bin/bash`
- Verify network: `docker-compose run --rm kali-mcp ip addr`

### Permission Issues
- Ensure scripts are executable: `chmod +x setup.sh test_server.py`
- Check volume permissions: `ls -la results/ wordlists/`

## Resource Usage

### Disk Space
- Docker image: ~8GB
- Container runtime: +1GB
- Results/logs: Variable (plan for 5GB+)
- **Total**: ~15GB recommended

### Memory
- Minimum: 4GB
- Recommended: 8GB
- Some tools (hashcat) may need more

### CPU
- Minimum: 2 cores
- Recommended: 4+ cores
- Parallel scans benefit from more cores

## Additional Notes

- All scan activity should be logged
- Always get written permission before scanning
- Review and comply with applicable laws
- Test in isolated lab environment first
- Back up important results regularly

## Version History

- **v1.0.0** - Initial release with 50+ tools
- Includes: Information gathering, web analysis, vulnerability assessment, password attacks, network sniffing

## License & Legal

Educational use only. See main README.md for full legal disclaimer.

**Remember**: Unauthorized access to computer systems is illegal.