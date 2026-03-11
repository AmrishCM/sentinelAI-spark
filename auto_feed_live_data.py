#!/usr/bin/env python3
"""
🤖 SentinelAI - Automatic Live Data Feeder
Continuously generates and uploads realistic network logs for threat detection
"""

import requests
import random
import time
import json
from datetime import datetime
from typing import Dict, List
import sys
import os

# Use 'backend' for Docker, 'localhost' for local development
API_URL = os.getenv("API_URL", "http://backend:8000")

class LiveDataFeeder:
    def __init__(self, interval: int = 10, attack_ratio: float = 0.3):
        """
        Initialize the live data feeder
        
        Args:
            interval: Seconds between uploads (default: 10)
            attack_ratio: Ratio of attacks to normal traffic (0-1, default: 0.3 = 30% attacks)
        """
        self.interval = interval
        self.attack_ratio = attack_ratio
        self.normal_ips = [
            "192.168.1.100", "192.168.1.101", "192.168.1.102",
            "10.0.0.50", "10.0.0.51", "172.16.0.25"
        ]
        self.attack_ips = [
            "203.45.67.89", "198.51.100.30", "10.20.0.50",
            "91.243.55.80", "45.33.32.156", "185.220.101.0"
        ]
        self.target_ips = [
            "192.168.1.1", "192.168.1.50", "10.0.0.1",
            "10.0.0.4", "172.16.0.1", "8.8.8.8"
        ]
        self.log_count = 0
        self.threat_count = 0
        self.start_time = datetime.now()

    def generate_normal_log(self) -> Dict:
        """Generate a normal network traffic log"""
        return {
            "source_ip": random.choice(self.normal_ips),
            "destination_ip": random.choice(self.target_ips),
            "source_port": random.randint(49152, 65535),
            "destination_port": random.choice([80, 443, 8080, 3306]),
            "protocol": random.choice(["TCP", "UDP"]),
            "packet_size": random.randint(500, 1500),
            "connection_duration": random.uniform(1, 30),
            "login_attempts": 0,
            "bytes_forward": random.randint(1000, 50000),
            "bytes_backward": random.randint(500, 30000),
        }

    def generate_brute_force_log(self) -> Dict:
        """Generate a brute force attack log"""
        return {
            "source_ip": random.choice(self.attack_ips),
            "destination_ip": random.choice(self.target_ips),
            "source_port": random.randint(49152, 65535),
            "destination_port": 22,  # SSH
            "protocol": "TCP",
            "packet_size": random.randint(100, 256),
            "connection_duration": random.uniform(50, 200),
            "login_attempts": random.randint(60, 200),  # High login attempts
            "bytes_forward": random.randint(500, 5000),
            "bytes_backward": random.randint(100, 2000),
        }

    def generate_ddos_log(self) -> Dict:
        """Generate a DDoS attack log"""
        return {
            "source_ip": random.choice(self.attack_ips),
            "destination_ip": random.choice(self.target_ips),
            "source_port": random.randint(49152, 65535),
            "destination_port": random.choice([80, 443, 8080]),
            "protocol": random.choice(["TCP", "UDP"]),
            "packet_size": random.randint(32, 64),  # Small packets
            "connection_duration": random.uniform(0.1, 2),  # Short duration
            "login_attempts": 0,
            "bytes_forward": random.randint(100, 1000),
            "bytes_backward": 0,
        }

    def generate_data_exfiltration_log(self) -> Dict:
        """Generate a data exfiltration attack log"""
        return {
            "source_ip": random.choice(self.normal_ips),
            "destination_ip": random.choice(self.attack_ips),
            "source_port": random.randint(49152, 65535),
            "destination_port": random.choice([443, 8080, 9090]),
            "protocol": "TCP",
            "packet_size": random.randint(1000, 1500),
            "connection_duration": random.uniform(150, 500),  # Long duration
            "login_attempts": 0,
            "bytes_forward": random.randint(150000, 500000),  # Large data transfer
            "bytes_backward": random.randint(50000, 200000),
        }

    def generate_log(self) -> Dict:
        """Generate a random log (normal or attack based on ratio)"""
        if random.random() < self.attack_ratio:
            attack_type = random.choice([
                "brute_force",
                "ddos",
                "data_exfiltration"
            ])
            if attack_type == "brute_force":
                return self.generate_brute_force_log()
            elif attack_type == "ddos":
                return self.generate_ddos_log()
            else:  # data_exfiltration
                return self.generate_data_exfiltration_log()
        else:
            return self.generate_normal_log()

    def upload_log(self, log: Dict) -> bool:
        """Upload a single log to the API"""
        try:
            response = requests.post(
                f"{API_URL}/api/upload-log",
                json=log,
                timeout=5
            )
            if response.status_code == 200:
                result = response.json()
                self.log_count += 1
                return True
            else:
                print(f"[ERROR] Upload failed: Status {response.status_code} - {response.text}")
                return False
        except Exception as e:
            print(f"[EXCEPTION] Upload failed: {e}")
            return False

    def get_dashboard_stats(self) -> Dict:
        """Get current dashboard statistics"""
        try:
            response = requests.get(
                f"{API_URL}/api/dashboard",
                timeout=5
            )
            if response.status_code == 200:
                return response.json()
        except Exception:
            pass
        return None

    def print_status(self):
        """Print current status"""
        uptime = datetime.now() - self.start_time
        uptime_str = f"{int(uptime.total_seconds())}s"
        
        stats = self.get_dashboard_stats()
        if stats:
            threats = stats.get('total_threats_detected', 0)
            critical = stats.get('critical_threats_count', 0)
            top_attack = stats.get('top_attack_type', 'N/A')
            print(f"[{datetime.now().strftime('%H:%M:%S')}] 📊 Logs: {self.log_count} | "
                  f"Threats: {threats} | Critical: {critical} | Top: {top_attack} | "
                  f"Uptime: {uptime_str}")
        else:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] 📊 Logs: {self.log_count} | "
                  f"Waiting for API... | Uptime: {uptime_str}")

    def run(self, batch_size: int = 3):
        """
        Continuously upload logs
        
        Args:
            batch_size: Number of logs to upload per batch (default: 3)
        """
        print("🤖 SentinelAI - Live Data Feeder Started")
        print(f"📡 Uploading to: {API_URL}")
        print(f"⏱️  Interval: {self.interval} seconds")
        print(f"🎲 Attack ratio: {self.attack_ratio * 100}%")
        print(f"📦 Batch size: {batch_size} logs per upload")
        print("-" * 80)
        print("Press Ctrl+C to stop")
        print("-" * 80)
        
        try:
            iteration = 0
            while True:
                iteration += 1
                
                # Generate batch of logs
                logs = [self.generate_log() for _ in range(batch_size)]
                
                # Upload batch
                batch_successful = 0
                for log in logs:
                    if self.upload_log(log):
                        batch_successful += 1
                
                # Print status every 5 iterations
                if iteration % 5 == 0:
                    self.print_status()
                
                # Wait before next batch
                time.sleep(self.interval)
                
        except KeyboardInterrupt:
            print("\n" + "-" * 80)
            print("🛑 Feeder stopped by user")
            self.print_final_stats()

    def print_final_stats(self):
        """Print final statistics"""
        uptime = datetime.now() - self.start_time
        uptime_str = f"{int(uptime.total_seconds())} seconds"
        
        stats = self.get_dashboard_stats()
        print("\n📈 Final Statistics:")
        print(f"  Total Logs Uploaded: {self.log_count}")
        print(f"  Total Runtime: {uptime_str}")
        print(f"  Upload Rate: {self.log_count / uptime.total_seconds():.2f} logs/second")
        
        if stats:
            print(f"  Total Threats Detected: {stats.get('total_threats_detected', 0)}")
            print(f"  Critical Threats: {stats.get('critical_threats_count', 0)}")
            print(f"  Top Attack Type: {stats.get('top_attack_type', 'N/A')}")
            attack_dist = stats.get('attack_distribution', [])
            if attack_dist:
                print("  Attack Distribution:")
                for attack in attack_dist:
                    print(f"    - {attack['attack_type']}: {attack['count']} ({attack['percentage']:.1f}%)")


