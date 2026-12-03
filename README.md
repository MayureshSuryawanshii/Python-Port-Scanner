# Python Port Scanner

## About This Project

I created a simple port scanner using Python to gain hands-on experience with networking, socket programming, and cybersecurity.

My main goal was to understand how port scanning works and how cybersecurity analysts can identify open ports and exposed network services.

## Tools Used

- Python
- Python Socket Library
- Visual Studio Code
- Windows
- Ubuntu Linux
- VMware Workstation

## How It Works

The program allows the user to enter a target IP address and a range of ports to scan. It attempts to establish a TCP connection to each port and displays whether the port is open, closed, or unreachable.

## What I Did

### 1. Developed the Port Scanner

I wrote a simple Python program using the built-in socket library to scan TCP ports.

### 2. Tested on My Local Computer

I scanned my Windows computer using the localhost IP address and successfully identified port 135 as open.

### 3. Tested With an HTTP Server

I created a local HTTP server on port 8000 and used my scanner to detect it. After stopping the server, I ran another scan to verify that the port was no longer reachable.

### 4. Tested on an Ubuntu Virtual Machine

I started an HTTP server on my Ubuntu virtual machine using VMware Workstation. I then ran my Python scanner from Windows and successfully detected port 8000 on the Ubuntu machine.

## Results

| Test | Result |
| Windows localhost scan | Port 135 detected |
| HTTP server running | Port 8000 open |
| HTTP server stopped | Port 8000 no longer reachable |
| Ubuntu virtual machine scan | Port 8000 detected |

## How to Run

Run the following command:

```bash
python port_scanner.py
```

Enter the target IP address, starting port, and ending port when prompted.

No additional Python libraries are required.

## What I Learned

- Python socket programming
- TCP connections
- IP addressing and network ports
- Identifying open and unreachable ports
- Communication between Windows and Linux
- Basic network reconnaissance
- Testing and troubleshooting network services

## Limitations

This is a beginner-level TCP port scanner. It scans ports sequentially and does not include advanced error handling, service identification, or vulnerability detection.

This project was created for educational purposes and tested within my own home lab.

## Lab Screenshots

### 1. Windows Localhost Scan
![Localhost Scan](01_localhost_scan.png)

### 2. HTTP Server Running
![Open Port Test](02_http_server_open.png)

### 3. HTTP Server Stopped
![Closed Port Test](03_http_server_stopped.png)

### 4. Ubuntu Virtual Machine Scan
![Ubuntu VM Scan](04_ubuntu_vm_scan.png)



