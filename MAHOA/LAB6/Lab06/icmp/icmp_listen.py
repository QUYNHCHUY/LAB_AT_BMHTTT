
from pathlib import Path
from scapy.all import sniff, IP, ICMP, wrpcap
import subprocess
import time


BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "icmp_original.pcap"


def show_packet(packet):
    if IP in packet and ICMP in packet:
        ip = packet[IP]
        icmp = packet[ICMP]

        if icmp.type in (8, 0):
            packet_type = (
                "Echo Request" if icmp.type == 8
                else "Echo Reply"
            )

            print(
                f"{packet_type}: "
                f"{ip.src} -> {ip.dst} | "
                f"Type={icmp.type} | "
                f"ID={icmp.id} | "
                f"Seq={icmp.seq}"
            )


def main():
    if OUTPUT.exists():
        OUTPUT.unlink()

    captured = []

    print("======================================")
    print("       LAB 6 - ICMP PACKET LISTENER")
    print("======================================")
    print("Listening for local ping...")
    print("Waiting for local ping")

    def collect_packet(packet):
        if IP in packet and ICMP in packet:
            icmp = packet[ICMP]

            if icmp.type in (8, 0):
                captured.append(packet)
                show_packet(packet)

    sniff(
        iface=r"\Device\NPF_Loopback",
        filter="icmp and host 127.0.0.1",
        prn=collect_packet,
        timeout=30,
        count=6,
        store=False
    )

    requests = [
        packet for packet in captured
        if packet[ICMP].type == 8
    ]

    replies = [
        packet for packet in captured
        if packet[ICMP].type == 0
    ]

    if requests and replies:
        request = requests[0]
        reply = next(
            (
                packet for packet in replies
                if packet[ICMP].id == request[ICMP].id
                and packet[ICMP].seq == request[ICMP].seq
            ),
            None
        )

        if reply:
            wrpcap(str(OUTPUT), [request, reply])
            print("\nDa tim thay mot cap Echo Request/Reply.")
            print("Saved:", OUTPUT)
        else:
            print("\nKhong tim thay cap Request/Reply trung ID va Seq.")
    else:
        print("\nNo echo request/reply captured.")
        print("Hay chay lai listener truoc khi ping.")


if __name__ == "__main__":
    main()