def main():
    """Main entry point"""
    # Check if running with command line arguments
    if len(sys.argv) > 1:
        # Parse command line arguments
        try:
            if sys.argv[1] in ["-h", "--help"]:
                print("""
Usage: python auto_feed_live_data.py [option]

Options:
    1         Default settings (10s interval, 30% attacks, 3 logs/batch)
    2         Custom configuration
    3         High volume testing (1s interval, 50% attacks, 10 logs/batch)
    4         Continuous attacks (2s interval, 80% attacks, 5 logs/batch)
    --help    Show this help message

Examples:
    python auto_feed_live_data.py 1
    python auto_feed_live_data.py 3
""")
                sys.exit(0)
            choice = sys.argv[1]
        except:
            choice = "1"
    else:
        print("\n🚀 SentinelAI Live Data Feeder Configuration\n")
        
        # Get user input or use defaults
        print("Configuration options:")
        print("1. Start with default settings (10s interval, 30% attacks, 3 logs/batch)")
        print("2. Custom configuration")
        print("3. High volume testing (1s interval, 50% attacks, 10 logs/batch)")
        print("4. Continuous attacks (2s interval, 80% attacks, 5 logs/batch)")
        
        try:
            choice = input("\nSelect option (1-4) [default: 1]: ").strip() or "1"
        except EOFError:
            # Handle when script is run with piped input
            choice = "1"
    
    # Parse choice and set configuration
    if choice == "2":
        try:
            interval = int(input("Upload interval in seconds (default: 10): ") or "10")
            attack_pct = float(input("Attack percentage 0-100 (default: 30): ") or "30") / 100
            batch_size = int(input("Logs per batch (default: 3): ") or "3")
        except (ValueError, EOFError):
            print("❌ Invalid input, using defaults")
            interval, attack_pct, batch_size = 10, 0.3, 3
    elif choice == "3":
        interval, attack_pct, batch_size = 1, 0.5, 10
    elif choice == "4":
        interval, attack_pct, batch_size = 2, 0.8, 5
    else:
        interval, attack_pct, batch_size = 10, 0.3, 3
    
    # Verify API is accessible
    print("\n🔍 Checking API connectivity...")
    try:
        response = requests.get(f"{API_URL}/docs", timeout=5)
        print("✅ API is reachable at " + API_URL)
    except Exception as e:
        print(f"❌ Cannot reach API at {API_URL}")
        print("Make sure Docker containers are running: docker-compose up")
        sys.exit(1)
    
    # Start feeder
    feeder = LiveDataFeeder(interval=interval, attack_ratio=attack_pct)
    feeder.run(batch_size=batch_size)


if __name__ == "__main__":
    main()
