# Kali MCP Server - Installation Checklist

Use this checklist to ensure your installation is complete and working correctly.

## ☑️ Pre-Installation

- [ ] **System Requirements Met**
  - [ ] Docker 20.10+ installed
  - [ ] Docker Compose 2.0+ installed
  - [ ] At least 10GB free disk space
  - [ ] At least 4GB RAM available (8GB recommended)
  - [ ] Internet connection for downloads

- [ ] **Verify Docker**
  ```bash
  docker --version
  docker-compose --version
  docker ps  # Should run without errors
  ```

- [ ] **Legal Compliance**
  - [ ] Read and understood the legal disclaimer
  - [ ] Have written authorization for all target systems
  - [ ] Understand local computer security laws
  - [ ] Know the consequences of unauthorized access

## ☑️ File Setup

- [ ] **Project Directory Created**
  ```bash
  mkdir kali-mcp && cd kali-mcp
  ```

- [ ] **Core Files Present**
  - [ ] `server.py` - Main MCP server
  - [ ] `Dockerfile` - Container definition
  - [ ] `docker-compose.yml` - Orchestration config
  - [ ] `README.md` - Documentation
  - [ ] `PROJECT_STRUCTURE.md` - Directory layout
  - [ ] `QUICK_REFERENCE.md` - Command reference
  - [ ] `.gitignore` - Git ignore rules

- [ ] **Configuration Files**
  - [ ] `.env.example` - Template present
  - [ ] `.env` - Created from example and customized
  - [ ] `claude_desktop_config.json` - Configuration template

- [ ] **Scripts**
  - [ ] `setup.sh` - Setup script (chmod +x)
  - [ ] `test_server.py` - Test suite (chmod +x)

- [ ] **Directories Created**
  ```bash
  mkdir -p results wordlists targets
  touch results/.gitkeep wordlists/.gitkeep targets/.gitkeep
  ```

## ☑️ Configuration

- [ ] **Environment Variables**
  - [ ] `.env` file created from `.env.example`
  - [ ] `SCAN_TIMEOUT` set appropriately
  - [ ] `MAX_OUTPUT_SIZE` configured
  - [ ] `WPSCAN_API_TOKEN` added (if available)

- [ ] **Docker Compose Review**
  - [ ] Network mode appropriate for your setup
  - [ ] Resource limits suitable for your system
  - [ ] Volume mounts correct
  - [ ] Capabilities (NET_ADMIN, NET_RAW) enabled

- [ ] **File Permissions**
  ```bash
  chmod +x setup.sh test_server.py
  chmod 644 .env server.py
  ```

## ☑️ Installation

- [ ] **Run Setup Script** (Recommended)
  ```bash
  ./setup.sh
  ```

- [ ] **OR Manual Installation**
  - [ ] Build Docker image: `docker-compose build`
  - [ ] Verify image created: `docker images | grep kali-mcp`
  - [ ] Download wordlists (optional)

- [ ] **Build Time**
  - Expected: 20-40 minutes
  - Actual: _______ minutes
  - Any errors? (Note below)

## ☑️ Testing

- [ ] **Run Test Suite**
  ```bash
  docker-compose run --rm kali-mcp python3 /home/kaliuser/test_server.py
  ```

- [ ] **Test Results**
  - [ ] All tools found
  - [ ] Python environment OK
  - [ ] Network information retrieved
  - [ ] nmap test passed
  - [ ] searchsploit test passed
  - [ ] whatweb test passed

- [ ] **Manual Tool Tests**
  ```bash
  docker-compose run --rm kali-mcp which nmap
  docker-compose run --rm kali-mcp which nikto
  docker-compose run --rm kali-mcp which sqlmap
  ```

- [ ] **Interactive Shell Test**
  ```bash
  docker-compose run --rm kali-mcp /bin/bash
  # Inside container:
  nmap --version
  python3 --version
  exit
  ```

## ☑️ MCP Server Testing

- [ ] **Start MCP Server**
  ```bash
  docker-compose run --rm kali-mcp
  ```
  - [ ] Server starts without errors
  - [ ] No Python import errors
  - [ ] Tools load correctly

- [ ] **Test Basic Function** (if possible)
  - [ ] Can call `list_available_tools()`
  - [ ] Can call `nmap_scan()` with safe target
  - [ ] Results returned correctly

## ☑️ Claude Desktop Integration (Optional)

- [ ] **Config File Location**
  - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
  - Windows: `%APPDATA%\Claude\claude_desktop_config.json`
  - Linux: `~/.config/Claude/claude_desktop_config.json`

