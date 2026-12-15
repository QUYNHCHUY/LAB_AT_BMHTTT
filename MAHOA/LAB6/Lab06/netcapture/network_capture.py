
from scapy.all import sniff, IP, TCP, get_if_list
from datetime import datetime


def find_loopback():
    for iface in get_if_list():
        if "NPF_Loopback" in iface:
            return iface

    return None


def show_packet(packet):
    if IP in packet and TCP in packet:
        ip = packet[IP]
        tcp = packet[TCP]

        source = f"{ip.src}:{tcp.sport}"
        destination = f"{ip.dst}:{tcp.dport}"

        flags = tcp.sprintf("%TCP.flags%")
        length = len(packet)

        print(
            f"[{datetime.now().strftime('%H:%M:%S')}] "
            f"{source} -> {destination} "
            f"Flags={flags} Len={length}"
        )


def main():
    print("======================================")
    print("       LAB 6 - TCP PACKET CAPTURE")
    print("======================================")

    interface = find_loopback()

    if interface is None:
        print("[!] Khong tim thay card Loopback.")
        return

    print("Loopback interface:", interface)
    print("Listening for local TCP 8080 (30 seconds)...")

    try:
        sniff(
            iface=interface,
            filter="tcp port 8080",
            prn=show_packet,
            timeout=30,
            count=20,
            store=False
        )

        print("\nDa ket thuc qua trinh bat goi TCP.")

    except Exception as error:
        print("[!] Loi khi bat goi:", error)


if __name__ == "__main__":
    main()
