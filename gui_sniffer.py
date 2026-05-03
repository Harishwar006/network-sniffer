import tkinter as tk
from tkinter import ttk, filedialog
from scapy.all import sniff, IP, TCP, UDP, wrpcap
import threading

captured_packets = []
sniffing = False
packet_count = 0

# =========================
# Packet Processing
# =========================
def process_packet(packet):
    global packet_count

    if not sniffing:
        return

    if packet.haslayer(IP):
        ip = packet[IP]

        protocol = "OTHER"
        sport = ""
        dport = ""

        if packet.haslayer(TCP):
            protocol = "TCP"
            sport = packet[TCP].sport
            dport = packet[TCP].dport
        elif packet.haslayer(UDP):
            protocol = "UDP"
            sport = packet[UDP].sport
            dport = packet[UDP].dport

        captured_packets.append(packet)
        packet_count += 1

        # Update counter
        counter_label.config(text=f"Packets: {packet_count}")

        # Insert into table
        tree.insert("", "end", values=(
            ip.src, ip.dst, protocol, sport, dport
        ))

# =========================
# Sniffing Thread
# =========================
def sniff_packets():
    sniff(prn=process_packet, store=False)

# =========================
# Controls
# =========================
def start_capture():
    global sniffing
    sniffing = True
    threading.Thread(target=sniff_packets, daemon=True).start()

def stop_capture():
    global sniffing
    sniffing = False

def clear_table():
    for row in tree.get_children():
        tree.delete(row)

def filter_by_port():
    port = port_entry.get()
    if not port.isdigit():
        return

    port = int(port)
    clear_table()

    for packet in captured_packets:
        if packet.haslayer(IP):
            ip = packet[IP]

            if packet.haslayer(TCP):
                tcp = packet[TCP]
                if tcp.sport == port or tcp.dport == port:
                    tree.insert("", "end", values=(
                        ip.src, ip.dst, "TCP", tcp.sport, tcp.dport
                    ))

            elif packet.haslayer(UDP):
                udp = packet[UDP]
                if udp.sport == port or udp.dport == port:
                    tree.insert("", "end", values=(
                        ip.src, ip.dst, "UDP", udp.sport, udp.dport
                    ))

def search_by_ip():
    ip_search = ip_entry.get()
    clear_table()

    for packet in captured_packets:
        if packet.haslayer(IP):
            ip = packet[IP]

            if ip.src == ip_search or ip.dst == ip_search:
                protocol = "OTHER"
                sport = ""
                dport = ""

                if packet.haslayer(TCP):
                    protocol = "TCP"
                    sport = packet[TCP].sport
                    dport = packet[TCP].dport
                elif packet.haslayer(UDP):
                    protocol = "UDP"
                    sport = packet[UDP].sport
                    dport = packet[UDP].dport

                tree.insert("", "end", values=(
                    ip.src, ip.dst, protocol, sport, dport
                ))

def save_pcap():
    file_path = filedialog.asksaveasfilename(defaultextension=".pcap")
    if file_path:
        wrpcap(file_path, captured_packets)

# =========================
# GUI Setup (Dark Mode)
# =========================
root = tk.Tk()
root.title("Advanced Network Packet Sniffer")
root.configure(bg="#1e1e1e")

style = ttk.Style()
style.theme_use("default")

style.configure("Treeview",
                background="#2b2b2b",
                foreground="white",
                fieldbackground="#2b2b2b")

style.configure("Treeview.Heading",
                background="#444",
                foreground="white")

# Table
columns = ("Source IP", "Destination IP", "Protocol", "Source Port", "Dest Port")
tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)

tree.pack(fill="both", expand=True)

# Controls Frame
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(pady=10)

# Buttons
tk.Button(frame, text="Start", command=start_capture, bg="green").pack(side="left", padx=5)
tk.Button(frame, text="Stop", command=stop_capture, bg="red").pack(side="left", padx=5)
tk.Button(frame, text="Clear", command=clear_table).pack(side="left", padx=5)
tk.Button(frame, text="Save PCAP", command=save_pcap).pack(side="left", padx=5)

# Port Filter
port_entry = tk.Entry(frame)
port_entry.pack(side="left", padx=5)
tk.Button(frame, text="Filter Port", command=filter_by_port).pack(side="left", padx=5)

# IP Search
ip_entry = tk.Entry(frame)
ip_entry.pack(side="left", padx=5)
tk.Button(frame, text="Search IP", command=search_by_ip).pack(side="left", padx=5)

# Packet Counter
counter_label = tk.Label(root, text="Packets: 0", fg="white", bg="#1e1e1e")
counter_label.pack()

root.mainloop()
