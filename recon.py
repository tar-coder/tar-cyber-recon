import os
import socket
import ssl
import datetime
from concurrent.futures import ThreadPoolExecutor

# Neon Cyber Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
PINK = "\033[95m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

COMMON_PORTS = {
    21: "FTP (File Transfer)",
    22: "SSH (Secure Shell)",
    23: "Telnet",
    25: "SMTP (Mail)",
    53: "DNS (Domain Name)",
    80: "HTTP (Web Server)",
    110: "POP3 (Mail)",
    143: "IMAP (Mail)",
    443: "HTTPS (Secure Web)",
    445: "SMB (File Share)",
    3306: "MySQL (Database)",
    3389: "RDP (Remote Desktop)",
    8080: "HTTP-Proxy / Alt Web",
    8443: "HTTPS-Alt"
}

def banner():
    os.system('clear')
    print(f"{CYAN}" + r"""
 ████████╗ █████╗ ██████╗        ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗
 ╚══██╔══╝██╔══██╗██╔══██╗       ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║
    ██║   ███████║██████╔╝█████╗ ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║
    ██║   ██╔══██║██╔══██╗╚════╝ ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║
    ██║   ██║  ██║██║  ██║       ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║
    ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝       ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝
    """)
    print(f"{PINK}   ⚡ [ MULTI-THREADED CYBER RECON ENGINE ] • [ BY: TAR-CODER ] ⚡{RESET}")
    print(f"{GREEN}   ================================================================{RESET}\n")

def check_ssl(domain):
    try:
        ctx = ssl.create_default_context()
        with ctx.wrap_socket(socket.socket(), server_hostname=domain) as s:
            s.settimeout(3)
            s.connect((domain, 443))
            cert = s.getpeercert()
            issuer = dict(x[0] for x in cert['issuer']).get('organizationName', 'Unknown')
            expire = cert['notAfter']
            return f"Valid (ထုတ်ပေးသူ: {issuer} | သက်တမ်းကုန်ရက်: {expire})"
    except Exception:
        return "SSL မရှိပါ (သို့) စစ်ဆေးမရပါ"

def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.5)
        result = sock.connect_ex((ip, port))
        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown Service")
            banner_info = ""
            try:
                if port in (80, 8080):
                    sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
                raw = sock.recv(1024).decode(errors="ignore").strip().split("\n")[0]
                if raw:
                    banner_info = f" -> [{raw[:45]}]"
            except Exception:
                pass
            sock.close()
            return (port, service, banner_info)
        sock.close()
    except Exception:
        pass
    return None

def main():
    banner()
    target = input(f"{YELLOW}[?] စစ်ဆေးလိုသော Website သို့မဟုတ် IP ရိုက်ထည့်ပါ (ဥပမာ- google.com): {RESET}").strip()
    target = target.replace("https://", "").replace("http://", "").split("/")[0]

    if not target:
        print(f"{RED}[!] Target ထည့်သွင်းရန် လိုအပ်ပါသည်။{RESET}")
        return

    print(f"\n{CYAN}[*] Target ကို ချိတ်ဆက် စစ်ဆေးနေပါသည်...{RESET}")
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"{RED}[!] Domain အမည် မှားယွင်းနေပါသည် (သို့) အင်တာနက် မရှိပါ။{RESET}")
        return

    ssl_status = check_ssl(target)
    start_time = datetime.datetime.now()

    print(f"{GREEN}[+] Target Domain : {RESET}{target}")
    print(f"{GREEN}[+] Resolved IP   : {RESET}{ip}")
    print(f"{GREEN}[+] SSL Security  : {RESET}{ssl_status}")
    print(f"{PINK}\n[*] Multi-Threading စနစ်ဖြင့် အရေးကြီး Port များကို စတင်စစ်ဆေးနေသည်...{RESET}\n")

    open_ports = []
    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = [executor.submit(scan_port, ip, port) for port in COMMON_PORTS.keys()]
        for future in futures:
            res = future.result()
            if res:
                open_ports.append(res)
                print(f"  {GREEN}[OPEN]{RESET} Port {CYAN}{res[0]:<5}{RESET} | {res[1]} {YELLOW}{res[2]}{RESET}")

    duration = (datetime.datetime.now() - start_time).total_seconds()
    print(f"\n{GREEN}================================================================{RESET}")
    print(f"{CYAN}[✓] စစ်ဆေးမှု ပြီးဆုံးပါပြီ! ကြာချိန်: {duration:.2f} စက္ကန့် | ပွင့်နေသော Port: {len(open_ports)} ခု{RESET}")

    # ရလဒ်ကို ဖိုင်ထဲ အလိုအလျောက် သိမ်းဆည်းခြင်း
    with open("scan_report.txt", "a", encoding="utf-8") as f:
        f.write(f"\n--- Scan Report: {target} ({ip}) @ {start_time} ---\n")
        f.write(f"SSL: {ssl_status}\n")
        for p in open_ports:
            f.write(f"[OPEN] Port {p[0]} - {p[1]} {p[2]}\n")
    print(f"{YELLOW}[+] ရလဒ်များကို 'scan_report.txt' ဖိုင်ထဲတွင် သိမ်းဆည်းပြီးပါပြီ။{RESET}")

if __name__ == "__main__":
    main()
