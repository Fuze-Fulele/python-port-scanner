# Python Multi-threaded Port Scanner
![Port Scanner results](port_scanner.png)
## Project Overview

A Python-based TCP port scanner designed to identify open ports on a target IPv4 address.

The scanner uses Python socket programming and concurrent execution to scan multiple ports efficiently.

## Features

- IPv4 address validation
- TCP port scanning
- Scans ports 1–1024
- Multi-threading with ThreadPoolExecutor
- Identifies open ports
- Displays registered TCP service names
- Connection timeout handling

## Technologies Used

- Python 3
- Socket Programming
- Concurrent Futures
- IP Address Validation

## How to Run

1. Install Python 3.
2. Clone this repository.
3. Open the project folder.
4. Run:

```bash
python port_scanner.py
```

5. Enter the target IPv4 address.

## Learning Objectives

This project demonstrates practical knowledge of:

- TCP/IP networking
- Port scanning
- Socket programming
- Multi-threading
- Python exception handling

## Limitations

This version performs TCP connect scanning. It does not perform vulnerability assessments or actual service banner grabbing.


## Disclaimer

For educational purposes and authorized network testing only. Scan only systems you own or have permission to test.
