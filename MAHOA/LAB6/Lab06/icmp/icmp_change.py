
from pathlib import Path
from scapy.all import IP, ICMP, Raw, rdpcap, raw

BASE = Path(__file__).resolve().parent
INPUT = BASE / "icmp_original.pcap"

print("======================================")
print("       LAB 6 - ICMP PACKET MODIFY")
print("======================================")

# Doc goi ICMP goc
if INPUT.exists():
    packets = rdpcap(str(INPUT))

    original = next(
        (
            packet for packet in packets
            if IP in packet
            and ICMP in packet
            and packet[ICMP].type == 8
        ),
        None
    )

    source = "Captured ping" if original else "Offline practice"
else:
    original = None
    source = "Offline practice"

# Tao goi luyen tap neu khong co goi goc
if original is None:
    original = (
        IP(src="127.0.0.1", dst="127.0.0.1")
        / ICMP(type=8, id=1, seq=1)
        / Raw(load=b"LAB6")
    )

print("\nSource:", source)

old_payload = (
    bytes(original[Raw].load)
    if Raw in original else b""
)

print("Original payload:", old_payload)
print("Original IP length:", original[IP].len)
print("Original ICMP checksum:", original[ICMP].chksum)

# Dung lai goi IP/ICMP sach tu thong tin goi goc
modified = (
    IP(
        src=original[IP].src,
        dst=original[IP].dst,
        ttl=original[IP].ttl,
        id=original[IP].id
    )
    / ICMP(
        type=original[ICMP].type,
        code=original[ICMP].code,
        id=original[ICMP].id,
        seq=original[ICMP].seq
    )
    / Raw(load=b"LAB6_MODIFIED")
)

# Tu dong tinh lai length va checksum khi serialize
modified = IP(raw(modified))

print("\nModified payload:", bytes(modified[Raw].load))
print("\nModified packet:")
modified.show()

print("Packet length:", len(raw(modified)))
print("IP length:", modified[IP].len)
print("IP checksum:", modified[IP].chksum)
print("ICMP checksum:", modified[ICMP].chksum)

print("\nKhong gui goi ICMP da chinh sua len mang.")
