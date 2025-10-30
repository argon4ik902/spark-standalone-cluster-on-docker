#!/usr/bin/env python3
"""
Script to connect to the remote Jupyter server running in Docker.
This allows running notebooks using the Spark kernel in the cluster.
"""

import requests
import json
from pathlib import Path

# Remote Jupyter server URL
JUPYTER_URL = "http://localhost:8888"

def check_jupyter_server():
    """Check if Jupyter server is accessible"""
    try:
        response = requests.get(f"{JUPYTER_URL}/api", timeout=5)
        if response.status_code == 200:
            print("✅ Jupyter server is accessible")
            print(f"   Version: {response.json().get('version', 'unknown')}")
            return True
        else:
            print(f"❌ Jupyter server returned status: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot connect to Jupyter server: {e}")
        return False

def list_kernels():
    """List available kernels on the remote server"""
    try:
        response = requests.get(f"{JUPYTER_URL}/api/kernels", timeout=5)
        if response.status_code == 200:
            kernels = response.json()
            print(f"\n✅ Active kernels: {len(kernels)}")
            for kernel in kernels:
                print(f"   - {kernel['id']}: {kernel['name']} (execution_state: {kernel.get('execution_state', 'unknown')})")
            return kernels
        else:
            print(f"❌ Failed to list kernels: {response.status_code}")
            return []
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot list kernels: {e}")
        return []

def list_kernelspecs():
    """List available kernel specifications"""
    try:
        response = requests.get(f"{JUPYTER_URL}/api/kernelspecs", timeout=5)
        if response.status_code == 200:
            specs = response.json()
            print("\n✅ Available kernel specifications:")
            for name, spec in specs.get('kernelspecs', {}).items():
                lang = spec.get('spec', {}).get('language', 'unknown')
                display = spec.get('spec', {}).get('display_name', name)
                print(f"   - {name}: {display} ({lang})")
            return specs
        else:
            print(f"❌ Failed to list kernel specs: {response.status_code}")
            return {}
    except requests.exceptions.RequestException as e:
        print(f"❌ Cannot list kernel specs: {e}")
        return {}

def get_connection_info():
    """Display connection information for VS Code"""
    print("\n" + "="*60)
    print("📝 Connection Information for VS Code/IDE")
    print("="*60)
    print(f"\nJupyter Server URL: {JUPYTER_URL}")
    print("Token: (none - no authentication required)")
    print("\nTo connect from VS Code:")
    print("1. Open Command Palette (Ctrl+Shift+P)")
    print("2. Select: 'Jupyter: Specify Jupyter server for connections'")
    print("3. Choose: 'Existing'")
    print(f"4. Enter URL: {JUPYTER_URL}")
    print("\n" + "="*60)

if __name__ == "__main__":
    print("🔍 Checking Jupyter Server Connection")
    print("="*60)

    if check_jupyter_server():
        list_kernelspecs()
        list_kernels()
        get_connection_info()

        print("\n✅ Setup complete! You can now:")
        print("   1. Open test_spark_connection.ipynb in VS Code")
        print("   2. Select the remote Jupyter kernel")
        print("   3. Run cells to test Spark connection")
        print(f"\n🌐 Web interfaces:")
        print(f"   - JupyterLab: {JUPYTER_URL}")
        print(f"   - Spark Master: http://localhost:8080")
        print(f"   - Spark Driver UI: http://localhost:4040 (after running a job)")
    else:
        print("\n❌ Make sure the Docker cluster is running:")
        print("   cd build && sudo docker compose up -d")
