#!/usr/bin/env python3
"""
SentinelAI - Upload Live Network Data
This script demonstrates how to upload network logs to SentinelAI for real-time threat detection
"""

import requests
import json
import sys
import time
from datetime import datetime

API_URL = "http://localhost:8000/api"

def upload_single_log(log_data):
    """Upload a single network log"""
    try:
        response = requests.post(
            f"{API_URL}/upload-log",
            json=log_data,
            timeout=5
        )
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Log uploaded successfully!")
            print(f"   Log ID: {result.get('id')}")
            print(f"   Threat Detected: {result.get('threat_detected')}")
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"   {response.text}")
            return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

def upload_batch_logs(logs_batch):
    """Upload multiple network logs at once"""
    try:
        payload = {"logs": logs_batch}
        response = requests.post(
            f"{API_URL}/upload-logs",
            json=payload,
            timeout=10
        )
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Batch uploaded successfully!")
            print(f"   Processed: {result.get('processed')}")
            print(f"   Threats Detected: {result.get('threats_detected')}")
            print(f"   Alerts Generated: {result.get('alerts_generated')}")
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"   {response.text}")
            return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

def get_dashboard():
    """Get dashboard statistics"""
    try:
        response = requests.get(f"{API_URL}/dashboard")
        if response.status_code == 200:
            result = response.json()
            print(f"\n📊 Dashboard Statistics:")
            print(f"   Total Threats: {result.get('total_threats_detected')}")
            print(f"   Critical Threats: {result.get('critical_threats_count')}")
            print(f"   Top Attack Type: {result.get('top_attack_type')}")
            return True
        else:
            print(f"❌ Could not fetch dashboard: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

def example_brute_force():
    """Example: Brute Force Attack"""
    return {
        "source_ip": "10.20.0.50",
        "destination_ip": "192.168.1.1",
        "source_port": 12345,
        "destination_port": 22,
        "protocol": "TCP",
        "packet_size": 256,
        "connection_duration": 100.2,
        "login_attempts": 150,  # High login attempts = brute force
        "bytes_forward": 2000,
        "bytes_backward": 1000
    }

def example_data_exfiltration():
    """Example: Data Exfiltration"""
    return {
        "source_ip": "203.0.113.45",
        "destination_ip": "192.168.1.10",
        "source_port": 45000,
        "destination_port": 3306,
        "protocol": "TCP",
        "packet_size": 2048,
        "connection_duration": 500.0,
        "login_attempts": 75,
        "bytes_forward": 500000,  # Large data transfer
        "bytes_backward": 400000
    }

def example_ddos():
    """Example: DDoS Attack"""
    return {
        "source_ip": "192.168.1.102",
        "destination_ip": "8.8.8.8",
        "source_port": 52000,
        "destination_port": 53,
        "protocol": "UDP",
        "packet_size": 32,  # Very small packets
        "connection_duration": 0.5,  # Very short
        "login_attempts": 0,
        "bytes_forward": 50,
        "bytes_backward": 25
    }

def example_normal():
    """Example: Normal Traffic"""
    return {
        "source_ip": "192.168.1.100",
        "destination_ip": "10.0.0.1",
        "source_port": 54321,
        "destination_port": 80,
        "protocol": "TCP",
        "packet_size": 512,
        "connection_duration": 10.5,
        "login_attempts": 0,
        "bytes_forward": 5000,
        "bytes_backward": 3000
    }

def main():
    """Main function"""
    print("=" * 60)
    print("SentinelAI - Live Data Upload Demo")
    print("=" * 60)
    
    # Check if API is reachable
    print("\n🔍 Checking API connectivity...")
    try:
        response = requests.get(f"{API_URL}", timeout=2)
        if response.status_code == 404:  # Expected for root endpoint
            print("✅ API is reachable!")
    except:
        print("❌ Cannot reach API at localhost:8000")
        print("   Make sure Docker containers are running:")
        print("   > docker-compose up")
        sys.exit(1)
    
    # Demo options
    print("\n📋 Demo Options:")
    print("1. Upload Normal Traffic (single log)")
    print("2. Upload Brute Force Attack (single log)")
    print("3. Upload Data Exfiltration (single log)")
    print("4. Upload DDoS Attack (single log)")
    print("5. Upload Mixed Batch (5 logs)")
    print("6. View Dashboard Statistics")
    print("7. Load Sample Data")
    print("0. Exit")
    
    while True:
        choice = input("\nSelect option (0-7): ").strip()
        
        if choice == "1":
            print("\n📤 Uploading normal traffic...")
            upload_single_log(example_normal())
            get_dashboard()
            
        elif choice == "2":
            print("\n📤 Uploading brute force attack...")
            upload_single_log(example_brute_force())
            get_dashboard()
            
        elif choice == "3":
            print("\n📤 Uploading data exfiltration...")
            upload_single_log(example_data_exfiltration())
            get_dashboard()
            
        elif choice == "4":
            print("\n📤 Uploading DDoS attack...")
            upload_single_log(example_ddos())
            get_dashboard()
            
        elif choice == "5":
            print("\n📤 Uploading mixed batch...")
            batch = [
                example_normal(),
                example_normal(),
                example_brute_force(),
                example_ddos(),
                example_data_exfiltration()
            ]
            upload_batch_logs(batch)
            get_dashboard()
            
        elif choice == "6":
            print("\n📊 Fetching dashboard...")
            get_dashboard()
            
        elif choice == "7":
            print("\n📤 Loading sample data...")
            try:
                response = requests.post(
                    f"{API_URL}/load-sample-data",
                    timeout=10
                )
                if response.status_code == 200:
                    result = response.json()
                    print(f"✅ Sample data loaded!")
                    print(f"   Logs Loaded: {result.get('logs_loaded')}")
                    print(f"   Threats Detected: {result.get('threats_detected')}")
                    get_dashboard()
                else:
                    print(f"❌ Error: {response.status_code}")
            except Exception as e:
                print(f"❌ Error: {e}")
                
        elif choice == "0":
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid option. Try again.")

if __name__ == "__main__":
    main()
