import json
import os
import sys

PROGRESS_FILE = "progress.json"


# ==============================
# QUESTION ENGINE
# ==============================

def ask_text(q, answer):
    user = input(f"\n{q}\n> ").strip().lower()
    return user == answer.lower()


def ask_contains(q, keywords):
    user = input(f"\n{q}\n> ").strip().lower()
    return all(k.lower() in user for k in keywords)


def ask_cmd(q, expected_parts):
    print("\nType the REAL command you would use.")
    user = input(f"{q}\n$ ").strip().lower()
    return all(p in user for p in expected_parts)


def ask_mcq(q, options, answer):
    print("\n" + q)
    for i, opt in enumerate(options, 1):
        print(f"{i}. {opt}")
    user = input("> ").strip()
    return user == str(answer)


# ==============================
# TASK DATABASE
# ==============================

TASKS = [

# =========================================
# 100 Networking Tasks Only
# =========================================

# -----------------------------
# Basics 1–20 (Core concepts)
# -----------------------------

{"title":"Networking 1","questions":[("text","Which protocol is connection oriented? (tcp/udp)","tcp")]},
{"title":"Networking 2","questions":[("text","Which protocol is unreliable but fast? (tcp/udp)","udp")]},
{"title":"Networking 3","questions":[("contains","Explain what DNS does",["name","ip"])]},
{"title":"Networking 4","questions":[("text","HTTP default port?","80")]},
{"title":"Networking 5","questions":[("text","HTTPS default port?","443")]},
{"title":"Networking 6","questions":[("text","FTP default port?","21")]},
{"title":"Networking 7","questions":[("text","SSH default port?","22")]},
{"title":"Networking 8","questions":[("text","SMTP default port?","25")]},
{"title":"Networking 9","questions":[("text","DNS port?","53")]},
{"title":"Networking 10","questions":[("text","RDP port?","3389")]},
{"title":"Networking 11","questions":[("contains","Expand LAN",["local","network"])]},
{"title":"Networking 12","questions":[("contains","Expand WAN",["wide","network"])]},
{"title":"Networking 13","questions":[("contains","Expand IP",["internet","protocol"])]},
{"title":"Networking 14","questions":[("contains","Expand TCP",["transmission","control"])]},
{"title":"Networking 15","questions":[("contains","Expand UDP",["user","datagram"])]},
{"title":"Networking 16","questions":[("contains","What device routes traffic between networks?",["router"])]},
{"title":"Networking 17","questions":[("contains","What device connects devices inside same network?",["switch"])]},
{"title":"Networking 18","questions":[("contains","What device filters traffic using rules?",["firewall"])]},
{"title":"Networking 19","questions":[("contains","Private IP range starts with 192.168 is used for?",["private"])]},
{"title":"Networking 20","questions":[("contains","Loopback address contains which number?",["127"])]},

# -----------------------------
# Linux Commands 21–40
# -----------------------------

{"title":"Networking 21","questions":[("cmd","Command to ping google.com",["ping","google.com"])]},
{"title":"Networking 22","questions":[("cmd","Command to display interfaces",["ifconfig"])]},
{"title":"Networking 23","questions":[("cmd","Modern command to show interfaces",["ip","addr"])]},
{"title":"Networking 24","questions":[("cmd","Command to show routing table",["route"])]},
{"title":"Networking 25","questions":[("cmd","Alternative routing command",["ip","route"])]},
{"title":"Networking 26","questions":[("cmd","Command to show open connections",["netstat"])]},
{"title":"Networking 27","questions":[("cmd","Modern replacement for netstat",["ss"])]},
{"title":"Networking 28","questions":[("cmd","Command to test DNS resolution",["nslookup"])]},
{"title":"Networking 29","questions":[("cmd","Command to query DNS records advanced",["dig"])]},
{"title":"Networking 30","questions":[("cmd","Command to trace route to 8.8.8.8",["traceroute","8.8.8.8"])]},
{"title":"Networking 31","questions":[("cmd","Command to download webpage via CLI",["curl"])]},
{"title":"Networking 32","questions":[("cmd","Command to fetch file from URL",["wget"])]},
{"title":"Networking 33","questions":[("cmd","Scan ports on localhost using nmap",["nmap","127.0.0.1"])]},
{"title":"Networking 34","questions":[("cmd","Listen on port 4444 using netcat",["nc","-l"])]},
{"title":"Networking 35","questions":[("cmd","Connect to port 80 using netcat",["nc","80"])]},
{"title":"Networking 36","questions":[("cmd","Show ARP table",["arp"])]},
{"title":"Networking 37","questions":[("cmd","Clear ARP cache",["arp","-d"])]},
{"title":"Networking 38","questions":[("cmd","Restart networking service",["systemctl"])]},
{"title":"Networking 39","questions":[("cmd","Check DNS servers in Linux",["cat","resolv"])]},
{"title":"Networking 40","questions":[("cmd","Capture packets using tcpdump",["tcpdump"])]},

# -----------------------------
# Wireshark & Traffic 41–60
# -----------------------------

{"title":"Networking 41","questions":[("text","Wireshark filter for HTTP?","http")]},
{"title":"Networking 42","questions":[("text","Wireshark filter for DNS?","dns")]},
{"title":"Networking 43","questions":[("text","Wireshark filter for TCP only?","tcp")]},
{"title":"Networking 44","questions":[("text","Wireshark filter for UDP only?","udp")]},
{"title":"Networking 45","questions":[("text","Wireshark filter for port 80 traffic?","tcp.port==80")]},
{"title":"Networking 46","questions":[("contains","First TCP handshake step?",["syn"])]},
{"title":"Networking 47","questions":[("contains","Second TCP handshake step?",["syn","ack"])]},
{"title":"Networking 48","questions":[("contains","Third TCP handshake step?",["ack"])]},
{"title":"Networking 49","questions":[("contains","Protocol used to map IP to MAC?",["arp"])]},
{"title":"Networking 50","questions":[("contains","Protocol used for secure web browsing?",["https"])]},
{"title":"Networking 51","questions":[("contains","Protocol used to transfer files insecurely?",["ftp"])]},
{"title":"Networking 52","questions":[("contains","Protocol for secure remote login?",["ssh"])]},
{"title":"Networking 53","questions":[("contains","Protocol used to send email?",["smtp"])]},
{"title":"Networking 54","questions":[("contains","Protocol used to receive email pop3 or imap choose imap?",["imap"])]},
{"title":"Networking 55","questions":[("contains","Packet capture tool besides wireshark?",["tcpdump"])]},
{"title":"Networking 56","questions":[("contains","MAC address length in bytes?",["6"])]},
{"title":"Networking 57","questions":[("contains","IPv4 length in bits?",["32"])]},
{"title":"Networking 58","questions":[("contains","IPv6 length in bits?",["128"])]},
{"title":"Networking 59","questions":[("contains","Broadcast address ends with which number usually?",["255"])]},
{"title":"Networking 60","questions":[("contains","Subnet mask 255.255.255.0 equals slash?",["24"])]},

# -----------------------------
# Security & Advanced 61–80
# -----------------------------

{"title":"Networking 61","questions":[("contains","What attack floods network with traffic?",["dos"])]},
{"title":"Networking 62","questions":[("contains","Encrypted DNS is called dns over what?",["https"])]},
{"title":"Networking 63","questions":[("contains","VPN provides secure what type tunnel?",["encrypted"])]},
{"title":"Networking 64","questions":[("contains","Firewall blocks traffic based on what? (rules)",["rule"])]},
{"title":"Networking 65","questions":[("contains","IDS stands for intrusion what system?",["detection"])]},
{"title":"Networking 66","questions":[("contains","IPS stands for intrusion what system?",["prevention"])]},
{"title":"Networking 67","questions":[("contains","Sniffing captures what type of data?",["packet"])]},
{"title":"Networking 68","questions":[("contains","MITM stands for man in the what?",["middle"])]},
{"title":"Networking 69","questions":[("contains","HTTPS uses which encryption protocol?",["tls"])]},
{"title":"Networking 70","questions":[("contains","Port scanning tool commonly used?",["nmap"])]},
{"title":"Networking 71","questions":[("cmd","Aggressive nmap scan",["nmap","-a"])]},
{"title":"Networking 72","questions":[("cmd","Scan only top 100 ports",["nmap","-f"])]},
{"title":"Networking 73","questions":[("cmd","Save nmap output to file out.txt",["-o","out.txt"])]},
{"title":"Networking 74","questions":[("cmd","UDP scan using nmap",["-s","u"])]},
{"title":"Networking 75","questions":[("cmd","TCP SYN scan using nmap",["-s","s"])]},
{"title":"Networking 76","questions":[("contains","What protocol auto assigns IP addresses?",["dhcp"])]},
{"title":"Networking 77","questions":[("contains","Default gateway used to reach what type network?",["outside"])]},
{"title":"Networking 78","questions":[("contains","Port 443 traffic is encrypted true or false answer true?",["true"])]},
{"title":"Networking 79","questions":[("contains","Switch works at which OSI layer number 2 or 3 choose 2?",["2"])]},
{"title":"Networking 80","questions":[("contains","Router works at which OSI layer number 3?",["3"])]},

# -----------------------------
# Troubleshooting 81–100
# -----------------------------

{"title":"Networking 81","questions":[("cmd","Check connectivity then route path command combined answer traceroute",["traceroute"])]},
{"title":"Networking 82","questions":[("cmd","Show listening ports only using netstat",["-l"])]},
{"title":"Networking 83","questions":[("cmd","Show processes using ports netstat option",["-p"])]},
{"title":"Networking 84","questions":[("cmd","Verbose tcpdump capture",["tcpdump","-v"])]},
{"title":"Networking 85","questions":[("cmd","Capture only port 80 traffic tcpdump",["port","80"])]},
{"title":"Networking 86","questions":[("contains","Ping measures what? (latency/time)",["time"])]},
{"title":"Networking 87","questions":[("contains","DNS failure causes domain not what? (resolve)",["resolve"])]},
{"title":"Networking 88","questions":[("contains","HTTPS certificate provides what? (trust)",["trust"])]},
{"title":"Networking 89","questions":[("contains","Packet loss affects which quality? (performance)",["performance"])]},
{"title":"Networking 90","questions":[("contains","High delay is called what? (latency)",["latency"])]},
{"title":"Networking 91","questions":[("contains","Continuous ping option uses which flag? (c)",["-c"])]},
{"title":"Networking 92","questions":[("contains","MTU stands for maximum what unit?",["transmission"])]},
{"title":"Networking 93","questions":[("contains","Subnet divides network into smaller what?",["network"])]},
{"title":"Networking 94","questions":[("contains","CIDR uses slash notation true or false answer true?",["true"])]},
{"title":"Networking 95","questions":[("contains","MAC filtering blocks based on what address?",["mac"])]},
{"title":"Networking 96","questions":[("contains","Port 22 is secure shell abbreviation?",["ssh"])]},
{"title":"Networking 97","questions":[("contains","Which tool resolves domain quickly command dig or ping choose dig?",["dig"])]},
{"title":"Networking 98","questions":[("contains","Network monitoring looks for abnormal what? (traffic)",["traffic"])]},
{"title":"Networking 99","questions":[("contains","Log analysis helps detect what? (attack)",["attack"])]},
{"title":"Networking 100","questions":[("contains","CIA triad includes availability yes or no answer yes?",["yes"])]},


# =========================================
# TASK 2 — Wireshark Basics
# =========================================

# =========================================
# 100 Wireshark Only Tasks
# =========================================


# -----------------------------
# Basics 1–20
# -----------------------------

{"title":"Wireshark 1","questions":[("contains","What is Wireshark mainly used for?",["packet"])]},
{"title":"Wireshark 2","questions":[("text","Extension of capture files? (.pcap/.txt)",".pcap")]},
{"title":"Wireshark 3","questions":[("contains","Packets are captured from what? (network/interface)",["interface"])]},
{"title":"Wireshark 4","questions":[("text","Filter for HTTP traffic?","http")]},
{"title":"Wireshark 5","questions":[("text","Filter for HTTPS traffic?","tls")]},
{"title":"Wireshark 6","questions":[("text","Filter for DNS traffic?","dns")]},
{"title":"Wireshark 7","questions":[("text","Filter for TCP only?","tcp")]},
{"title":"Wireshark 8","questions":[("text","Filter for UDP only?","udp")]},
{"title":"Wireshark 9","questions":[("contains","Packet capture before filtering is called what? (raw)",["raw"])]},
{"title":"Wireshark 10","questions":[("contains","Capture stops when clicking which button? (stop)",["stop"])]},
{"title":"Wireshark 11","questions":[("contains","Display filters affect view not capture true or false answer true?",["true"])]},
{"title":"Wireshark 12","questions":[("contains","Capture filters use syntax like which tool? (tcpdump)",["tcpdump"])]},
{"title":"Wireshark 13","questions":[("text","Filter for ICMP traffic?","icmp")]},
{"title":"Wireshark 14","questions":[("contains","Protocol column shows which information? (protocol)",["protocol"])]},
{"title":"Wireshark 15","questions":[("contains","Time column shows packet what? (timestamp)",["time"])]},
{"title":"Wireshark 16","questions":[("contains","Info column shows packet what? (details)",["detail"])]},
{"title":"Wireshark 17","questions":[("contains","Packets are displayed top to bottom by what? (time)",["time"])]},
{"title":"Wireshark 18","questions":[("contains","Right click follow tcp what? (stream)",["stream"])]},
{"title":"Wireshark 19","questions":[("contains","Follow UDP what? (stream)",["stream"])]},
{"title":"Wireshark 20","questions":[("contains","Packet bytes pane shows data in which format? (hex)",["hex"])]},

# -----------------------------
# Filters 21–40
# -----------------------------

{"title":"Wireshark 21","questions":[("text","Filter for port 80 traffic?","tcp.port==80")]},
{"title":"Wireshark 22","questions":[("text","Filter for port 443 traffic?","tcp.port==443")]},
{"title":"Wireshark 23","questions":[("text","Filter by IP address 192.168.1.5?","ip.addr==192.168.1.5")]},
{"title":"Wireshark 24","questions":[("text","Filter only source IP 10.0.0.1?","ip.src==10.0.0.1")]},
{"title":"Wireshark 25","questions":[("text","Filter only destination IP 8.8.8.8?","ip.dst==8.8.8.8")]},
{"title":"Wireshark 26","questions":[("text","Filter tcp and port 22?","tcp.port==22")]},
{"title":"Wireshark 27","questions":[("text","Filter for DNS queries only?","dns")]},
{"title":"Wireshark 28","questions":[("text","Filter for ARP packets?","arp")]},
{"title":"Wireshark 29","questions":[("text","Filter for failed HTTP status 404?","http.response.code==404")]},
{"title":"Wireshark 30","questions":[("contains","Logical AND operator in filters uses which word?",["and"])]},
{"title":"Wireshark 31","questions":[("contains","Logical OR operator uses which word?",["or"])]},
{"title":"Wireshark 32","questions":[("contains","NOT operator uses which symbol or word?",["not"])]},
{"title":"Wireshark 33","questions":[("text","Filter packets larger than 1000 bytes?","frame.len>1000")]},
{"title":"Wireshark 34","questions":[("text","Filter only SYN packets?","tcp.flags.syn==1")]},
{"title":"Wireshark 35","questions":[("text","Filter only ACK packets?","tcp.flags.ack==1")]},
{"title":"Wireshark 36","questions":[("text","Filter only retransmissions?","tcp.analysis.retransmission")]},
{"title":"Wireshark 37","questions":[("contains","Filter for errors uses which keyword? (error)",["error"])]},
{"title":"Wireshark 38","questions":[("text","Filter for DHCP traffic?","bootp")]},
{"title":"Wireshark 39","questions":[("text","Filter for TLS handshake?","tls.handshake")]},
{"title":"Wireshark 40","questions":[("text","Filter by MAC address aa:bb:cc:dd:ee:ff?","eth.addr==aa:bb:cc:dd:ee:ff")]},

# -----------------------------
# Protocol Analysis 41–60
# -----------------------------

{"title":"Wireshark 41","questions":[("contains","TCP handshake first packet flag?",["syn"])]},
{"title":"Wireshark 42","questions":[("contains","Second handshake contains which two flags?",["syn","ack"])]},
{"title":"Wireshark 43","questions":[("contains","Final handshake contains which flag?",["ack"])]},
{"title":"Wireshark 44","questions":[("contains","DNS resolves domain to what? (ip)",["ip"])]},
{"title":"Wireshark 45","questions":[("contains","ARP maps IP to what? (mac)",["mac"])]},
{"title":"Wireshark 46","questions":[("contains","HTTP method for retrieving pages? (get)",["get"])]},
{"title":"Wireshark 47","questions":[("contains","HTTP method for submitting data? (post)",["post"])]},
{"title":"Wireshark 48","questions":[("contains","Encrypted web traffic uses which protocol? (tls)",["tls"])]},
{"title":"Wireshark 49","questions":[("contains","Which protocol shows domain queries? (dns)",["dns"])]},
{"title":"Wireshark 50","questions":[("contains","Which protocol shows file transfers insecurely? (ftp)",["ftp"])]},
{"title":"Wireshark 51","questions":[("contains","SSH traffic is encrypted true or false answer true?",["true"])]},
{"title":"Wireshark 52","questions":[("contains","ICMP echo request is also called what? (ping)",["ping"])]},
{"title":"Wireshark 53","questions":[("contains","Which protocol handles emails sending? (smtp)",["smtp"])]},
{"title":"Wireshark 54","questions":[("contains","Which protocol handles secure browsing? (https)",["https"])]},
{"title":"Wireshark 55","questions":[("contains","TLS handshake includes certificate exchange true or false answer true?",["true"])]},
{"title":"Wireshark 56","questions":[("contains","Protocol for time sync is called what? (ntp)",["ntp"])]},
{"title":"Wireshark 57","questions":[("contains","Protocol for dynamic IP assignment? (dhcp)",["dhcp"])]},
{"title":"Wireshark 58","questions":[("contains","Which protocol shows broadcast requests often? (arp)",["arp"])]},
{"title":"Wireshark 59","questions":[("contains","TCP guarantees delivery yes or no answer yes?",["yes"])]},
{"title":"Wireshark 60","questions":[("contains","UDP has no handshake true or false answer true?",["true"])]},

# -----------------------------
# Troubleshooting 61–80
# -----------------------------

{"title":"Wireshark 61","questions":[("contains","High delay between packets indicates what? (latency)",["latency"])]},
{"title":"Wireshark 62","questions":[("contains","Repeated packets indicate what issue? (retransmission)",["retransmission"])]},
{"title":"Wireshark 63","questions":[("contains","Packet loss causes what issue? (performance)",["performance"])]},
{"title":"Wireshark 64","questions":[("contains","RST flag indicates what? (reset)",["reset"])]},
{"title":"Wireshark 65","questions":[("contains","FIN flag indicates connection what? (close)",["close"])]},
{"title":"Wireshark 66","questions":[("contains","Duplicate ACK suggests what issue? (loss)",["loss"])]},
{"title":"Wireshark 67","questions":[("contains","Time to live abbreviation is what? (ttl)",["ttl"])]},
{"title":"Wireshark 68","questions":[("contains","Which protocol helps path discovery? (icmp)",["icmp"])]},
{"title":"Wireshark 69","questions":[("contains","HTTP 200 means what? (ok)",["ok"])]},
{"title":"Wireshark 70","questions":[("contains","HTTP 404 means what? (not found)",["not"])]},
{"title":"Wireshark 71","questions":[("contains","Large number of SYN packets may indicate what attack? (syn)",["syn"])]},
{"title":"Wireshark 72","questions":[("contains","Port scanning shows many what attempts? (connection)",["connection"])]},
{"title":"Wireshark 73","questions":[("contains","DNS failures appear as what responses? (error)",["error"])]},
{"title":"Wireshark 74","questions":[("contains","Encrypted payload appears unreadable true or false answer true?",["true"])]},
{"title":"Wireshark 75","questions":[("contains","TCP window size relates to what? (flow)",["flow"])]},
{"title":"Wireshark 76","questions":[("contains","Which tab shows protocol hierarchy? (statistics)",["statistics"])]},
{"title":"Wireshark 77","questions":[("contains","Expert info highlights what? (problems)",["problem"])]},
{"title":"Wireshark 78","questions":[("contains","Conversation stats show which two endpoints? (ip)",["ip"])]},
{"title":"Wireshark 79","questions":[("contains","IO graph shows traffic over what? (time)",["time"])]},
{"title":"Wireshark 80","questions":[("contains","Color rules help identify packets quickly true or false answer true?",["true"])]},

# -----------------------------
# Security & Advanced 81–100
# -----------------------------

{"title":"Wireshark 81","questions":[("contains","Sniffing passwords visible only in which traffic? (http)",["http"])]},
{"title":"Wireshark 82","questions":[("contains","HTTPS hides credentials true or false answer true?",["true"])]},
{"title":"Wireshark 83","questions":[("contains","Follow stream helps reconstruct what? (conversation)",["conversation"])]},
{"title":"Wireshark 84","questions":[("contains","Export objects feature extracts what? (files)",["file"])]},
{"title":"Wireshark 85","questions":[("contains","Capture filter for only port 80 uses syntax tcp port what? (80)",["80"])]},
{"title":"Wireshark 86","questions":[("contains","Promiscuous mode captures all traffic true or false answer true?",["true"])]},
{"title":"Wireshark 87","questions":[("contains","Monitor mode used mainly for which networks? (wifi)",["wifi"])]},
{"title":"Wireshark 88","questions":[("contains","Which protocol can reveal usernames in plain text? (ftp)",["ftp"])]},
{"title":"Wireshark 89","questions":[("contains","Telnet traffic is encrypted yes or no answer no?",["no"])]},
{"title":"Wireshark 90","questions":[("contains","ARP spoofing involves fake what replies? (arp)",["arp"])]},
{"title":"Wireshark 91","questions":[("contains","DNS tunneling hides data inside which protocol? (dns)",["dns"])]},
{"title":"Wireshark 92","questions":[("contains","Many small packets quickly may indicate what attack? (flood)",["flood"])]},
{"title":"Wireshark 93","questions":[("contains","TLS certificate contains public what? (key)",["key"])]},
{"title":"Wireshark 94","questions":[("contains","Malformed packets are shown as what? (error)",["error"])]},
{"title":"Wireshark 95","questions":[("contains","Capture file can be reopened later true or false answer true?",["true"])]},
{"title":"Wireshark 96","questions":[("contains","Packet numbering starts from what? (1)",["1"])]},
{"title":"Wireshark 97","questions":[("contains","DNS response includes answer section true or false answer true?",["true"])]},
{"title":"Wireshark 98","questions":[("contains","Filtering reduces analysis what? (noise)",["noise"])]},
{"title":"Wireshark 99","questions":[("contains","Traffic spikes may indicate what? (attack)",["attack"])]},
{"title":"Wireshark 100","questions":[("contains","Packet analysis is part of which security skill? (forensics)",["forensic"])]},

# =========================================
# TASK 3 — Linux Terminal Skills
# =========================================

# =========================================
# 100 Linux Terminal Skills Only Tasks
# =========================================


# -----------------------------
# Navigation 1–20
# -----------------------------

{"title":"Linux 1","questions":[("cmd","Print current directory",["pwd"])]},
{"title":"Linux 2","questions":[("cmd","List files in current directory",["ls"])]},
{"title":"Linux 3","questions":[("cmd","List all files including hidden",["ls","-a"])]},
{"title":"Linux 4","questions":[("cmd","List files with details",["ls","-l"])]},
{"title":"Linux 5","questions":[("cmd","Change directory to /etc",["cd","/etc"])]},
{"title":"Linux 6","questions":[("cmd","Go back one directory",["cd",".."])]},
{"title":"Linux 7","questions":[("cmd","Go to home directory quickly",["cd","~"])]},
{"title":"Linux 8","questions":[("cmd","Create directory named test",["mkdir","test"])]},
{"title":"Linux 9","questions":[("cmd","Remove directory named test",["rmdir","test"])]},
{"title":"Linux 10","questions":[("cmd","Create file file.txt",["touch","file.txt"])]},
{"title":"Linux 11","questions":[("cmd","Delete file file.txt",["rm","file.txt"])]},
{"title":"Linux 12","questions":[("cmd","Copy file a.txt to b.txt",["cp","a.txt","b.txt"])]},
{"title":"Linux 13","questions":[("cmd","Move file a.txt to folder dir",["mv","a.txt"])]},
{"title":"Linux 14","questions":[("cmd","Rename file a.txt to new.txt",["mv","a.txt","new.txt"])]},
{"title":"Linux 15","questions":[("cmd","Clear the terminal screen",["clear"])]},
{"title":"Linux 16","questions":[("cmd","Show manual for ls command",["man","ls"])]},
{"title":"Linux 17","questions":[("cmd","Show command history",["history"])]},
{"title":"Linux 18","questions":[("cmd","Repeat last command using bang syntax",["!!"])]},
{"title":"Linux 19","questions":[("cmd","Create nested directories a/b/c",["mkdir","-p"])]},
{"title":"Linux 20","questions":[("cmd","Remove directory recursively named a",["rm","-r","a"])]},

# -----------------------------
# File Viewing 21–40
# -----------------------------

{"title":"Linux 21","questions":[("cmd","Display file content file.txt",["cat","file.txt"])]},
{"title":"Linux 22","questions":[("cmd","View large file page by page",["less"])]},
{"title":"Linux 23","questions":[("cmd","Show first 10 lines of file.txt",["head","file.txt"])]},
{"title":"Linux 24","questions":[("cmd","Show last 10 lines of file.txt",["tail","file.txt"])]},
{"title":"Linux 25","questions":[("cmd","Follow live logs file.log",["tail","-f"])]},
{"title":"Linux 26","questions":[("cmd","Count lines in file.txt",["wc","-l"])]},
{"title":"Linux 27","questions":[("cmd","Search word error in file.txt",["grep","error"])]},
{"title":"Linux 28","questions":[("cmd","Case insensitive grep search",["grep","-i"])]},
{"title":"Linux 29","questions":[("cmd","Search recursively in folders",["grep","-r"])]},
{"title":"Linux 30","questions":[("cmd","Sort lines in file.txt",["sort"])]},
{"title":"Linux 31","questions":[("cmd","Remove duplicate lines",["uniq"])]},
{"title":"Linux 32","questions":[("cmd","Count words in file.txt",["wc"])]},
{"title":"Linux 33","questions":[("cmd","Show file type info",["file"])]},
{"title":"Linux 34","questions":[("cmd","Show disk usage of file",["du"])]},
{"title":"Linux 35","questions":[("cmd","Show free disk space",["df"])]},
{"title":"Linux 36","questions":[("cmd","Display environment variables",["env"])]},
{"title":"Linux 37","questions":[("cmd","Print text hello into terminal",["echo","hello"])]},
{"title":"Linux 38","questions":[("cmd","Redirect output to file",[">"])]},
{"title":"Linux 39","questions":[("cmd","Append output to file",[" >> "])]},
{"title":"Linux 40","questions":[("cmd","Pipe output from ls to grep",["|","grep"])]},

# -----------------------------
# Permissions 41–60
# -----------------------------

{"title":"Linux 41","questions":[("cmd","Change permission to 755 file.txt",["chmod","755"])]},
{"title":"Linux 42","questions":[("cmd","Add execute permission",["chmod","+x"])]},
{"title":"Linux 43","questions":[("cmd","Change owner of file",["chown"])]},
{"title":"Linux 44","questions":[("contains","Permission r means what?",["read"])]},
{"title":"Linux 45","questions":[("contains","Permission w means what?",["write"])]},
{"title":"Linux 46","questions":[("contains","Permission x means what?",["execute"])]},
{"title":"Linux 47","questions":[("contains","chmod 777 gives full access true or false answer true?",["true"])]},
{"title":"Linux 48","questions":[("cmd","View file permissions long listing",["ls","-l"])]},
{"title":"Linux 49","questions":[("cmd","Change group ownership",["chgrp"])]},
{"title":"Linux 50","questions":[("cmd","Make file read only",["chmod","444"])]},
{"title":"Linux 51","questions":[("cmd","Recursively change permission folder",["chmod","-r"])]},
{"title":"Linux 52","questions":[("contains","Root user id number?",["0"])]},
{"title":"Linux 53","questions":[("cmd","Switch user to root",["sudo"])]},
{"title":"Linux 54","questions":[("cmd","Run command as root",["sudo"])]},
{"title":"Linux 55","questions":[("cmd","Check current user",["whoami"])]},
{"title":"Linux 56","questions":[("cmd","List logged in users",["who"])]},
{"title":"Linux 57","questions":[("cmd","Show groups of current user",["groups"])]},
{"title":"Linux 58","questions":[("cmd","Create new user testuser",["useradd"])]},
{"title":"Linux 59","questions":[("cmd","Delete user testuser",["userdel"])]},
{"title":"Linux 60","questions":[("cmd","Change password for user",["passwd"])]},

# -----------------------------
# Processes 61–80
# -----------------------------

{"title":"Linux 61","questions":[("cmd","List running processes",["ps"])]},
{"title":"Linux 62","questions":[("cmd","Show all processes detailed",["ps","aux"])]},
{"title":"Linux 63","questions":[("cmd","Interactive process viewer",["top"])]},
{"title":"Linux 64","questions":[("cmd","Kill process with PID 1234",["kill","1234"])]},
{"title":"Linux 65","questions":[("cmd","Force kill process",["kill","-9"])]},
{"title":"Linux 66","questions":[("cmd","Run process in background",["&"])]},
{"title":"Linux 67","questions":[("cmd","Bring job to foreground",["fg"])]},
{"title":"Linux 68","questions":[("cmd","List background jobs",["jobs"])]},
{"title":"Linux 69","questions":[("cmd","Find process by name",["pgrep"])]},
{"title":"Linux 70","questions":[("cmd","Show memory usage",["free"])]},
{"title":"Linux 71","questions":[("cmd","Show system uptime",["uptime"])]},
{"title":"Linux 72","questions":[("cmd","Show CPU info",["lscpu"])]},
{"title":"Linux 73","questions":[("cmd","Show memory info",["free","-h"])]},
{"title":"Linux 74","questions":[("cmd","Show disk partitions",["lsblk"])]},
{"title":"Linux 75","questions":[("cmd","Mount disk command begins with?",["mount"])]},
{"title":"Linux 76","questions":[("cmd","Unmount disk command begins with?",["umount"])]},
{"title":"Linux 77","questions":[("cmd","Show open files of process",["lsof"])]},
{"title":"Linux 78","questions":[("cmd","Check network connections",["netstat"])]},
{"title":"Linux 79","questions":[("cmd","Modern replacement for netstat",["ss"])]},
{"title":"Linux 80","questions":[("cmd","Show running services",["systemctl"])]},

# -----------------------------
# Packages & Advanced 81–100
# -----------------------------

{"title":"Linux 81","questions":[("cmd","Update apt packages",["apt","update"])]},
{"title":"Linux 82","questions":[("cmd","Upgrade packages",["apt","upgrade"])]},
{"title":"Linux 83","questions":[("cmd","Install nmap",["apt","install","nmap"])]},
{"title":"Linux 84","questions":[("cmd","Remove package nmap",["apt","remove","nmap"])]},
{"title":"Linux 85","questions":[("cmd","Search package name",["apt","search"])]},
{"title":"Linux 86","questions":[("cmd","Show current date",["date"])]},
{"title":"Linux 87","questions":[("cmd","Download file with wget",["wget"])]},
{"title":"Linux 88","questions":[("cmd","Download file with curl",["curl"])]},
{"title":"Linux 89","questions":[("cmd","Archive folder using tar",["tar"])]},
{"title":"Linux 90","questions":[("cmd","Extract tar file",["tar","-x"])]},
{"title":"Linux 91","questions":[("cmd","Compress file with gzip",["gzip"])]},
{"title":"Linux 92","questions":[("cmd","Uncompress gzip file",["gunzip"])]},
{"title":"Linux 93","questions":[("cmd","Create symbolic link",["ln","-s"])]},
{"title":"Linux 94","questions":[("cmd","Show calendar",["cal"])]},
{"title":"Linux 95","questions":[("cmd","Find file named test.txt",["find",".","-name"])]},
{"title":"Linux 96","questions":[("cmd","Check command location",["which"])]},
{"title":"Linux 97","questions":[("cmd","Edit file using nano",["nano"])]},
{"title":"Linux 98","questions":[("cmd","Show last commands history number 10",["history"])]},
{"title":"Linux 99","questions":[("contains","Bash shell config file name usually contains .bash what?",["rc"])]},
{"title":"Linux 100","questions":[("contains","Terminal commands improve which skill? (productivity)",["productivity"])]},

# =========================================
# TASK 4 — Nmap Scanning
# =========================================

# =========================================
# 100 Nmap Only Tasks
# =========================================

# -----------------------------
# Basics 1–20
# -----------------------------

{"title":"Nmap 1","questions":[("cmd","Basic scan of 192.168.1.1",["nmap","192.168.1.1"])]},
{"title":"Nmap 2","questions":[("contains","Nmap is mainly used for what? (scanning/printing)",["scan"])]},
{"title":"Nmap 3","questions":[("cmd","Scan localhost",["nmap","127.0.0.1"])]},
{"title":"Nmap 4","questions":[("cmd","Scan multiple targets 192.168.1.1 192.168.1.2",["nmap","192.168.1.1","192.168.1.2"])]},
{"title":"Nmap 5","questions":[("cmd","Scan entire subnet 192.168.1.0/24",["nmap","192.168.1.0/24"])]},
{"title":"Nmap 6","questions":[("contains","Default scan type is TCP what scan? (syn)",["syn"])]},
{"title":"Nmap 7","questions":[("cmd","Verbose scan flag",["-v"])]},
{"title":"Nmap 8","questions":[("cmd","Very verbose scan flag",["-vv"])]},
{"title":"Nmap 9","questions":[("cmd","Scan using IPv6 flag",["-6"])]},
{"title":"Nmap 10","questions":[("contains","Port scanning helps find open what? (ports)",["port"])]},
{"title":"Nmap 11","questions":[("cmd","Disable DNS resolution",["-n"])]},
{"title":"Nmap 12","questions":[("cmd","Enable reverse DNS resolution",["-r"])]},
{"title":"Nmap 13","questions":[("cmd","Scan from file targets.txt",["-iL","targets.txt"])]},
{"title":"Nmap 14","questions":[("cmd","Exclude host 192.168.1.5",["--exclude","192.168.1.5"])]},
{"title":"Nmap 15","questions":[("contains","Open port means service is what? (listening)",["listen"])]},
{"title":"Nmap 16","questions":[("contains","Closed port means no service true or false answer true?",["true"])]},
{"title":"Nmap 17","questions":[("contains","Filtered port often caused by what device? (firewall)",["firewall"])]},
{"title":"Nmap 18","questions":[("cmd","Scan only host discovery no port scan",["-sn"])]},
{"title":"Nmap 19","questions":[("contains","Host discovery used to check if host is what? (alive)",["alive"])]},
{"title":"Nmap 20","questions":[("cmd","Force scan without ping",["-Pn"])]},

# -----------------------------
# Port Scanning 21–40
# -----------------------------

{"title":"Nmap 21","questions":[("cmd","Scan specific port 80",["-p","80"])]},
{"title":"Nmap 22","questions":[("cmd","Scan ports 22,80,443",["-p","22,80,443"])]},
{"title":"Nmap 23","questions":[("cmd","Scan port range 1-1000",["-p","1-1000"])]},
{"title":"Nmap 24","questions":[("cmd","Scan all ports",["-p-"])]},
{"title":"Nmap 25","questions":[("cmd","Fast scan top ports only",["-F"])]},
{"title":"Nmap 26","questions":[("cmd","Show only open ports",["--open"])]},
{"title":"Nmap 27","questions":[("contains","Port 22 usually runs which service?",["ssh"])]},
{"title":"Nmap 28","questions":[("contains","Port 80 usually runs which service?",["http"])]},
{"title":"Nmap 29","questions":[("contains","Port 443 usually runs which service?",["https"])]},
{"title":"Nmap 30","questions":[("contains","Port 21 usually runs which service?",["ftp"])]},
{"title":"Nmap 31","questions":[("cmd","UDP scan flag",["-sU"])]},
{"title":"Nmap 32","questions":[("cmd","TCP connect scan flag",["-sT"])]},
{"title":"Nmap 33","questions":[("cmd","SYN scan flag",["-sS"])]},
{"title":"Nmap 34","questions":[("cmd","FIN scan flag",["-sF"])]},
{"title":"Nmap 35","questions":[("cmd","NULL scan flag",["-sN"])]},
{"title":"Nmap 36","questions":[("cmd","XMAS scan flag",["-sX"])]},
{"title":"Nmap 37","questions":[("contains","UDP scan slower than TCP true or false answer true?",["true"])]},
{"title":"Nmap 38","questions":[("cmd","ACK scan flag",["-sA"])]},
{"title":"Nmap 39","questions":[("cmd","Window scan flag",["-sW"])]},
{"title":"Nmap 40","questions":[("cmd","Maimon scan flag",["-sM"])]},

# -----------------------------
# Detection 41–60
# -----------------------------

{"title":"Nmap 41","questions":[("cmd","Service version detection flag",["-sV"])]},
{"title":"Nmap 42","questions":[("cmd","OS detection flag",["-O"])]},
{"title":"Nmap 43","questions":[("cmd","Aggressive scan combining features",["-A"])]},
{"title":"Nmap 44","questions":[("contains","Version detection reveals service what? (version)",["version"])]},
{"title":"Nmap 45","questions":[("contains","OS detection guesses operating what? (system)",["system"])]},
{"title":"Nmap 46","questions":[("cmd","Enable script scanning",["-sC"])]},
{"title":"Nmap 47","questions":[("cmd","Run default scripts",["--script","default"])]},
{"title":"Nmap 48","questions":[("cmd","Run vuln scripts category",["--script","vuln"])]},
{"title":"Nmap 49","questions":[("cmd","Run http scripts category",["--script","http"])]},
{"title":"Nmap 50","questions":[("contains","NSE stands for Nmap what Engine? (scripting)",["script"])]},
{"title":"Nmap 51","questions":[("cmd","Run specific script smb-vuln",["--script","smb"])]},
{"title":"Nmap 52","questions":[("cmd","Set script arguments flag",["--script-args"])]},
{"title":"Nmap 53","questions":[("contains","Scripts automate vulnerability what? (detection)",["detect"])]},
{"title":"Nmap 54","questions":[("cmd","Enable traceroute",["--traceroute"])]},
{"title":"Nmap 55","questions":[("cmd","Set max retries option",["--max-retries"])]},
{"title":"Nmap 56","questions":[("cmd","Set scan delay option",["--scan-delay"])]},
{"title":"Nmap 57","questions":[("cmd","Set host timeout option",["--host-timeout"])]},
{"title":"Nmap 58","questions":[("contains","Higher intensity increases speed true or false answer true?",["true"])]},
{"title":"Nmap 59","questions":[("cmd","Timing template T4",["-T4"])]},
{"title":"Nmap 60","questions":[("cmd","Slow timing template T1",["-T1"])]},

# -----------------------------
# Output 61–80
# -----------------------------

{"title":"Nmap 61","questions":[("cmd","Save normal output scan.txt",["-oN","scan.txt"])]},
{"title":"Nmap 62","questions":[("cmd","Save XML output scan.xml",["-oX","scan.xml"])]},
{"title":"Nmap 63","questions":[("cmd","Save grepable output scan.gnmap",["-oG","scan.gnmap"])]},
{"title":"Nmap 64","questions":[("cmd","Save all formats using -oA scan",["-oA","scan"])]},
{"title":"Nmap 65","questions":[("contains","XML output useful for automation true or false answer true?",["true"])]},
{"title":"Nmap 66","questions":[("cmd","Append output to file flag",["--append-output"])]},
{"title":"Nmap 67","questions":[("cmd","Increase verbosity debug level",["-d"])]},
{"title":"Nmap 68","questions":[("cmd","Packet trace flag",["--packet-trace"])]},
{"title":"Nmap 69","questions":[("cmd","Reason for port state flag",["--reason"])]},
{"title":"Nmap 70","questions":[("cmd","Show open only with reason",["--open","--reason"])]},
{"title":"Nmap 71","questions":[("contains","Output shows latency information true or false answer true?",["true"])]},
{"title":"Nmap 72","questions":[("cmd","Save output to directory reports/scan.txt",["reports"])]},
{"title":"Nmap 73","questions":[("contains","Output helps reporting and what? (documentation)",["doc"])]},
{"title":"Nmap 74","questions":[("cmd","Show stats every 5 seconds",["--stats-every"])]},
{"title":"Nmap 75","questions":[("cmd","Resume interrupted scan file",["--resume"])]},
{"title":"Nmap 76","questions":[("contains","Logs useful for pentest what? (report)",["report"])]},
{"title":"Nmap 77","questions":[("contains","Grepable output used with which tool? (grep)",["grep"])]},
{"title":"Nmap 78","questions":[("cmd","Disable interactive output",["--noninteractive"])]},
{"title":"Nmap 79","questions":[("contains","Saving output avoids losing what? (results)",["result"])]},
{"title":"Nmap 80","questions":[("contains","Reports must include discovered what? (ports)",["port"])]},

# -----------------------------
# Evasion & Advanced 81–100
# -----------------------------

{"title":"Nmap 81","questions":[("cmd","Fragment packets flag",["-f"])]},
{"title":"Nmap 82","questions":[("cmd","Use decoy scan option",["-D"])]},
{"title":"Nmap 83","questions":[("cmd","Spoof source port 53",["--source-port","53"])]},
{"title":"Nmap 84","questions":[("cmd","Randomize host order flag",["--randomize-hosts"])]},
{"title":"Nmap 85","questions":[("cmd","Spoof MAC address option",["--spoof-mac"])]},
{"title":"Nmap 86","questions":[("cmd","Set MTU size option",["--mtu"])]},
{"title":"Nmap 87","questions":[("contains","Fragmentation helps bypass what? (firewall)",["firewall"])]},
{"title":"Nmap 88","questions":[("contains","Decoys hide attacker what? (identity)",["identity"])]},
{"title":"Nmap 89","questions":[("contains","Stealth scan reduces detection true or false answer true?",["true"])]},
{"title":"Nmap 90","questions":[("cmd","Scan using proxy chain option",["--proxies"])]},
{"title":"Nmap 91","questions":[("contains","Idle scan uses zombie what? (host)",["host"])]},
{"title":"Nmap 92","questions":[("cmd","Idle scan flag",["-sI"])]},
{"title":"Nmap 93","questions":[("contains","Evasion techniques help bypass which system? (ids)",["ids"])]},
{"title":"Nmap 94","questions":[("contains","Firewall detection often shows filtered state true or false answer true?",["true"])]},
{"title":"Nmap 95","questions":[("cmd","Set min rate packets per second",["--min-rate"])]},
{"title":"Nmap 96","questions":[("cmd","Set max rate packets per second",["--max-rate"])]},
{"title":"Nmap 97","questions":[("contains","Aggressive scanning may trigger what? (alarm)",["alarm"])]},
{"title":"Nmap 98","questions":[("contains","Legal permission required before scanning true or false answer true?",["true"])]},
{"title":"Nmap 99","questions":[("contains","Nmap results help find vulnerabilities yes or no answer yes?",["yes"])]},
{"title":"Nmap 100","questions":[("contains","Nmap is essential tool for which role? (pentester)",["pentest"])]},


# =========================================
# TASK 5 — Web Security (OWASP)
# =========================================

# =========================================
# 100 Web Security (OWASP) Only Tasks
# =========================================

# -----------------------------
# SQL Injection 1–20
# -----------------------------

{"title":"Web 1","questions":[("contains","SQL Injection targets which component? (database/server)",["database"])]},
{"title":"Web 2","questions":[("text","SQL Injection short name?","sqli")]},
{"title":"Web 3","questions":[("contains","Character often used to break queries? (quote)",["'"])]},
{"title":"Web 4","questions":[("cmd","Type payload to bypass login with OR 1=1",["or","1=1"])]},
{"title":"Web 5","questions":[("contains","Union keyword used to combine what? (queries)",["union"])]},
{"title":"Web 6","questions":[("cmd","Basic union injection payload",["union","select"])]},
{"title":"Web 7","questions":[("contains","Error based injection relies on database what? (errors)",["error"])]},
{"title":"Web 8","questions":[("contains","Blind SQLi gives true/false responses yes or no answer yes?",["yes"])]},
{"title":"Web 9","questions":[("contains","Time based injection uses sleep or what? (delay)",["delay","sleep"])]},
{"title":"Web 10","questions":[("cmd","Type SQL comment syntax",["--"])]},
{"title":"Web 11","questions":[("contains","Prepared statements prevent what attack? (sqli)",["sqli"])]},
{"title":"Web 12","questions":[("contains","Parameterized queries improve what? (security)",["secure"])]},
{"title":"Web 13","questions":[("contains","Input validation reduces injection risk true or false answer true?",["true"])]},
{"title":"Web 14","questions":[("cmd","Payload to test single quote error",["'"])]},
{"title":"Web 15","questions":[("contains","Information schema reveals what? (tables)",["table"])]},
{"title":"Web 16","questions":[("cmd","Type order by payload example",["order","by"])]},
{"title":"Web 17","questions":[("contains","Stacked queries use semicolon true or false answer true?",["true"])]},
{"title":"Web 18","questions":[("contains","SQLi may allow data what? (dump)",["dump"])]},
{"title":"Web 19","questions":[("contains","Least privilege database user reduces risk true or false answer true?",["true"])]},
{"title":"Web 20","questions":[("contains","SQLi is part of OWASP Top 10 yes or no answer yes?",["yes"])]},

# -----------------------------
# XSS 21–40
# -----------------------------

{"title":"Web 21","questions":[("text","XSS stands for?","cross site scripting")]},
{"title":"Web 22","questions":[("contains","XSS executes which language? (javascript)",["script","javascript"])]},
{"title":"Web 23","questions":[("cmd","Basic alert payload",["<script>","alert"])]},
{"title":"Web 24","questions":[("contains","Reflected XSS returned immediately true or false answer true?",["true"])]},
{"title":"Web 25","questions":[("contains","Stored XSS saved in what? (database)",["database"])]},
{"title":"Web 26","questions":[("contains","DOM based XSS happens in browser true or false answer true?",["true"])]},
{"title":"Web 27","questions":[("cmd","Image onerror payload",["onerror"])]},
{"title":"Web 28","questions":[("contains","Cookie theft possible with which function? (document.cookie)",["cookie"])]},
{"title":"Web 29","questions":[("contains","Output encoding prevents what attack? (xss)",["xss"])]},
{"title":"Web 30","questions":[("contains","CSP stands for Content Security what? (policy)",["policy"])]},
{"title":"Web 31","questions":[("cmd","Type svg payload tag",["<svg"])]},
{"title":"Web 32","questions":[("contains","HttpOnly cookie reduces XSS impact true or false answer true?",["true"])]},
{"title":"Web 33","questions":[("contains","Input sanitization removes malicious what? (script)",["script"])]},
{"title":"Web 34","questions":[("cmd","Type iframe injection example",["<iframe"])]},
{"title":"Web 35","questions":[("contains","Stored XSS more dangerous than reflected true or false answer true?",["true"])]},
{"title":"Web 36","questions":[("contains","Escaping HTML characters prevents XSS true or false answer true?",["true"])]},
{"title":"Web 37","questions":[("contains","XSS can hijack user what? (session)",["session"])]},
{"title":"Web 38","questions":[("cmd","Basic prompt payload",["prompt"])]},
{"title":"Web 39","questions":[("contains","Client side attack true or false answer true?",["true"])]},
{"title":"Web 40","questions":[("contains","XSS belongs to injection category yes or no answer yes?",["yes"])]},

# -----------------------------
# Auth & Sessions 41–60
# -----------------------------

{"title":"Web 41","questions":[("contains","Weak password leads to what risk? (bruteforce)",["brute"])]},
{"title":"Web 42","questions":[("contains","Session ID should be what? (random)",["random"])]},
{"title":"Web 43","questions":[("contains","Session fixation attacks reuse what? (session)",["session"])]},
{"title":"Web 44","questions":[("contains","HTTPS protects credentials true or false answer true?",["true"])]},
{"title":"Web 45","questions":[("contains","Login without rate limiting allows what attack? (bruteforce)",["brute"])]},
{"title":"Web 46","questions":[("contains","2FA stands for two factor what? (authentication)",["auth"])]},
{"title":"Web 47","questions":[("contains","Default credentials create vulnerability true or false answer true?",["true"])]},
{"title":"Web 48","questions":[("contains","Cookie flag for secure transmission? (secure)",["secure"])]},
{"title":"Web 49","questions":[("contains","Logout should invalidate what? (session)",["session"])]},
{"title":"Web 50","questions":[("contains","JWT stands for JSON Web what? (token)",["token"])]},
{"title":"Web 51","questions":[("contains","Strong passwords include numbers yes or no answer yes?",["yes"])]},
{"title":"Web 52","questions":[("contains","Credential stuffing uses leaked what? (passwords)",["password"])]},
{"title":"Web 53","questions":[("contains","CAPTCHA reduces automation true or false answer true?",["true"])]},
{"title":"Web 54","questions":[("contains","Session timeout improves what? (security)",["secure"])]},
{"title":"Web 55","questions":[("contains","Hash passwords before storing true or false answer true?",["true"])]},
{"title":"Web 56","questions":[("contains","Use bcrypt or what? (argon)",["argon","bcrypt"])]},
{"title":"Web 57","questions":[("contains","MFA reduces account takeover true or false answer true?",["true"])]},
{"title":"Web 58","questions":[("contains","Account lockout prevents what? (bruteforce)",["brute"])]},
{"title":"Web 59","questions":[("contains","Reset tokens must expire true or false answer true?",["true"])]},
{"title":"Web 60","questions":[("contains","Authentication failures should be logged true or false answer true?",["true"])]},

# -----------------------------
# File & Path Issues 61–80
# -----------------------------

{"title":"Web 61","questions":[("contains","Directory traversal uses ../ pattern true or false answer true?",["../"])]},
{"title":"Web 62","questions":[("cmd","Type traversal payload example",["../"])]},
{"title":"Web 63","questions":[("contains","File upload without validation risky true or false answer true?",["true"])]},
{"title":"Web 64","questions":[("contains","Uploading php shell leads to what? (rce)",["rce","shell"])]},
{"title":"Web 65","questions":[("contains","Whitelist safer than blacklist true or false answer true?",["true"])]},
{"title":"Web 66","questions":[("contains","Check MIME type for upload security true or false answer true?",["true"])]},
{"title":"Web 67","questions":[("contains","Limit file size reduces what? (dos)",["dos"])]},
{"title":"Web 68","questions":[("contains","Store uploads outside web root true or false answer true?",["true"])]},
{"title":"Web 69","questions":[("contains","LFI stands for Local File what? (inclusion)",["include"])]},
{"title":"Web 70","questions":[("contains","RFI stands for Remote File what? (inclusion)",["include"])]},
{"title":"Web 71","questions":[("contains","Path traversal exposes sensitive what? (files)",["file"])]},
{"title":"Web 72","questions":[("contains","Config files may contain what? (secrets)",["secret"])]},
{"title":"Web 73","questions":[("contains","Disable execution in upload directory true or false answer true?",["true"])]},
{"title":"Web 74","questions":[("contains","Check file extension only unsafe true or false answer true?",["true"])]},
{"title":"Web 75","questions":[("contains","Rename uploaded files randomly true or false answer true?",["true"])]},
{"title":"Web 76","questions":[("contains","Server side validation required true or false answer true?",["true"])]},
{"title":"Web 77","questions":[("contains","Download endpoint may allow traversal true or false answer true?",["true"])]},
{"title":"Web 78","questions":[("contains","Access control prevents unauthorized file read true or false answer true?",["true"])]},
{"title":"Web 79","questions":[("contains","File upload vulnerability part of OWASP yes or no answer yes?",["yes"])]},
{"title":"Web 80","questions":[("contains","Never trust user what? (input)",["input"])]},

# -----------------------------
# Misc OWASP 81–100
# -----------------------------

{"title":"Web 81","questions":[("contains","CSRF stands for Cross Site what Forgery? (request)",["request"])]},
{"title":"Web 82","questions":[("contains","CSRF uses victim browser true or false answer true?",["true"])]},
{"title":"Web 83","questions":[("contains","CSRF token prevents attack true or false answer true?",["true"])]},
{"title":"Web 84","questions":[("contains","SameSite cookie reduces CSRF true or false answer true?",["true"])]},
{"title":"Web 85","questions":[("contains","Clickjacking uses iframe true or false answer true?",["true"])]},
{"title":"Web 86","questions":[("contains","X-Frame-Options prevents clickjacking true or false answer true?",["true"])]},
{"title":"Web 87","questions":[("contains","Sensitive data must use HTTPS true or false answer true?",["true"])]},
{"title":"Web 88","questions":[("contains","Security misconfiguration leads to exposure true or false answer true?",["true"])]},
{"title":"Web 89","questions":[("contains","Disable directory listing improves security true or false answer true?",["true"])]},
{"title":"Web 90","questions":[("contains","Outdated software increases risk true or false answer true?",["true"])]},
{"title":"Web 91","questions":[("contains","Backup files may expose what? (data)",["data"])]},
{"title":"Web 92","questions":[("contains","IDOR exposes unauthorized what? (access)",["access"])]},
{"title":"Web 93","questions":[("contains","Broken access control is top OWASP risk true or false answer true?",["true"])]},
{"title":"Web 94","questions":[("contains","Rate limiting prevents what? (abuse)",["abuse"])]},
{"title":"Web 95","questions":[("contains","Logging helps incident what? (response)",["response"])]},
{"title":"Web 96","questions":[("contains","Security headers improve what? (protection)",["protect"])]},
{"title":"Web 97","questions":[("contains","HTTPS uses which protocol? (tls)",["tls"])]},
{"title":"Web 98","questions":[("contains","Data should be encrypted at what? (rest)",["rest"])]},
{"title":"Web 99","questions":[("contains","Pentesting finds vulnerabilities yes or no answer yes?",["yes"])]},
{"title":"Web 100","questions":[("contains","OWASP provides security what? (guidelines)",["guide"])]},


# =========================================
# TASK 6 — Security Tools
# =========================================

# =========================================
# 100 Security Tools Only Tasks
# =========================================

# -----------------------------
# Burp Suite 1–20
# -----------------------------

{"title":"Tool 1","questions":[("contains","Burp is mainly used to intercept what? (requests/packets)",["request"])]},
{"title":"Tool 2","questions":[("contains","Default Burp proxy port? (8080)",["8080"])]},
{"title":"Tool 3","questions":[("contains","Browser must configure what to use Burp? (proxy)",["proxy"])]},
{"title":"Tool 4","questions":[("contains","Repeater used to resend what? (requests)",["request"])]},
{"title":"Tool 5","questions":[("contains","Intruder used for brute what? (force)",["brute"])]},
{"title":"Tool 6","questions":[("contains","Scanner finds what? (vulnerabilities)",["vulner"])]},
{"title":"Tool 7","questions":[("cmd","Type Burp proxy address",["127.0.0.1"])]},
{"title":"Tool 8","questions":[("contains","HTTP history shows all what? (traffic)",["traffic"])]},
{"title":"Tool 9","questions":[("contains","Decoder used for base64 what? (decode)",["decode"])]},
{"title":"Tool 10","questions":[("contains","Comparer used to compare what? (responses)",["response"])]},
{"title":"Tool 11","questions":[("contains","Target tab maps site what? (structure)",["structure"])]},
{"title":"Tool 12","questions":[("contains","Intercept must be on or off to capture? (on)",["on"])]},
{"title":"Tool 13","questions":[("contains","Modify headers using which tab? (repeater)",["repeater"])]},
{"title":"Tool 14","questions":[("contains","Session handling handles what? (cookies)",["cookie"])]},
{"title":"Tool 15","questions":[("contains","Proxy certificate needed for HTTPS true or false answer true?",["true"])]},
{"title":"Tool 16","questions":[("contains","Intruder attack types include sniper true or false answer true?",["true"])]},
{"title":"Tool 17","questions":[("contains","Payload positions marked by which symbol? (§)",["§"])]},
{"title":"Tool 18","questions":[("contains","Burp used mainly for web testing true or false answer true?",["true"])]},
{"title":"Tool 19","questions":[("contains","Repeater helps manual testing true or false answer true?",["true"])]},
{"title":"Tool 20","questions":[("contains","Burp belongs to which category? (proxy)",["proxy"])]},

# -----------------------------
# Metasploit 21–40
# -----------------------------

{"title":"Tool 21","questions":[("cmd","Start metasploit console",["msfconsole"])]},
{"title":"Tool 22","questions":[("cmd","Search exploit smb",["search","smb"])]},
{"title":"Tool 23","questions":[("cmd","Select module command",["use"])]},
{"title":"Tool 24","questions":[("cmd","Show options command",["show","options"])]},
{"title":"Tool 25","questions":[("cmd","Set target host command",["set","rhost"])]},
{"title":"Tool 26","questions":[("cmd","Set local host command",["set","lhost"])]},
{"title":"Tool 27","questions":[("cmd","Run exploit command",["exploit"])]},
{"title":"Tool 28","questions":[("cmd","Alternative run command",["run"])]},
{"title":"Tool 29","questions":[("contains","Auxiliary modules used for scanning true or false answer true?",["true"])]},
{"title":"Tool 30","questions":[("contains","Payload gives shell access true or false answer true?",["true"])]},
{"title":"Tool 31","questions":[("contains","Meterpreter is what type of shell? (advanced)",["meter"])]},
{"title":"Tool 32","questions":[("cmd","Background current session command",["background"])]},
{"title":"Tool 33","questions":[("cmd","List sessions command",["sessions"])]},
{"title":"Tool 34","questions":[("cmd","Interact with session 1",["-i","1"])]},
{"title":"Tool 35","questions":[("contains","Exploit modules target vulnerabilities true or false answer true?",["true"])]},
{"title":"Tool 36","questions":[("contains","Post modules run after exploitation true or false answer true?",["true"])]},
{"title":"Tool 37","questions":[("cmd","Show payloads command",["show","payloads"])]},
{"title":"Tool 38","questions":[("cmd","Set payload command",["set","payload"])]},
{"title":"Tool 39","questions":[("contains","Database stores scan results true or false answer true?",["true"])]},
{"title":"Tool 40","questions":[("contains","Metasploit mainly used for exploitation true or false answer true?",["true"])]},

# -----------------------------
# Hydra 41–50
# -----------------------------

{"title":"Tool 41","questions":[("contains","Hydra used for what attack? (bruteforce)",["brute"])]},
{"title":"Tool 42","questions":[("cmd","Basic hydra ssh attack syntax includes service name ssh",["ssh"])]},
{"title":"Tool 43","questions":[("cmd","Username flag for hydra",["-l"])]},
{"title":"Tool 44","questions":[("cmd","Password list flag",["-P"])]},
{"title":"Tool 45","questions":[("cmd","Username list flag",["-L"])]},
{"title":"Tool 46","questions":[("cmd","Verbose output flag hydra",["-v"])]},
{"title":"Tool 47","questions":[("contains","Hydra supports ftp true or false answer true?",["true"])]},
{"title":"Tool 48","questions":[("contains","Hydra supports http true or false answer true?",["true"])]},
{"title":"Tool 49","questions":[("contains","Only use brute force on authorized targets true or false answer true?",["true"])]},
{"title":"Tool 50","questions":[("contains","Dictionary attack uses wordlist true or false answer true?",["true"])]},

# -----------------------------
# Gobuster / ffuf 51–60
# -----------------------------

{"title":"Tool 51","questions":[("contains","Gobuster used for directory what? (enumeration)",["enum"])]},
{"title":"Tool 52","questions":[("cmd","Gobuster directory mode keyword",["dir"])]},
{"title":"Tool 53","questions":[("cmd","URL flag for gobuster",["-u"])]},
{"title":"Tool 54","questions":[("cmd","Wordlist flag gobuster",["-w"])]},
{"title":"Tool 55","questions":[("contains","Find hidden directories true or false answer true?",["true"])]},
{"title":"Tool 56","questions":[("contains","ffuf similar to gobuster true or false answer true?",["true"])]},
{"title":"Tool 57","questions":[("cmd","ffuf wordlist flag",["-w"])]},
{"title":"Tool 58","questions":[("cmd","ffuf URL keyword placeholder FUZZ",["FUZZ"])]},
{"title":"Tool 59","questions":[("contains","Enumeration finds hidden endpoints true or false answer true?",["true"])]},
{"title":"Tool 60","questions":[("contains","Wordlists improve discovery true or false answer true?",["true"])]},

# -----------------------------
# Nikto / SQLMap 61–75
# -----------------------------

{"title":"Tool 61","questions":[("contains","Nikto used for web what scan? (vulnerability)",["vulner"])]},
{"title":"Tool 62","questions":[("cmd","Basic nikto syntax includes -h flag",["-h"])]},
{"title":"Tool 63","questions":[("contains","Nikto checks outdated software true or false answer true?",["true"])]},
{"title":"Tool 64","questions":[("contains","SQLMap automates SQL injection true or false answer true?",["true"])]},
{"title":"Tool 65","questions":[("cmd","Basic sqlmap url flag",["-u"])]},
{"title":"Tool 66","questions":[("cmd","Dump database flag sqlmap",["--dump"])]},
{"title":"Tool 67","questions":[("cmd","List databases flag sqlmap",["--dbs"])]},
{"title":"Tool 68","questions":[("cmd","List tables flag sqlmap",["--tables"])]},
{"title":"Tool 69","questions":[("contains","SQLMap reduces manual effort true or false answer true?",["true"])]},
{"title":"Tool 70","questions":[("contains","Automated exploitation must be authorized true or false answer true?",["true"])]},
{"title":"Tool 71","questions":[("cmd","Set risk level flag sqlmap",["--risk"])]},
{"title":"Tool 72","questions":[("cmd","Set level flag sqlmap",["--level"])]},
{"title":"Tool 73","questions":[("contains","SQLMap detects injection type automatically true or false answer true?",["true"])]},
{"title":"Tool 74","questions":[("contains","Nikto generates report true or false answer true?",["true"])]},
{"title":"Tool 75","questions":[("contains","Both tools used in web testing true or false answer true?",["true"])]},

# -----------------------------
# Netcat / Hash / Misc 76–100
# -----------------------------

{"title":"Tool 76","questions":[("contains","Netcat called what knife? (swiss)",["swiss"])]},
{"title":"Tool 77","questions":[("cmd","Start listener port 4444",["-l","4444"])]},
{"title":"Tool 78","questions":[("cmd","Verbose flag netcat",["-v"])]},
{"title":"Tool 79","questions":[("contains","Netcat can transfer files true or false answer true?",["true"])]},
{"title":"Tool 80","questions":[("contains","Used for reverse shells true or false answer true?",["true"])]},
{"title":"Tool 81","questions":[("contains","John the Ripper cracks what? (hashes)",["hash"])]},
{"title":"Tool 82","questions":[("cmd","Run john on hash.txt",["john"])]},
{"title":"Tool 83","questions":[("contains","Hashcat uses GPU true or false answer true?",["true"])]},
{"title":"Tool 84","questions":[("contains","Wordlist attacks common for hashes true or false answer true?",["true"])]},
{"title":"Tool 85","questions":[("contains","Rainbow tables used for cracking true or false answer true?",["true"])]},
{"title":"Tool 86","questions":[("contains","tcpdump captures what? (packets)",["packet"])]},
{"title":"Tool 87","questions":[("cmd","Basic tcpdump interface flag",["-i"])]},
{"title":"Tool 88","questions":[("contains","OpenVAS used for vulnerability what? (scanning)",["scan"])]},
{"title":"Tool 89","questions":[("contains","Nessus similar to OpenVAS true or false answer true?",["true"])]},
{"title":"Tool 90","questions":[("contains","Vulnerability scanners find misconfigurations true or false answer true?",["true"])]},
{"title":"Tool 91","questions":[("contains","whois provides domain info true or false answer true?",["true"])]},
{"title":"Tool 92","questions":[("contains","theHarvester used for OSINT true or false answer true?",["true"])]},
{"title":"Tool 93","questions":[("contains","sublist3r finds subdomains true or false answer true?",["true"])]},
{"title":"Tool 94","questions":[("contains","amass used for recon true or false answer true?",["true"])]},
{"title":"Tool 95","questions":[("contains","Recon phase comes before exploitation true or false answer true?",["true"])]},
{"title":"Tool 96","questions":[("contains","Scanning without permission illegal true or false answer true?",["true"])]},
{"title":"Tool 97","questions":[("contains","Reports should document findings true or false answer true?",["true"])]},
{"title":"Tool 98","questions":[("contains","Tools assist but knowledge more important true or false answer true?",["true"])]},
{"title":"Tool 99","questions":[("contains","Security testing must follow ethics true or false answer true?",["true"])]},
{"title":"Tool 100","questions":[("contains","Security tools help identify vulnerabilities yes or no answer yes?",["yes"])]},



# =========================================
# TASK 7 — Python Automation
# =========================================

# =========================================
# 50 Python Automation Only Tasks
# =========================================

# -----------------------------
# Basics 1–10
# -----------------------------

{"title":"Python 1","questions":[("text","Keyword to define a function in python?","def")]},
{"title":"Python 2","questions":[("text","Function used to print output?","print")]},
{"title":"Python 3","questions":[("text","Data type for true or false values?","bool")]},
{"title":"Python 4","questions":[("contains","Extension of python files? (.py)",[".py"])]},
{"title":"Python 5","questions":[("text","Loop keyword to iterate list?","for")]},
{"title":"Python 6","questions":[("text","Conditional keyword?","if")]},
{"title":"Python 7","questions":[("text","Import library keyword?","import")]},
{"title":"Python 8","questions":[("contains","Python is interpreted language true or false answer true?",["true"])]},
{"title":"Python 9","questions":[("text","Built-in type for key value pairs?","dict")]},
{"title":"Python 10","questions":[("text","Built-in type for ordered sequence?","list")]},

# -----------------------------
# File Handling 11–20
# -----------------------------

{"title":"Python 11","questions":[("cmd","Function to open file",["open"])]},
{"title":"Python 12","questions":[("contains","Mode to read file only? (r)",["r"])]},
{"title":"Python 13","questions":[("contains","Mode to write file? (w)",["w"])]},
{"title":"Python 14","questions":[("cmd","Method to read entire file",["read"])]},
{"title":"Python 15","questions":[("cmd","Method to read lines list",["readlines"])]},
{"title":"Python 16","questions":[("cmd","Method to write to file",["write"])]},
{"title":"Python 17","questions":[("contains","with open improves what? (safety)",["with"])]},
{"title":"Python 18","questions":[("contains","Appending uses which mode? (a)",["a"])]},
{"title":"Python 19","questions":[("contains","CSV files used to store structured what? (data)",["data"])]},
{"title":"Python 20","questions":[("contains","Log files often end with which extension? (.log)",[".log"])]},

# -----------------------------
# OS & Automation 21–30
# -----------------------------

{"title":"Python 21","questions":[("text","Module to interact with operating system?","os")]},
{"title":"Python 22","questions":[("cmd","Function to list directory files",["listdir"])]},
{"title":"Python 23","questions":[("cmd","Function to create directory",["mkdir"])]},
{"title":"Python 24","questions":[("cmd","Function to rename file",["rename"])]},
{"title":"Python 25","questions":[("cmd","Function to remove file",["remove"])]},
{"title":"Python 26","questions":[("text","Module to run system commands?","subprocess")]},
{"title":"Python 27","questions":[("cmd","Function to execute command using subprocess",["run"])]},
{"title":"Python 28","questions":[("contains","Automation reduces manual what? (work)",["work"])]},
{"title":"Python 29","questions":[("contains","Scripts can batch rename files true or false answer true?",["true"])]},
{"title":"Python 30","questions":[("contains","Python useful for scripting tasks true or false answer true?",["true"])]},

# -----------------------------
# Networking & Security 31–40
# -----------------------------

{"title":"Python 31","questions":[("text","Module for network sockets?","socket")]},
{"title":"Python 32","questions":[("contains","Socket type for TCP? (stream)",["stream"])]},
{"title":"Python 33","questions":[("contains","Socket type for UDP? (dgram)",["dgram"])]},
{"title":"Python 34","questions":[("contains","Port scanning uses connect to check open ports true or false answer true?",["true"])]},
{"title":"Python 35","questions":[("cmd","Library for HTTP requests",["requests"])]},
{"title":"Python 36","questions":[("contains","requests.get fetches what? (url)",["url"])]},
{"title":"Python 37","questions":[("contains","Status code 200 means success true or false answer true?",["true"])]},
{"title":"Python 38","questions":[("contains","JSON used for data exchange true or false answer true?",["true"])]},
{"title":"Python 39","questions":[("cmd","Module to parse json data",["json"])]},
{"title":"Python 40","questions":[("contains","Automate log parsing helps detect what? (attacks)",["attack"])]},

# -----------------------------
# Parsing & Advanced 41–50
# -----------------------------

{"title":"Python 41","questions":[("text","Module for regular expressions?","re")]},
{"title":"Python 42","questions":[("cmd","Regex function to search pattern",["search"])]},
{"title":"Python 43","questions":[("cmd","Regex function to find all matches",["findall"])]},
{"title":"Python 44","questions":[("contains","Regex useful for extracting what? (ips)",["ip"])]},
{"title":"Python 45","questions":[("contains","Split string method name? (split)",["split"])]},
{"title":"Python 46","questions":[("contains","Join list into string method? (join)",["join"])]},
{"title":"Python 47","questions":[("contains","Try except handles what? (errors)",["error"])]},
{"title":"Python 48","questions":[("contains","Logging module used to record events true or false answer true?",["true"])]},
{"title":"Python 49","questions":[("contains","Automation scripts can scan ports yes or no answer yes?",["yes"])]},
{"title":"Python 50","questions":[("contains","Python widely used in cybersecurity true or false answer true?",["true"])]},


# =========================================
# 100 Reporting & SOC Basics Only Tasks
# =========================================

# -----------------------------
# Reporting Fundamentals 1–20
# -----------------------------

{"title":"SOC 1","questions":[("contains","Consultants must write what after testing? (report)",["report"])]},
{"title":"SOC 2","questions":[("contains","Report should include vulnerability what? (description)",["description"])]},
{"title":"SOC 3","questions":[("contains","Report must include risk what? (level)",["risk"])]},
{"title":"SOC 4","questions":[("contains","Proof of concept also called what? (evidence)",["evidence"])]},
{"title":"SOC 5","questions":[("contains","Steps to reproduce helps testers what? (replicate)",["reproduce","replicate"])]},
{"title":"SOC 6","questions":[("contains","Screenshots provide visual what? (proof)",["proof"])]},
{"title":"SOC 7","questions":[("contains","Fix advice called remediation what? (recommendation)",["recommend"])]},
{"title":"SOC 8","questions":[("contains","Clear writing improves client what? (understanding)",["understand"])]},
{"title":"SOC 9","questions":[("contains","Avoid technical jargon true or false answer true?",["true"])]},
{"title":"SOC 10","questions":[("contains","Executive summary written for management true or false answer true?",["true"])]},
{"title":"SOC 11","questions":[("contains","Title should describe vulnerability briefly true or false answer true?",["true"])]},
{"title":"SOC 12","questions":[("contains","Impact explains what could happen true or false answer true?",["true"])]},
{"title":"SOC 13","questions":[("contains","Severity helps prioritize fixes true or false answer true?",["true"])]},
{"title":"SOC 14","questions":[("contains","Use screenshots instead of assumptions true or false answer true?",["true"])]},
{"title":"SOC 15","questions":[("contains","Timestamp evidence for accuracy true or false answer true?",["true"])]},
{"title":"SOC 16","questions":[("contains","Grammar mistakes reduce professionalism true or false answer true?",["true"])]},
{"title":"SOC 17","questions":[("contains","Include affected asset IP or hostname true or false answer true?",["true"])]},
{"title":"SOC 18","questions":[("contains","Each finding should be separate section true or false answer true?",["true"])]},
{"title":"SOC 19","questions":[("contains","Risk without impact explanation is incomplete true or false answer true?",["true"])]},
{"title":"SOC 20","questions":[("contains","Reports must be objective not emotional true or false answer true?",["true"])]},

# -----------------------------
# Risk & Severity 21–40
# -----------------------------

{"title":"SOC 21","questions":[("contains","CVSS used to measure what? (severity)",["severity"])]},
{"title":"SOC 22","questions":[("contains","High risk means immediate action true or false answer true?",["true"])]},
{"title":"SOC 23","questions":[("contains","Low risk means minimal impact true or false answer true?",["true"])]},
{"title":"SOC 24","questions":[("contains","Critical risk affects business operations true or false answer true?",["true"])]},
{"title":"SOC 25","questions":[("contains","Likelihood multiplied by impact gives what? (risk)",["risk"])]},
{"title":"SOC 26","questions":[("contains","False positives must be removed true or false answer true?",["true"])]},
{"title":"SOC 27","questions":[("contains","Evidence must support every claim true or false answer true?",["true"])]},
{"title":"SOC 28","questions":[("contains","Risk matrix has likelihood and what? (impact)",["impact"])]},
{"title":"SOC 29","questions":[("contains","Business context affects severity true or false answer true?",["true"])]},
{"title":"SOC 30","questions":[("contains","Misconfiguration may create medium risk true or false answer true?",["true"])]},
{"title":"SOC 31","questions":[("contains","Public exploit increases risk true or false answer true?",["true"])]},
{"title":"SOC 32","questions":[("contains","Data breach impact includes what? (reputation)",["reputation"])]},
{"title":"SOC 33","questions":[("contains","Confidential data exposure increases risk true or false answer true?",["true"])]},
{"title":"SOC 34","questions":[("contains","Risk accepted by management documented true or false answer true?",["true"])]},
{"title":"SOC 35","questions":[("contains","Remediation reduces likelihood true or false answer true?",["true"])]},
{"title":"SOC 36","questions":[("contains","Severity ranking helps prioritization true or false answer true?",["true"])]},
{"title":"SOC 37","questions":[("contains","CVSS score ranges from 0 to 10 true or false answer true?",["true"])]},
{"title":"SOC 38","questions":[("contains","Exploitability increases score true or false answer true?",["true"])]},
{"title":"SOC 39","questions":[("contains","Availability impact part of CIA triad true or false answer true?",["true"])]},
{"title":"SOC 40","questions":[("contains","Risk assessment important for consultancy true or false answer true?",["true"])]},

# -----------------------------
# Logs & Monitoring 41–60
# -----------------------------

{"title":"SOC 41","questions":[("contains","Logs record system what? (events)",["event"])]},
{"title":"SOC 42","questions":[("contains","Auth logs store login what? (attempts)",["attempt"])]},
{"title":"SOC 43","questions":[("contains","Failed logins may indicate what attack? (bruteforce)",["brute"])]},
{"title":"SOC 44","questions":[("contains","Web logs include IP address true or false answer true?",["true"])]},
{"title":"SOC 45","questions":[("contains","Timestamp important for timeline true or false answer true?",["true"])]},
{"title":"SOC 46","questions":[("contains","Error logs help debugging true or false answer true?",["true"])]},
{"title":"SOC 47","questions":[("contains","Centralized logging improves visibility true or false answer true?",["true"])]},
{"title":"SOC 48","questions":[("contains","Log retention helps investigations true or false answer true?",["true"])]},
{"title":"SOC 49","questions":[("contains","Syslog protocol used for logs true or false answer true?",["true"])]},
{"title":"SOC 50","questions":[("contains","Firewall logs show blocked what? (traffic)",["traffic"])]},
{"title":"SOC 51","questions":[("contains","Application logs may show errors true or false answer true?",["true"])]},
{"title":"SOC 52","questions":[("contains","Large log volume needs automation true or false answer true?",["true"])]},
{"title":"SOC 53","questions":[("contains","Parse logs to detect anomalies true or false answer true?",["true"])]},
{"title":"SOC 54","questions":[("contains","Log correlation links related events true or false answer true?",["true"])]},
{"title":"SOC 55","questions":[("contains","Normal behavior baseline important true or false answer true?",["true"])]},
{"title":"SOC 56","questions":[("contains","Unknown IP connections suspicious true or false answer true?",["true"])]},
{"title":"SOC 57","questions":[("contains","Admin logins at night suspicious true or false answer true?",["true"])]},
{"title":"SOC 58","questions":[("contains","Logs support forensics true or false answer true?",["true"])]},
{"title":"SOC 59","questions":[("contains","Delete logs reduces investigation ability true or false answer true?",["true"])]},
{"title":"SOC 60","questions":[("contains","Monitoring helps early detection true or false answer true?",["true"])]},

# -----------------------------
# SIEM & SOC Operations 61–80
# -----------------------------

{"title":"SOC 61","questions":[("text","SIEM stands for Security Information and Event what?","management")]},
{"title":"SOC 62","questions":[("contains","SIEM collects logs from many sources true or false answer true?",["true"])]},
{"title":"SOC 63","questions":[("contains","Splunk is a SIEM tool true or false answer true?",["true"])]},
{"title":"SOC 64","questions":[("contains","Dashboard shows visual what? (metrics)",["metric"])]},
{"title":"SOC 65","questions":[("contains","Alerts notify suspicious activity true or false answer true?",["true"])]},
{"title":"SOC 66","questions":[("contains","Correlation rules combine multiple events true or false answer true?",["true"])]},
{"title":"SOC 67","questions":[("contains","Search queries filter logs true or false answer true?",["true"])]},
{"title":"SOC 68","questions":[("contains","Index stores logs in Splunk true or false answer true?",["true"])]},
{"title":"SOC 69","questions":[("contains","False positives waste analyst time true or false answer true?",["true"])]},
{"title":"SOC 70","questions":[("contains","SOC stands for Security Operations what? (center)",["center"])]},
{"title":"SOC 71","questions":[("contains","Tier 1 analysts monitor alerts true or false answer true?",["true"])]},
{"title":"SOC 72","questions":[("contains","Tier 2 performs deeper analysis true or false answer true?",["true"])]},
{"title":"SOC 73","questions":[("contains","Incident tickets track issues true or false answer true?",["true"])]},
{"title":"SOC 74","questions":[("contains","Escalation moves case to higher tier true or false answer true?",["true"])]},
{"title":"SOC 75","questions":[("contains","Playbooks define response steps true or false answer true?",["true"])]},
{"title":"SOC 76","questions":[("contains","Threat intel improves detection true or false answer true?",["true"])]},
{"title":"SOC 77","questions":[("contains","Use cases define detection logic true or false answer true?",["true"])]},
{"title":"SOC 78","questions":[("contains","Dashboards show trends true or false answer true?",["true"])]},
{"title":"SOC 79","questions":[("contains","SIEM reduces manual log review true or false answer true?",["true"])]},
{"title":"SOC 80","questions":[("contains","SOC works 24/7 true or false answer true?",["true"])]},

# -----------------------------
# Incident Response & Blue Team 81–100
# -----------------------------

{"title":"SOC 81","questions":[("contains","Incident response begins with what? (detection)",["detect"])]},
{"title":"SOC 82","questions":[("contains","Containment limits spread true or false answer true?",["true"])]},
{"title":"SOC 83","questions":[("contains","Eradication removes root cause true or false answer true?",["true"])]},
{"title":"SOC 84","questions":[("contains","Recovery restores systems true or false answer true?",["true"])]},
{"title":"SOC 85","questions":[("contains","Lessons learned after incident true or false answer true?",["true"])]},
{"title":"SOC 86","questions":[("contains","Indicators of compromise called IOC true or false answer true?",["true"])]},
{"title":"SOC 87","questions":[("contains","Hash of malware file useful indicator true or false answer true?",["true"])]},
{"title":"SOC 88","questions":[("contains","Suspicious outbound traffic may indicate breach true or false answer true?",["true"])]},
{"title":"SOC 89","questions":[("contains","Email phishing common attack vector true or false answer true?",["true"])]},
{"title":"SOC 90","questions":[("contains","Block malicious IP at firewall true or false answer true?",["true"])]},
{"title":"SOC 91","questions":[("contains","Backups help recovery true or false answer true?",["true"])]},
{"title":"SOC 92","questions":[("contains","Least privilege reduces impact true or false answer true?",["true"])]},
{"title":"SOC 93","questions":[("contains","Patch management prevents exploits true or false answer true?",["true"])]},
{"title":"SOC 94","questions":[("contains","Endpoint detection tools monitor hosts true or false answer true?",["true"])]},
{"title":"SOC 95","questions":[("contains","SOC analysts investigate alerts true or false answer true?",["true"])]},
{"title":"SOC 96","questions":[("contains","Forensics preserves evidence true or false answer true?",["true"])]},
{"title":"SOC 97","questions":[("contains","Chain of custody tracks evidence handling true or false answer true?",["true"])]},
{"title":"SOC 98","questions":[("contains","Root cause analysis prevents recurrence true or false answer true?",["true"])]},
{"title":"SOC 99","questions":[("contains","Blue team focuses on defense true or false answer true?",["true"])]},
{"title":"SOC 100","questions":[("contains","Reporting incidents improves security posture true or false answer true?",["true"])]},

# =========================================
# 200 VAPT Only Tasks
# =========================================


# -----------------------------
# Methodology & Basics 1–20
# -----------------------------

{"title":"VAPT 1","questions":[("contains","VAPT stands for Vulnerability Assessment and what Testing? (penetration)",["penetration"])]},
{"title":"VAPT 2","questions":[("contains","Testing without permission illegal true or false answer true?",["true"])]},
{"title":"VAPT 3","questions":[("contains","First step before testing is written what? (authorization)",["author"])]},
{"title":"VAPT 4","questions":[("contains","Define scope before testing true or false answer true?",["true"])]},
{"title":"VAPT 5","questions":[("contains","Scope includes IP ranges true or false answer true?",["true"])]},
{"title":"VAPT 6","questions":[("contains","Rules of engagement define what allowed true or false answer true?",["true"])]},
{"title":"VAPT 7","questions":[("contains","Black box means no prior knowledge true or false answer true?",["true"])]},
{"title":"VAPT 8","questions":[("contains","White box provides full knowledge true or false answer true?",["true"])]},
{"title":"VAPT 9","questions":[("contains","Grey box partial knowledge true or false answer true?",["true"])]},
{"title":"VAPT 10","questions":[("contains","Testing phases follow methodology true or false answer true?",["true"])]},
{"title":"VAPT 11","questions":[("contains","Recon is information gathering true or false answer true?",["true"])]},
{"title":"VAPT 12","questions":[("contains","Scanning identifies open ports true or false answer true?",["true"])]},
{"title":"VAPT 13","questions":[("contains","Enumeration extracts detailed data true or false answer true?",["true"])]},
{"title":"VAPT 14","questions":[("contains","Exploitation uses vulnerabilities true or false answer true?",["true"])]},
{"title":"VAPT 15","questions":[("contains","Post exploitation maintains access true or false answer true?",["true"])]},
{"title":"VAPT 16","questions":[("contains","Reporting final step true or false answer true?",["true"])]},
{"title":"VAPT 17","questions":[("contains","Confidentiality must be maintained true or false answer true?",["true"])]},
{"title":"VAPT 18","questions":[("contains","Document everything during testing true or false answer true?",["true"])]},
{"title":"VAPT 19","questions":[("contains","Use test accounts not production true or false answer true?",["true"])]},
{"title":"VAPT 20","questions":[("contains","Ethics important for pentesters true or false answer true?",["true"])]},

# -----------------------------
# Recon 21–50
# -----------------------------

{"title":"VAPT 21","questions":[("contains","Passive recon avoids direct contact true or false answer true?",["true"])]},
{"title":"VAPT 22","questions":[("contains","whois reveals domain owner info true or false answer true?",["true"])]},
{"title":"VAPT 23","questions":[("contains","DNS enumeration finds subdomains true or false answer true?",["true"])]},
{"title":"VAPT 24","questions":[("contains","Google dorking uses search operators true or false answer true?",["true"])]},
{"title":"VAPT 25","questions":[("contains","theHarvester used for emails true or false answer true?",["true"])]},
{"title":"VAPT 26","questions":[("contains","Subdomain takeover is recon finding true or false answer true?",["true"])]},
{"title":"VAPT 27","questions":[("contains","nslookup queries DNS true or false answer true?",["true"])]},
{"title":"VAPT 28","questions":[("contains","dig queries DNS true or false answer true?",["true"])]},
{"title":"VAPT 29","questions":[("contains","OSINT means open source what? (intelligence)",["intelligence"])]},
{"title":"VAPT 30","questions":[("contains","LinkedIn useful for employee enumeration true or false answer true?",["true"])]},
{"title":"VAPT 31","questions":[("contains","Shodan finds exposed devices true or false answer true?",["true"])]},
{"title":"VAPT 32","questions":[("contains","Recon gathers IP addresses true or false answer true?",["true"])]},
{"title":"VAPT 33","questions":[("contains","Email enumeration useful for phishing true or false answer true?",["true"])]},
{"title":"VAPT 34","questions":[("contains","Public repos may leak secrets true or false answer true?",["true"])]},
{"title":"VAPT 35","questions":[("contains","robots.txt may reveal hidden paths true or false answer true?",["true"])]},
{"title":"VAPT 36","questions":[("contains","Wayback machine reveals old pages true or false answer true?",["true"])]},
{"title":"VAPT 37","questions":[("contains","Certificate transparency logs reveal subdomains true or false answer true?",["true"])]},
{"title":"VAPT 38","questions":[("contains","DNS zone transfer should be restricted true or false answer true?",["true"])]},
{"title":"VAPT 39","questions":[("contains","Masscan used for fast scanning true or false answer true?",["true"])]},
{"title":"VAPT 40","questions":[("contains","Recon reduces attack surface guesswork true or false answer true?",["true"])]},

]


