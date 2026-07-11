from scapy.all import  IP,ICMP,TCP,UDP,ARP,Ether,sr1,srp1
from concurrent.futures import ThreadPoolExecutor
import logging, argparse, socket

logging.getLogger("scapy.runtime").setLevel(logging.ERROR)

parser = argparse.ArgumentParser(description="A custom multi-threaded IP Sweeper and Port Scanner.")
parser.add_argument("-s", "--subnet", help="The subnet to scan (e.g., 192.168.29)", required=True)
parser.add_argument("-T","--Time", help="The speed of the scan(1,5,10)",required=False)
args = parser.parse_args()

ip = args.subnet
ip_list = [f"{ip}.{i}" for i in range(1,255)]

tcp_ports = [22, 80, 443]
udp_ports = [53, 161]

speed = 50

if args.Time == "5":
	speed = 50
elif args.Time == "1":
	speed = 10
elif args.Time == "10":
	speed = 100
else:
	print("-T should have value either 1,5,10")

def udp_scan(ip,port):
	packet = IP(dst=ip) / UDP(dport=port)
	response = sr1(packet, timeout=0.5, verbose=False)
	
	if response is None:
		print(f"{port:<10}{'UDP':<11}OPEN")
	elif response.haslayer(ICMP) and (response[ICMP].code == 3 and response[ICMP].type == 3):
		pass
	else:
		print(f"{port:<10}{'UDP':<11}UNEXPECTED RESPONSE")
	
def xmas_scan(ip,port):
	packet = IP(dst=ip) / TCP(dport=port, flags="FPU")
	response = sr1(packet, timeout=0.5, verbose=False)
	
	if response is None:
		print(f"{port:<10}{'TCP':<11}OPEN/FILTERED (Xmas)")
		banner = grab_banner(ip, port)
		if banner:
			print(f"  └─> [Service]: {banner}")
			
	elif response.haslayer(TCP) and response[TCP].flags == "R":
		pass

def scan_ip(ip):
	packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=ip)
	reply = srp1(packet, timeout=0.5, verbose=False)
	if reply:
		print(f"[+] Host {ip} is UP!")
		return ip
	return None

def grab_banner(ip, port):
	try:
		s = socket.socket()
		s.settimeout(1.0)
		s.connect((ip, port))
		
		if port in [80, 443]:
			request = f"GET / HTTP/1.1\r\nHost: {ip}\r\n\r\n"
			s.send(request.encode())        
			banner = s.recv(1024).decode().strip()
			return banner
	except:
		return None

with ThreadPoolExecutor(max_workers= speed) as executor:
	res = list( executor.map (scan_ip,ip_list))
	live_hosts = [ip for ip in res if ip is not None]

print(f"\n[+] Scan complete! Found {len(live_hosts)} hosts online\n")

for ip in live_hosts:
	print("========================================")
	print(f"HOST: {ip} Status: UP")
	print("----------------------------------------")
	print(f"{'PORT':<10}{'PROTOCOL':<11}{'STATUS'}")
	
	for port in tcp_ports:
		xmas_scan(ip, port)
	
	for port in udp_ports:
		udp_scan(ip,port)
		
	print("========================================\n")