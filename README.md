# PortSniffer

A Python-based port scanner that tests port connectivity for a given IP address and port range using `socket.connect_ex()` for efficient port testing.

## Features

- 🔍 **Fast scanning** using `socket.connect_ex()` method
- 🧵 **Multi-threaded** for improved performance
- 📊 **Real-time progress** indicator
- 🎯 **Service detection** - identifies common services on open ports
- 🌐 **Hostname resolution** - supports both IP addresses and hostnames
- ⏱️ **Configurable timeout** and thread count
- 📝 **User-friendly output** with emojis and clear formatting
- 🛡️ **Error handling** with graceful error recovery

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Usage

### Basic Usage

```bash
# Scan a specific port range
python port_scanner.py 192.168.1.1 80 100

# Scan localhost
python port_scanner.py 127.0.0.1 1 1024

# Scan using hostname
python port_scanner.py localhost 22 80
```

### Advanced Usage

```bash
# Scan common ports (1-1024)
python port_scanner.py 192.168.1.1 --common-ports

# Custom timeout (0.5 seconds)
python port_scanner.py 127.0.0.1 1 1000 --timeout 0.5

# Custom thread count (50 threads)
python port_scanner.py 192.168.1.1 1 65535 --threads 50

# Combine options
python port_scanner.py localhost --common-ports --timeout 2.0 --threads 200
```

### Command Line Arguments

- `ip`: Target IP address or hostname (required)
- `start_port`: Starting port number (1-65535, optional if using --common-ports)
- `end_port`: Ending port number (1-65535, optional if using --common-ports)
- `--common-ports`: Scan common ports (1-1024) instead of specifying range
- `--timeout`: Connection timeout in seconds (default: 1.0)
- `--threads`: Maximum number of concurrent threads (default: 100)

## Examples

### Example 1: Scan Local Network

```bash
python port_scanner.py 192.168.1.1 80 443
```

**Output:**

```
🚀 Port Scanner v1.0
============================================================
📅 Started at: 2024-01-15 14:30:25

🔍 Scanning 192.168.1.1 from port 80 to 443 (364 ports)
⏱️  Timeout: 1.0s | 🧵 Max threads: 100
============================================================
✅ OPEN: Port    80 - http
✅ OPEN: Port   443 - https

============================================================
⏱️  Scan completed in 2.34 seconds
📈 Scanned 364 ports at 155.6 ports/second

🎉 Found 2 open port(s):
----------------------------------------
🔓 Port    80 - http
🔓 Port   443 - https

✅ Scan completed successfully!
```

### Example 2: Scan Localhost Common Ports

```bash
python port_scanner.py localhost --common-ports
```

### Example 3: Fast Scan with Custom Settings

```bash
python port_scanner.py 127.0.0.1 1 1000 --timeout 0.5 --threads 200
```

## Safety and Legal Considerations

⚠️ **Important**: This tool is for educational and authorized testing purposes only.

- Only scan systems you own or have explicit permission to test
- Be aware of your local laws regarding network scanning
- Some networks may flag port scanning as suspicious activity
- Use responsibly and ethically

## How It Works

1. **Socket Connection**: Uses `socket.connect_ex()` which is more efficient than `connect()` for port scanning
2. **Multi-threading**: Utilizes `ThreadPoolExecutor` for concurrent port testing
3. **Service Detection**: Attempts to identify services running on open ports
4. **Progress Tracking**: Shows real-time progress and statistics
5. **Error Handling**: Gracefully handles connection errors and timeouts

## Performance Tips

- **Timeout**: Lower timeout values (0.5-1.0s) for faster scans
- **Threads**: Increase thread count for faster scanning (100-500 threads)
- **Range**: Focus on specific port ranges rather than full 1-65535 scans
- **Network**: Local network scans are typically faster than internet scans

## Troubleshooting

### Common Issues

1. **Permission Denied**: Some ports may require elevated privileges
2. **Slow Scanning**: Try reducing timeout or increasing thread count
3. **No Results**: Target may be blocking connections or firewall may be active
4. **Hostname Resolution**: Ensure hostname is correct and DNS is working

### Error Messages

- `Invalid IP address`: Check the IP format (e.g., 192.168.1.1)
- `Invalid port range`: Ports must be 1-65535 and start_port ≤ end_port
- `Connection refused`: Target is not accepting connections on that port

## License

This script is provided as-is for educational purposes. Use responsibly and in accordance with applicable laws and regulations.
