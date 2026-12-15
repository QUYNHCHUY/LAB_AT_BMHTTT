
import socket

HOST = "127.0.0.1"
PORTS = [8080, 80, 443]


def check_port(port):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(3)

    try:
        result = client.connect_ex((HOST, port))

        if result == 0:
            return "OPEN"
        else:
            return "CLOSED (refused)"

    except socket.timeout:
        return "UNKNOWN (timeout)"

    except OSError as error:
        return f"UNKNOWN ({error})"

    finally:
        client.close()


def main():
    print("======================================")
    print("       LAB 6 - PORT SCANNER")
    print("======================================")

    print(f"\nChecking localhost: {HOST}\n")

    for port in PORTS:
        status = check_port(port)
        print(f"Port {port}: {status}")


if __name__ == "__main__":
    main()
