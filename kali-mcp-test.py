#!/usr/bin/env python3
"""
Test script for Kali MCP Server
Tests basic functionality of wrapped tools
"""

import subprocess
import sys
import json

def test_tool_availability():
    """Test if key tools are installed"""
    print("=" * 60)
    print("Testing Tool Availability")
    print("=" * 60)
    
    tools = [
        "nmap", "nikto", "sqlmap", "wpscan", "dirb", "gobuster",
        "hydra", "john", "searchsploit", "masscan", "whatweb"
    ]
    
    passed = 0
    failed = 0
    
    for tool in tools:
        try:
            result = subprocess.run(
                ["which", tool],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                print(f"✓ {tool:15s} Found at: {result.stdout.strip()}")
                passed += 1
            else:
                print(f"✗ {tool:15s} NOT FOUND")
                failed += 1
        except Exception as e:
            print(f"✗ {tool:15s} Error: {str(e)}")
            failed += 1
    
    print(f"\nResults: {passed} passed, {failed} failed")
    return failed == 0

def test_nmap():
    """Test nmap functionality"""
    print("\n" + "=" * 60)
    print("Testing nmap")
    print("=" * 60)
    
    try:
        # Simple localhost scan
        result = subprocess.run(
            ["nmap", "-p", "22,80,443", "127.0.0.1"],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print("✓ nmap executed successfully")
            print("\nOutput preview:")
            print(result.stdout[:500])
            return True
        else:
            print(f"✗ nmap failed with return code {result.returncode}")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"✗ Error running nmap: {str(e)}")
        return False

def test_searchsploit():
    """Test searchsploit functionality"""
    print("\n" + "=" * 60)
    print("Testing searchsploit")
    print("=" * 60)
    
    try:
        result = subprocess.run(
            ["searchsploit", "apache"],
            capture_output=True,
            text=True,
            timeout=15
        )
        
        if result.returncode == 0:
            print("✓ searchsploit executed successfully")
            lines = result.stdout.split('\n')[:10]
            print("\nOutput preview (first 10 lines):")
            for line in lines:
                print(line)
            return True
        else:
            print(f"✗ searchsploit failed with return code {result.returncode}")
            return False
    except Exception as e:
        print(f"✗ Error running searchsploit: {str(e)}")
        return False

def test_whatweb():
    """Test whatweb functionality"""
    print("\n" + "=" * 60)
    print("Testing whatweb")
    print("=" * 60)
    
    try:
        # Test against example.com (safe public site)
        result = subprocess.run(
            ["whatweb", "http://example.com"],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print("✓ whatweb executed successfully")
            print("\nOutput:")
            print(result.stdout[:500])
            return True
        else:
            print(f"✗ whatweb failed with return code {result.returncode}")
            return False
    except Exception as e:
        print(f"✗ Error running whatweb: {str(e)}")
        return False

def test_network_info():
    """Test network information gathering"""
    print("\n" + "=" * 60)
    print("Testing Network Information")
    print("=" * 60)
    
    try:
        result = subprocess.run(
            ["ip", "addr", "show"],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print("✓ Network interfaces:")
            lines = result.stdout.split('\n')[:15]
            for line in lines:
                print(line)
            return True
        else:
            print(f"✗ Failed to get network info")
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def test_python_environment():
    """Test Python and FastMCP availability"""
    print("\n" + "=" * 60)
    print("Testing Python Environment")
    print("=" * 60)
    
    try:
        # Check Python version
        result = subprocess.run(
            ["python3", "--version"],
            capture_output=True,
            text=True
        )
        print(f"Python version: {result.stdout.strip()}")
        
        # Try importing FastMCP
        import_test = subprocess.run(
            ["python3", "-c", "import mcp.server.fastmcp; print('FastMCP imported successfully')"],
            capture_output=True,
            text=True
        )
        
        if "successfully" in import_test.stdout:
            print("✓ FastMCP is available")
            return True
        else:
            print("✗ FastMCP import failed")
            print(import_test.stderr)
            return False
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("KALI MCP SERVER TEST SUITE")
    print("=" * 60)
    print()
    
    tests = [
        ("Tool Availability", test_tool_availability),
        ("Python Environment", test_python_environment),
        ("Network Information", test_network_info),
        ("nmap", test_nmap),
        ("searchsploit", test_searchsploit),
        ("whatweb", test_whatweb),
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"\n✗ Test '{test_name}' crashed: {str(e)}")
            results[test_name] = False
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, passed_test in results.items():
        status = "✓ PASS" if passed_test else "✗ FAIL"
        print(f"{status:10s} {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Kali MCP server is ready to use.")
        sys.exit(0)
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Check the output above.")
        sys.exit(1)

if __name__ == "__main__":
    main()