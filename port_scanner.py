import socket
import time
from concurrent.futures import ThreadPoolExecutor
from colorama import Fore, init

init()

open_ports = []

target = input("Enter target (IP or domain): ")

try:
    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))
except ValueError:
    print(Fore.RED + "❌ Please enter valid port numbers")
    exit()

print(Fore.CYAN + f"\nScanning {target} from port {start_port} to {end_port}\n")

start_time = time.time()

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.3)

    result = s.connect_ex((target, port))

    if result == 0:
        print(Fore.GREEN + f"Port {port} → OPEN")
        open_ports.append(port)

    s.close()

with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan_port, range(start_port, end_port + 1))

end_time = time.time()

print(Fore.YELLOW + f"\nScan completed in {round(end_time - start_time, 2)} seconds")

with open("scan_results.txt", "w") as file:
    for port in open_ports:
        file.write(f"Port {port} OPEN\n")

print(Fore.MAGENTA + "Results saved to scan_results.txt")