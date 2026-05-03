# 🛡️ Advanced GUI Network Packet Sniffer

A real-time network packet analyzer built using Python, Scapy, and Tkinter.
This project captures live network traffic, displays packet details in a graphical interface, and provides powerful filtering and analysis features.

---

## 🚀 Overview

The **Advanced GUI Network Packet Sniffer** is designed to help users understand how data flows across a network.
It captures packets in real time, extracts useful information, and allows interactive filtering based on ports and IP addresses.

---

## ✨ Features

* 📡 Real-time packet capturing
* 🖥️ Graphical User Interface (GUI) using Tkinter
* 🔢 Live packet counter
* 🔍 Filter packets by port (TCP/UDP)
* 🌐 Search packets by IP address
* 💾 Export captured packets to `.pcap` (Wireshark compatible)
* 🧹 Clear/reset packet view
* 🌙 Dark mode interface
* 🧵 Multi-threaded capture (smooth UI performance)

---

## 🧰 Tech Stack

* **Language:** Python 3
* **Libraries:** Scapy, Tkinter
* **Concepts Used:**

  * Packet sniffing
  * Networking protocols (TCP, UDP, IP)
  * Multithreading
  * GUI development

---

## 📦 Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/network-sniffer.git
cd network-sniffer
```

### 2️⃣ Install Dependencies

```bash
pip3 install scapy
```

### 3️⃣ Run Application

```bash
sudo python3 gui_sniffer.py
```

> ⚠️ Note: Root privileges are required to capture network packets.

---

## 🧪 Usage Guide

1. Click **Start** to begin packet capture
2. Click **Stop** to end capture
3. Enter a port number (e.g., `80`, `443`) and click **Filter Port**
4. Enter an IP address and click **Search IP**
5. Click **Save PCAP** to export captured packets
6. Use **Clear** to reset the display

---

## 🖥️ GUI Preview

| Feature      | Description                                         |
| ------------ | --------------------------------------------------- |
| Packet Table | Displays source IP, destination IP, protocol, ports |
| Controls     | Start, Stop, Filter, Search, Save                   |
| Counter      | Shows total captured packets                        |

*(Add screenshots here for better presentation)*

---

## 📁 Project Structure

```
network-sniffer/
│── gui_sniffer.py
│── README.md
```

---

## 🔐 Ethical Use

This project is intended **only for educational purposes**.
Do not use this tool on networks without proper authorization.

---

## 🚧 Future Enhancements

* 🚨 Intrusion Detection (Port Scan Alerts)
* 📊 Real-time traffic graphs
* 🌐 Protocol analysis (HTTP, DNS)
* 🔐 Authentication system
* 📁 Log file export

---
