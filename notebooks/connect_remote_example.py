#!/usr/bin/env python3
"""
Example: Connecting to remote Jupyter kernel via HTTP API.
This demonstrates how to interact with the Spark cluster through Jupyter's REST API.

For interactive work, use VS Code with the Jupyter extension instead.
"""

import requests
import json
import time

JUPYTER_URL = "http://localhost:8888"

def start_kernel(kernel_name="python3"):
    """Start a new kernel on the remote server"""
    response = requests.post(f"{JUPYTER_URL}/api/kernels", json={"name": kernel_name})
    if response.status_code == 201:
        kernel = response.json()
        print(f"✅ Started kernel: {kernel['id']}")
        return kernel
    else:
        raise Exception(f"Failed to start kernel: {response.status_code}")

def execute_code(kernel_id, code):
    """Execute code in the kernel (simplified - for demo only)"""
    # Note: Real implementation would use WebSocket for execution
    # This is just a demonstration of the concept
    print(f"\n📝 Would execute code:")
    print(f"---\n{code}\n---")
    print(f"(Full execution requires WebSocket connection to /api/kernels/{kernel_id}/channels)")

def stop_kernel(kernel_id):
    """Stop a kernel"""
    response = requests.delete(f"{JUPYTER_URL}/api/kernels/{kernel_id}")
    if response.status_code == 204:
        print(f"✅ Stopped kernel: {kernel_id}")
    else:
        print(f"⚠️  Failed to stop kernel: {response.status_code}")

def main():
    print("🔗 Connecting to remote Jupyter server...")

    # Check server
    response = requests.get(f"{JUPYTER_URL}/api")
    print(f"✅ Server version: {response.json()['version']}")

    # List available kernels
    response = requests.get(f"{JUPYTER_URL}/api/kernelspecs")
    specs = response.json()
    print("\n📋 Available kernel types:")
    for name, spec in specs.get('kernelspecs', {}).items():
        display = spec.get('spec', {}).get('display_name', name)
        print(f"   - {name}: {display}")

    # Example Spark code that would run on the cluster
    spark_code = """
from pyspark.sql import SparkSession

spark = SparkSession.builder \\
    .appName("RemoteExample") \\
    .master("spark://spark-master:7077") \\
    .getOrCreate()

data = [("Alice", 25), ("Bob", 30)]
df = spark.createDataFrame(data, ["Name", "Age"])
df.show()

print(f"Spark version: {spark.version}")
"""

    print("\n💡 To execute Spark code on the cluster, use one of these methods:")
    print("\n1️⃣  **Recommended: Use VS Code with Jupyter extension**")
    print("   - Open notebooks/test_spark_connection.ipynb")
    print("   - Select remote kernel from http://localhost:8888")
    print("   - Run cells interactively")

    print("\n2️⃣  **Use JupyterLab web interface**")
    print(f"   - Open {JUPYTER_URL} in browser")
    print("   - Create new notebook with Python 3 kernel")
    print("   - Kernel runs inside Docker with access to Spark cluster")

    print("\n3️⃣  **Use Jupyter REST API + WebSockets (advanced)**")
    print("   - Start kernel via POST /api/kernels")
    print("   - Connect to WebSocket /api/kernels/{id}/channels")
    print("   - Send execute_request messages")

    print("\n" + "="*60)
    print("Example code to run on cluster:")
    print("="*60)
    print(spark_code)

if __name__ == "__main__":
    main()
