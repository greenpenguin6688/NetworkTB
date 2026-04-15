import pyshark
import asyncio
from scapy.all import get_if_list, get_if_addr

def list_interfaces():
    print("Available network interfaces:")
    interfaces = get_if_list()
    for i, interface in enumerate(interfaces):
        try:
            ip_address = get_if_addr(interface)
            print(f"{i + 1}: {interface} (IP: {ip_address})")
        except Exception:
            print(f"{i + 1}: {interface} (IP: Not available)")
    return interfaces

async def capture_packets(interface):
    print(f"Starting packet capture on {interface}...")
    capture = pyshark.LiveCapture(interface=interface)

    for packet in capture.sniff_continuously():  # Changed to a synchronous loop
        try:
            if 'mercenary exchange' in str(packet):
                print("[MATCH FOUND]", packet)
        except Exception as e:
            print(f"Error processing packet: {e}")

if __name__ == "__main__":
    interfaces = list_interfaces()
    choice = int(input("Enter the network interface number to sniff on: "))
    selected_interface = interfaces[choice - 1]
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(capture_packets(selected_interface))