- [ ] **Configuration**
  - [ ] `claude_desktop_config.json` copied to correct location
  - [ ] `cwd` path updated to your project directory
  - [ ] Absolute path used (not relative)
  - [ ] JSON syntax valid

- [ ] **Claude Desktop**
  - [ ] Application restarted
  - [ ] MCP server appears in tools list
  - [ ] Can invoke tools from Claude
  - [ ] Results display correctly

## ☑️ Security Configuration

- [ ] **Container Security**
  - [ ] Running as non-root user (kaliuser)
  - [ ] Appropriate capabilities only (NET_ADMIN, NET_RAW)
  - [ ] Resource limits set
  - [ ] Network isolation configured

- [ ] **Access Control**
  - [ ] `.env` file permissions: 600 or 644
  - [ ] No sensitive data in version control
  - [ ] Results directory secured
  - [ ] API tokens stored securely

- [ ] **Target Validation**
  - [ ] `targets/authorized-targets.txt` created
  - [ ] All targets documented and authorized
  - [ ] Legal permissions obtained
  - [ ] Scan schedules documented

## ☑️ Operational Readiness

- [ ] **Documentation Review**
  - [ ] Read README.md completely
  - [ ] Reviewed QUICK_REFERENCE.md
  - [ ] Understand PROJECT_STRUCTURE.md
  - [ ] Know where to find help

- [ ] **Wordlists Ready**
  - [ ] Downloaded common wordlists (or know where they are)
  - [ ] Rockyou.txt available (if needed)
  - [ ] Custom wordlists prepared (if needed)

- [ ] **Logging Configured**
  - [ ] Log location known: `docker-compose logs`
  - [ ] Log retention policy understood
  - [ ] Can access historical logs

- [ ] **Backup Plan**
  - [ ] Know how to backup results
  - [ ] Know how to export scan data
  - [ ] Have recovery procedure

## ☑️ First Scan

- [ ] **Prepare First Target**
  - [ ] Target is authorized
  - [ ] Target documented in `targets/`
  - [ ] Network connectivity verified
  - [ ] Appropriate scan type selected

- [ ] **Execute First Scan**
  ```python
  # Example: Safe localhost scan
  nmap_scan(target="127.0.0.1", scan_type="basic", ports="22,80,443")
  ```
  - [ ] Scan completed successfully
  - [ ] Results viewable
  - [ ] Output saved to results/

- [ ] **Review Results**
  - [ ] Results format acceptable
  - [ ] Information actionable
  - [ ] No errors or warnings
  - [ ] Documentation updated

## ☑️ Troubleshooting

If any step fails, check:

- [ ] Docker daemon running: `docker ps`
- [ ] Sufficient resources: `docker stats`
- [ ] Network connectivity: `ping 8.8.8.8`
- [ ] Logs: `docker-compose logs`
- [ ] Disk space: `df -h`

## ☑️ Post-Installation

- [ ] **Team Onboarding** (if applicable)
  - [ ] Team members have access
  - [ ] Everyone read documentation
  - [ ] Roles and responsibilities defined
  - [ ] Communication channels established

- [ ] **Maintenance Schedule**
  - [ ] Weekly: Review logs
  - [ ] Monthly: Update tools
  - [ ] Quarterly: Security audit
  - [ ] Annually: Legal review

- [ ] **Success Criteria**
  - [ ] Can run scans reliably
  - [ ] Results are actionable
  - [ ] Team is trained
  - [ ] Legal compliance maintained

## 📋 Installation Notes

Use this space to note any issues or customizations:

**Build Duration:** _______________

**Disk Space Used:** _______________

**Errors Encountered:**
```
(Note any errors here)
```

**Customizations Made:**
```
(Note any changes to default configuration)
```

**Additional Tools Installed:**
```
(List any extra tools you added)
```

## ✅ Final Verification

- [ ] All checkboxes above are checked
- [ ] No critical errors remain
- [ ] Documentation is accessible
- [ ] Team is trained
- [ ] Ready for production use

**Installation Completed By:** _______________

**Date:** _______________

**Signature:** _______________

---

## 🎉 Installation Complete!

If all items are checked, your Kali MCP server is ready to use.

**Next Steps:**
1. Review QUICK_REFERENCE.md for common commands
2. Run your first authorized scan
3. Document all scanning activity
4. Stay legal and ethical!

**Remember:** With great power comes great responsibility. Always scan responsibly and legally!