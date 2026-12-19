from scapy.all import IP, ICMP, Raw

# =====================================
# IP Spoofing Simulation
# =====================================

# Actual sender information
actual_source = "192.168.1.10"

# Forged source IP
spoofed_source = "192.168.1.99"

# Local destination
destination = "127.0.0.1"

# Create simulated IP packet
packet = (
    IP(
        src=spoofed_source,
        dst=destination
    )
    / ICMP()
    / Raw(load="IP Spoofing Simulation")
)

# Display packet information
print("========== IP SPOOFING SIMULATION ==========")

print("Actual Sender IP :", actual_source)
print("Forged Source IP :", packet[IP].src)
print("Destination IP   :", packet[IP].dst)

print("\n========== PACKET DETAILS ==========")

packet.show()

print("\n========== SUMMARY ==========")

print("Protocol         : ICMP")
print("Source IP        :", packet[IP].src)
print("Destination IP   :", packet[IP].dst)

print("\nPacket created successfully.")
print("No packet was transmitted.")
