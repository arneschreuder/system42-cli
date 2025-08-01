#!/usr/bin/env python3
"""
Test script for System42 CLI Tool

This script tests all the functionality of the CLI tool without requiring
actual API credentials.
"""

import subprocess
import sys
import os

def run_command(cmd):
    """Run a command and return the result"""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return -1, "", str(e)

def test_help_commands():
    """Test all help commands"""
    print("🧪 Testing help commands...")

    tests = [
        "python system42_cli.py --help",
        "python system42_cli.py chat --help", 
        "python system42_cli.py models --help",
        "python system42_cli.py config --help"
    ]

    for test in tests:
        print(f"  Running: {test}")
        returncode, stdout, stderr = run_command(test)
        if returncode == 0:
            print("    ✅ PASS")
        else:
            print(f"    ❌ FAIL: {stderr}")
            return False

    return True

def test_config_command():
    """Test config command without credentials"""
    print("🧪 Testing config command...")

    returncode, stdout, stderr = run_command("python system42_cli.py config")

    if returncode == 0 and "Not set" in stdout:
        print("    ✅ PASS - Config shows missing credentials correctly")
        return True
    else:
        print(f"    ❌ FAIL: {stderr}")
        return False

def test_error_handling():
    """Test error handling for missing credentials"""
    print("🧪 Testing error handling...")

    # Test chat without credentials
    returncode, stdout, stderr = run_command("python system42_cli.py chat 'test message'")

    if returncode != 0 and "OPENWEBUI_API_KEY" in stderr:
        print("    ✅ PASS - Properly handles missing API key")
        return True
    else:
        print(f"    ❌ FAIL: Expected error for missing API key")
        return False

def test_file_structure():
    """Test that all required files exist"""
    print("🧪 Testing file structure...")

    required_files = [
        'system42_cli.py',
        'requirements.txt',
        'README.md',
        'USAGE.md',
        '.env.example',
        '.gitignore'
    ]

    for file in required_files:
        if os.path.exists(file):
            print(f"    ✅ {file} exists")
        else:
            print(f"    ❌ {file} missing")
            return False

    return True

def test_git_repository():
    """Test git repository status"""
    print("🧪 Testing git repository...")

    # Check if git repo exists
    if not os.path.exists('.git'):
        print("    ❌ FAIL: No git repository found")
        return False

    # Check git status
    returncode, stdout, stderr = run_command("git status")
    if returncode == 0:
        print("    ✅ PASS - Git repository is properly initialized")

        # Check if we're on master branch
        returncode, stdout, stderr = run_command("git branch --show-current")
        if "master" in stdout:
            print("    ✅ PASS - On master branch")
        else:
            print(f"    ⚠️  WARNING: Not on master branch, current: {stdout.strip()}")

        return True
    else:
        print(f"    ❌ FAIL: Git status error: {stderr}")
        return False

def test_python_syntax():
    """Test Python syntax by importing the module"""
    print("🧪 Testing Python syntax...")

    try:
        # Test if the file can be imported (syntax check)
        returncode, stdout, stderr = run_command("python -m py_compile system42_cli.py")
        if returncode == 0:
            print("    ✅ PASS - Python syntax is valid")
            return True
        else:
            print(f"    ❌ FAIL: Syntax error: {stderr}")
            return False
    except Exception as e:
        print(f"    ❌ FAIL: Exception: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting System42 CLI Tool Tests\n")

    tests = [
        test_file_structure,
        test_python_syntax,
        test_help_commands,
        test_config_command,
        test_error_handling,
        test_git_repository
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1
        print()  # Add spacing between tests

    print(f"📊 Test Results: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 All tests passed! The System42 CLI tool is ready for use.")
        return True
    else:
        print("❌ Some tests failed. Please review the issues above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
