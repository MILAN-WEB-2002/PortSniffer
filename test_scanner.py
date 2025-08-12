#!/usr/bin/env python3
"""
Test script to demonstrate the port scanner functionality.
Starts a test server and then scans for it.
"""

import socket
import threading
import time
import subprocess
import sys
import os


def start_test_server(port=8080):
    """Start a simple test server on the specified port."""
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind(('localhost', port))
        server_socket.listen(1)
        print(f"✅ Test server started on port {port}")

        # Keep server running for a few seconds
        time.sleep(5)
        server_socket.close()
        print(f"✅ Test server on port {port} closed")

    except Exception as e:
        print(f"❌ Failed to start test server: {e}")


def test_port_scanner():
    """Test the port scanner functionality."""
    print("🧪 Testing Port Scanner")
    print("=" * 50)

    # Start test server in background
    server_thread = threading.Thread(target=start_test_server, args=(8080,))
    server_thread.daemon = True
    server_thread.start()

    # Wait a moment for server to start
    time.sleep(1)

    # Test the port scanner
    try:
        print("\n🔍 Running port scanner test...")
        result = subprocess.run([
            sys.executable, 'port_scanner.py', '127.0.0.1', '8080', '8080'
        ], capture_output=True, text=True, timeout=10)

        print("📋 Scanner Output:")
        print(result.stdout)

        if result.stderr:
            print("⚠️  Errors:")
            print(result.stderr)

        if "OPEN" in result.stdout:
            print("✅ SUCCESS: Port scanner found the open port!")
        else:
            print("❌ FAILED: Port scanner did not find the open port")

    except subprocess.TimeoutExpired:
        print("❌ Test timed out")
    except Exception as e:
        print(f"❌ Test failed: {e}")


if __name__ == "__main__":
    test_port_scanner()
