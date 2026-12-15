
import requests
from scapy.all import ARP, Ether, srp, conf, get_if_list, get_if_addr


def get_gateway():
    route = conf.route.route("0.0.0.0")
    return route[0], route[1], route[2]


def get_vendor(mac):
    try:
        url = f"https://api.macvendors.com/{mac}"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            return response.text

        return "Khong tim thay thong tin hang san xuat"

    except requests.RequestException:
        return "Khong the tra cuu hang san xuat"


def scan_gateway(interface, gateway):
    print("\nDang gui ARP Request den Gateway...")

    packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=gateway)

    answered, unanswered = srp(
        packet,
        iface=interface,
        timeout=3,
        verbose=False
    )

    if not answered:
        print("[!] No ARP reply - Khong nhan duoc phan hoi.")
        return None

    for sent, received in answered:
        print("\n[+] ARP Reply nhan duoc!")
        print("Gateway IP :", received.psrc)
        print("Gateway MAC:", received.hwsrc)

        return received.hwsrc

    return None


def main():
    print("======================================")
    print("       LAB 6 - ARP GATEWAY SCANNER")
    print("======================================")

    interface = None

    for iface in get_if_list():
        if get_if_addr(iface) == "172.19.4.132":
            interface = iface
            break

    if interface is None:
        print("[!] Khong tim thay card Wi-Fi.")
        return

    source_ip = "172.19.4.132"
    gateway = "172.19.0.1"

    print("\nThong tin card mang:")
    print("Interface :", interface)
    print("IP may tinh:", source_ip)
    print("Gateway   :", gateway)

    print("\nHay doi chieu voi ket qua ipconfig.")
    print("Card Wi-Fi: Wi-Fi")
    print("IP may tinh: 172.19.4.132")
    print("Gateway: 172.19.0.1")

    confirm = input(
        "\nThong tin card va Gateway co dung mang rieng cua ban? (y/n): "
    ).strip().lower()

    if confirm != "y":
        print("[!] Da huy thao tac ARP.")
        return

    mac = scan_gateway(interface, gateway)

    if mac is None:
        return

    lookup = input(
        "\nBan co muon tra cuu hang san xuat MAC? (y/n): "
    ).strip().lower()

    if lookup == "y":
        print("\nHang san xuat:", get_vendor(mac))

    print("\nHoan thanh kiem tra ARP Gateway.")


if __name__ == "__main__":
    main()
