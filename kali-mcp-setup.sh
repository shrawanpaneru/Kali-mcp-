#!/bin/bash

# Kali MCP Server Setup Script
# This script helps you set up the Kali MCP server quickly

set -e

echo "=================================================="
echo "   Kali MCP Server Setup"
echo "=================================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if Docker is installed
echo -n "Checking Docker installation... "
if ! command -v docker &> /dev/null; then
    echo -e "${RED}FAILED${NC}"
    echo "Docker is not installed. Please install Docker first:"
    echo "  https://docs.docker.com/get-docker/"
    exit 1
fi
echo -e "${GREEN}OK${NC}"

# Check if Docker Compose is installed
echo -n "Checking Docker Compose installation... "
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo -e "${RED}FAILED${NC}"
    echo "Docker Compose is not installed. Please install Docker Compose:"
    echo "  https://docs.docker.com/compose/install/"
    exit 1
fi
echo -e "${GREEN}OK${NC}"

# Check available disk space
echo -n "Checking disk space... "
AVAILABLE_SPACE=$(df -BG . | tail -1 | awk '{print $4}' | sed 's/G//')
if [ "$AVAILABLE_SPACE" -lt 10 ]; then
    echo -e "${YELLOW}WARNING${NC}"
    echo "Only ${AVAILABLE_SPACE}GB available. At least 10GB recommended."
    echo -n "Continue anyway? (y/n): "
    read -r response
    if [[ ! "$response" =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo -e "${GREEN}OK (${AVAILABLE_SPACE}GB available)${NC}"
fi

# Create required directories
echo "Creating required directories..."
mkdir -p results wordlists targets
echo -e "${GREEN}✓${NC} Created: results/, wordlists/, targets/"

# Copy .env.example to .env if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo -e "${GREEN}✓${NC} Created .env from .env.example"
    echo -e "${YELLOW}⚠${NC}  Please edit .env to configure your settings"
else
    echo -e "${YELLOW}⚠${NC}  .env already exists, skipping"
fi

# Download common wordlists (optional)
echo ""
echo -n "Download common wordlists? (rockyou.txt, dirb, etc.) [y/N]: "
read -r download_wordlists
if [[ "$download_wordlists" =~ ^[Yy]$ ]]; then
    echo "Downloading wordlists..."
    
    # Create wordlists subdirectories
    mkdir -p wordlists/passwords wordlists/directories
    
    # Download rockyou.txt (compressed)
    if [ ! -f wordlists/passwords/rockyou.txt ]; then
        echo "  → Downloading rockyou.txt.gz..."
        wget -q -O wordlists/passwords/rockyou.txt.gz \
            https://github.com/brannondorsey/naive-hashcat/releases/download/data/rockyou.txt
        if [ -f wordlists/passwords/rockyou.txt.gz ]; then
            echo "  → Extracting rockyou.txt..."
            gunzip wordlists/passwords/rockyou.txt.gz 2>/dev/null || true
            echo -e "${GREEN}✓${NC} Downloaded rockyou.txt"
        fi
    else
        echo -e "${YELLOW}⚠${NC}  rockyou.txt already exists"
    fi
    
    # Download SecLists common passwords
    if [ ! -f wordlists/passwords/common-passwords.txt ]; then
        echo "  → Downloading common passwords..."
        wget -q -O wordlists/passwords/common-passwords.txt \
            https://raw.githubusercontent.com/danielmiessler/SecLists/master/Passwords/Common-Credentials/10-million-password-list-top-10000.txt
        echo -e "${GREEN}✓${NC} Downloaded common-passwords.txt"
    fi
    
    echo -e "${GREEN}✓${NC} Wordlists downloaded"
else
    echo "Skipping wordlist download"
fi

# Build Docker image
echo ""
echo "=================================================="
echo "Building Docker image..."
echo "This will take 20-40 minutes on first run."
echo "=================================================="
echo ""
echo -n "Proceed with build? [Y/n]: "
read -r build_now
if [[ ! "$build_now" =~ ^[Nn]$ ]]; then
    echo "Building kali-mcp image..."
    docker-compose build
    echo ""
    echo -e "${GREEN}✓${NC} Docker image built successfully!"
else
    echo "Skipping build. Run 'docker-compose build' when ready."
fi

# Test the installation
echo ""
echo "=================================================="
echo "Testing installation..."
echo "=================================================="
echo ""

if docker images | grep -q "kali-mcp"; then
    echo -e "${GREEN}✓${NC} Docker image exists"
    
    echo "Testing tool availability..."
    docker-compose run --rm kali-mcp which nmap > /dev/null 2>&1
    echo -e "${GREEN}✓${NC} nmap available"
    
    docker-compose run --rm kali-mcp which nikto > /dev/null 2>&1
    echo -e "${GREEN}✓${NC} nikto available"
    
    docker-compose run --rm kali-mcp which sqlmap > /dev/null 2>&1
    echo -e "${GREEN}✓${NC} sqlmap available"
    
    echo ""
    echo -e "${GREEN}Installation successful!${NC}"
else
    echo -e "${YELLOW}⚠${NC}  Docker image not built yet. Run: docker-compose build"
fi

# Claude Desktop configuration
echo ""
echo "=================================================="
echo "Claude Desktop Configuration"
echo "=================================================="
echo ""
echo "To use with Claude Desktop, add this to your config file:"
echo ""
echo -e "${YELLOW}Location:${NC}"
echo "  macOS:   ~/Library/Application Support/Claude/claude_desktop_config.json"
echo "  Windows: %APPDATA%\\Claude\\claude_desktop_config.json"
echo "  Linux:   ~/.config/Claude/claude_desktop_config.json"
echo ""
echo -e "${YELLOW}Current directory:${NC} $(pwd)"
echo ""
echo "See claude_desktop_config.json for the full configuration."
echo ""

# Usage examples
echo "=================================================="
echo "Quick Start Commands"
echo "=================================================="
echo ""
echo "Run MCP server (stdio mode):"
echo "  docker-compose run --rm kali-mcp"
echo ""
echo "Interactive shell:"
echo "  docker-compose run --rm kali-mcp /bin/bash"
echo ""
echo "Run specific tool:"
echo "  docker-compose run --rm kali-mcp nmap -sn 192.168.1.0/24"
echo ""
echo "View logs:"
echo "  docker-compose logs -f"
echo ""
echo "Update tools:"
echo "  docker-compose build --no-cache"
echo ""

echo "=================================================="
echo "Setup Complete!"
echo "=================================================="
echo ""
echo -e "${GREEN}✓${NC} Kali MCP server is ready to use"
echo ""
echo -e "${YELLOW}⚠${NC}  IMPORTANT:"
echo "  - Only scan systems you own or have permission to test"
echo "  - Review .env for configuration options"
echo "  - Check README.md for usage examples"
echo ""
echo "For help: cat README.md"
echo ""