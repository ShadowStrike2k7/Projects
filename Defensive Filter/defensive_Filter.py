from scapy.all import sniff, IP, TCP

def process_packet(packet):
	if packet.haslayer(IP):
		if packet.haslayer(TCP):
			if packet[TCP].dport == 80:
				print(f"Warning, unencrypted HTTP traffic detected from {packet[IP].src}")
	
    
sniff(iface="eth0",prn=process_packet)