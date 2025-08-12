#!/usr/bin/env python3
"""
PortSniffer - Port Scanner Script
Tests port connectivity for a given IP address and port range.
Uses socket.connect_ex() for efficient port testing.
"""

import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse
from datetime import datetime

def test_port(ip, port, timeout=1):
    """
    Test if a specific port is open on the given IP address.
    
    Args:
        ip (str): Target IP address
        port (int): Port number to test
        timeout (int): Connection timeout in seconds
    
    Returns:
        tuple: (port, is_open, service_name) where is_open is boolean
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        
        # Use connect_ex() which returns 0 on success, error code on failure
        result = sock.connect_ex((ip, port))
        sock.close()
        
        if result == 0:
            # Try to get service name
            try:
                service_name = socket.getservbyport(port)
            except OSError:
                service_name = "unknown"
            return (port, True, service_name)
        else:
            return (port, False, None)
            
    except socket.error:
        return (port, False, None)
    except Exception as e:
        print(f"Error testing port {port}: {e}")
        return (port, False, None)

def get_common_ports():
    """Return a list of common ports to scan."""
    return [
        21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 443, 993, 995,
        1723, 3306, 3389, 5900, 8080, 8443
    ]

def scan_ports(ip, start_port, end_port, timeout=1, max_workers=100):
    """
    Scan a range of ports on the given IP address.
    
    Args:
        ip (str): Target IP address
        start_port (int): Starting port number
        end_port (int): Ending port number
        timeout (int): Connection timeout in seconds
        max_workers (int): Maximum number of concurrent threads
    
    Returns:
        list: List of open ports with their service names
    """
    open_ports = []
    total_ports = end_port - start_port + 1
    
    print(f"\n🔍 Scanning {ip} from port {start_port} to {end_port} ({total_ports} ports)")
    print(f"⏱️  Timeout: {timeout}s | 🧵 Max threads: {max_workers}")
    print("=" * 60)
    
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all port tests
        future_to_port = {
            executor.submit(test_port, ip, port, timeout): port 
            for port in range(start_port, end_port + 1)
        }
        
        completed = 0
        for future in as_completed(future_to_port):
            port, is_open, service_name = future.result()
            completed += 1
            
            # Progress indicator
            if completed % 100 == 0 or completed == total_ports:
                progress = (completed / total_ports) * 100
                print(f"\r📊 Progress: {completed}/{total_ports} ({progress:.1f}%)", end="", flush=True)
            
            if is_open:
                open_ports.append((port, service_name))
                print(f"\n✅ OPEN: Port {port:5d} - {service_name}")
    
    end_time = time.time()
    scan_duration = end_time - start_time
    
    print(f"\n" + "=" * 60)
    print(f"⏱️  Scan completed in {scan_duration:.2f} seconds")
    print(f"📈 Scanned {total_ports} ports at {total_ports/scan_duration:.1f} ports/second")
    
    return open_ports

def validate_ip(ip):
    """Validate IP address format."""
    try:
        socket.inet_aton(ip)
        return True
    except socket.error:
        return False

def validate_port_range(start_port, end_port):
    """Validate port range."""
    if not (1 <= start_port <= 65535 and 1 <= end_port <= 65535):
        return False
    if start_port > end_port:
        return False
    return True

def main():
    parser = argparse.ArgumentParser(
        description="Port Scanner - Test port connectivity using socket connections",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python port_scanner.py 192.168.1.1 80 100
  python port_scanner.py 127.0.0.1 1 1024
  python port_scanner.py localhost --common-ports
        """
    )
    
    parser.add_argument("ip", help="Target IP address or hostname")
    parser.add_argument("start_port", nargs="?", type=int, help="Starting port number (1-65535)")
    parser.add_argument("end_port", nargs="?", type=int, help="Ending port number (1-65535)")
    parser.add_argument("--common-ports", action="store_true", 
                       help="Scan common ports instead of specifying range")
    parser.add_argument("--timeout", type=float, default=1.0,
                       help="Connection timeout in seconds (default: 1.0)")
    parser.add_argument("--threads", type=int, default=100,
                       help="Maximum number of concurrent threads (default: 100)")
    
    args = parser.parse_args()
    
    # Banner
    print("🚀 PortSniffer v1.0")
    print("=" * 60)
    print(f"📅 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Validate IP address
    if not validate_ip(args.ip):
        # Try to resolve hostname
        try:
            resolved_ip = socket.gethostbyname(args.ip)
            print(f"🌐 Resolved {args.ip} to {resolved_ip}")
            target_ip = resolved_ip
        except socket.gaierror:
            print(f"❌ Error: Invalid IP address or unresolvable hostname: {args.ip}")
            sys.exit(1)
    else:
        target_ip = args.ip
    
    # Determine port range
    if args.common_ports:
        start_port, end_port = 1, 1024
        print(f"🎯 Using common ports range: {start_port}-{end_port}")
    elif args.start_port is None or args.end_port is None:
        print("❌ Error: Please specify both start_port and end_port, or use --common-ports")
        sys.exit(1)
    else:
        start_port, end_port = args.start_port, args.end_port
        if not validate_port_range(start_port, end_port):
            print("❌ Error: Invalid port range. Ports must be 1-65535 and start_port <= end_port")
            sys.exit(1)
    
    # Validate timeout and threads
    if args.timeout <= 0:
        print("❌ Error: Timeout must be positive")
        sys.exit(1)
    
    if args.threads <= 0:
        print("❌ Error: Thread count must be positive")
        sys.exit(1)
    
    try:
        # Perform the scan
        open_ports = scan_ports(target_ip, start_port, end_port, args.timeout, args.threads)
        
        # Display results
        if open_ports:
            print(f"\n🎉 Found {len(open_ports)} open port(s):")
            print("-" * 40)
            for port, service in open_ports:
                print(f"🔓 Port {port:5d} - {service}")
        else:
            print(f"\n😔 No open ports found in range {start_port}-{end_port}")
        
        print(f"\n✅ Scan completed successfully!")
        
    except KeyboardInterrupt:
        print(f"\n\n⏹️  Scan interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error during scan: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
