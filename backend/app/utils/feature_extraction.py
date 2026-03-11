# Feature extraction utility for network logs
import numpy as np
from typing import List, Dict, Tuple
import socket

class FeatureExtractor:
    """Extract features from network logs for ML models"""
    
    # Common ports for different services
    WELL_KNOWN_PORTS = {
        20: 'FTP-DATA', 21: 'FTP', 22: 'SSH', 23: 'TELNET',
        25: 'SMTP', 53: 'DNS', 80: 'HTTP', 110: 'POP3',
        143: 'IMAP', 443: 'HTTPS', 445: 'SMB', 993: 'IMAPS',
        995: 'POP3S', 3306: 'MYSQL', 3389: 'RDP', 5432: 'POSTGRESQL',
        5900: 'VNC', 8080: 'HTTP-ALT', 8443: 'HTTPS-ALT', 27017: 'MONGODB'
    }
    
    # Protocol encoding
    PROTOCOL_MAP = {
        'TCP': 0,
        'UDP': 1,
        'ICMP': 2,
        'OTHER': 3
    }
    
    @staticmethod
    def extract_features(log_data: Dict) -> np.ndarray:
        """
        Extract numerical features from network log
        Returns: numpy array of features
        """
        features = []
        
        # 1. Port features
        dest_port = log_data.get('destination_port', 0)
        features.append(dest_port)
        features.append(1 if dest_port in FeatureExtractor.WELL_KNOWN_PORTS else 0)
        
        # 2. Protocol feature
        protocol = log_data.get('protocol', 'OTHER').upper()
        protocol_encoded = FeatureExtractor.PROTOCOL_MAP.get(protocol, 3)
        features.append(protocol_encoded)
        
        # 3. Packet and traffic features
        packet_size = log_data.get('packet_size', 0)
        bytes_forward = log_data.get('bytes_forward', 0)
        bytes_backward = log_data.get('bytes_backward', 0)
        total_bytes = bytes_forward + bytes_backward
        
        features.append(packet_size)
        features.append(bytes_forward)
        features.append(bytes_backward)
        features.append(total_bytes)
        features.append(bytes_forward / (total_bytes + 1))  # avoid division by zero
        features.append(bytes_backward / (total_bytes + 1))
        
        # 4. Connection duration
        connection_duration = log_data.get('connection_duration', 0)
        features.append(connection_duration)
        
        # 5. Login attempts and authentication features
        login_attempts = log_data.get('login_attempts', 0)
        features.append(login_attempts)
        features.append(1 if login_attempts > 3 else 0)  # suspicious login threshold
        
        # 6. Traffic rate features
        if connection_duration > 0:
            bytes_per_second = total_bytes / connection_duration
            packets_per_second = (packet_size / connection_duration) if packet_size > 0 else 0
        else:
            bytes_per_second = 0
            packets_per_second = 0
        
        features.append(bytes_per_second)
        features.append(packets_per_second)
        
        # 7. IP address features (numeric representation)
        source_ip = log_data.get('source_ip', '0.0.0.0')
        dest_ip = log_data.get('destination_ip', '0.0.0.0')
        
        source_ip_numeric = FeatureExtractor.ip_to_numeric(source_ip)
        dest_ip_numeric = FeatureExtractor.ip_to_numeric(dest_ip)
        
        features.append(source_ip_numeric)
        features.append(dest_ip_numeric)
        
        # 8. Suspicious patterns
        features.append(1 if FeatureExtractor.is_private_ip(source_ip) else 0)
        features.append(1 if FeatureExtractor.is_private_ip(dest_ip) else 0)
        
        return np.array(features, dtype=np.float32)
    
    @staticmethod
    def extract_features_batch(logs_data: List[Dict]) -> np.ndarray:
        """Extract features from multiple logs"""
        features_list = []
        for log in logs_data:
            features = FeatureExtractor.extract_features(log)
            features_list.append(features)
        return np.array(features_list, dtype=np.float32)
    
    @staticmethod
    def ip_to_numeric(ip_address: str) -> float:
        """Convert IP address to numeric value"""
        try:
            parts = ip_address.split('.')
            numeric_ip = 0
            for part in parts:
                numeric_ip = (numeric_ip << 8) + int(part)
            return float(numeric_ip)
        except:
            return 0.0
    
    @staticmethod
    def is_private_ip(ip_address: str) -> bool:
        """Check if IP is private (RFC 1918)"""
        try:
            parts = ip_address.split('.')
            first_octet = int(parts[0])
            second_octet = int(parts[1])
            
            # 10.0.0.0 - 10.255.255.255
            if first_octet == 10:
                return True
            
            # 172.16.0.0 - 172.31.255.255
            if first_octet == 172 and 16 <= second_octet <= 31:
                return True
            
            # 192.168.0.0 - 192.168.255.255
            if first_octet == 192 and second_octet == 168:
                return True
            
            return False
        except:
            return False
    
    @staticmethod
    def get_feature_names() -> List[str]:
        """Get names of all features"""
        return [
            'destination_port',
            'is_well_known_port',
            'protocol',
            'packet_size',
            'bytes_forward',
            'bytes_backward',
            'total_bytes',
            'forward_ratio',
            'backward_ratio',
            'connection_duration',
            'login_attempts',
            'suspicious_login',
            'bytes_per_second',
            'packets_per_second',
            'source_ip_numeric',
            'dest_ip_numeric',
            'is_source_private',
            'is_dest_private'
        ]
