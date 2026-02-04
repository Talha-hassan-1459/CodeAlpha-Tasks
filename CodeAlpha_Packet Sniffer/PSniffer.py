from scapy.all import sniff

# This function is called every time a packet is captured
def process_packet(packet):
    # Check if the packet has an IP layer (to avoid errors with other types)
    if packet.haslayer('IP'):
        # Extract source IP, destination IP, and the protocol number
        src_ip = packet['IP'].src
        dst_ip = packet['IP'].dst
        proto = packet['IP'].proto
        
        print(f"Source: {src_ip} | Destination: {dst_ip} | Protocol: {proto}")


# prn is the function that will run for every packet captured
print("Starting sniffer... (Press Ctrl+C to stop)")
sniff(prn=process_packet, count=20)