# ==============================
# PROGRESS
# ==============================

def load_progress():
    if not os.path.exists(PROGRESS_FILE):
        return 0
    return json.load(open(PROGRESS_FILE))["task"]


def save_progress(i):
    json.dump({"task": i}, open(PROGRESS_FILE, "w"))


# ==============================
# MAIN LOOP
# ==============================

def run_task(task_index):
    task = TASKS[task_index]

    print("\n=================================")
    print(f"TASK {task_index+1}: {task['title']}")
    print("Answer ALL questions correctly.")
    print("=================================")

    for q in task["questions"]:
        qtype = q[0]

        if qtype == "text":
            ok = ask_text(q[1], q[2])

        elif qtype == "contains":
            ok = ask_contains(q[1], q[2])

        elif qtype == "cmd":
            ok = ask_cmd(q[1], q[2])

        elif qtype == "mcq":
            ok = ask_mcq(q[1], q[2], q[3])

        if not ok:
            print("\n❌ Incorrect. Restart this task.")
            return False

        print("✅")

    return True


def main():
    print("\n=== CyberSecurity CLI Trainer (Advanced) ===")

    task_index = load_progress()

    if task_index >= len(TASKS):
        print("\n🎉 All tasks completed. Internship-ready!")
        return

    success = run_task(task_index)

    if success:
        print("\n🎯 Task completed!")
        save_progress(task_index + 1)
        print("Next task unlocked. Run program again.")


if __name__ == "__main__":
    main()
