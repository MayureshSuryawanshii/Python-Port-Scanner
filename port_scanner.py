import socket

ip = input("Enter IP address: ")
start = int(input("Enter starting port: "))
end = int(input("Enter ending port: "))

for port in range(start, end + 1):
    s = socket.socket()
    s.settimeout(0.5)

    if s.connect_ex((ip, port)) == 0:
        print(f"Port {port}: Open")
    else:
        print(f"Port {port}: Closed or unreachable")

    s.close()

print("Scan complete!")