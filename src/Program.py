#── Dependenses ────────────────
from time import sleep
import socket  
import os
import sys
import shutil

# FORCE UNBUFFERED OUTPUT FOR EXECUTABLES COMPATIBILITY
sys.stdout.reconfigure(line_buffering=True)
sys.stderr.reconfigure(line_buffering=True)

from urllib.parse import urlparse
import webbrowser
import platform
import requests
import json
from datetime import datetime
import threading
os_name = platform.system()


def Clear_Console():
    if os_name == 'Windows':
        os.system('cls')
    elif os_name in ['Linux', 'Darwin']:
        os.system('clear')

Clear_Console()

def spinner(stop_event, text="Loading"):
    frames = "|/-\\"
    i = 0
    while not stop_event.is_set():
        sys.stdout.write(f"\r{frames[i % len(frames)]} {text}...")
        sys.stdout.flush()
        i += 1
        sleep(0.1)
    sys.stdout.write(f"\r[  Done  ]           \n")
    sys.stdout.flush()

stop_event = threading.Event()
t = threading.Thread(target=spinner, args=(stop_event,))
t.start()

has_nmcli = True
nmcli_warn = "This Mechine Dosent Contain the Package needed for this tool (nmcli) returning."
if os_name == 'Linux':
    if shutil.which('nmcli') is None:
        print("[-] NetworkManager (nmcli) not found. Linux wifi management requires nmcli.")
        has_nmcli = False
    else:    
        Clear_Console()
        print("[+] Found nmcli Package")

try: 
    import Themes as T # Themes Module for coloers and customization
    from Systems.Tools import bruteforcer
    from Systems.Tools import passwordGenarator as PW
    from Systems.Tools import deauth_Attack as da_attack
    from Systems.Tools import Nmap_tool as NTool
    from Systems.Tools import Arp_spoof as ASP
    from Systems.Tools import Hotspot as HP
except (ModuleNotFoundError, ImportError) as e: 
    stop_event.set()
    t.join()
    print(f"[!] Could not found Some Essensials Files File. : {e}")

# ── NetVitals Program version 1.6.3.2 ───────────────────────────────────
#- Open Source on Github.
version = "v1.6.3.2"

if os_name == "Windows":
    os.system(f"title NetVitals {version}")
elif os_name == "Linux" or os_name == "Darwin":
    os.system(f"""printf '\033]2;NetVitals {version}\a'""")
else:
    pass
        
Default_wordlist = [
    "www", "mail", "remote", "blog", "webmail", "server", "ns1", "ns2", 
    "smtp", "vpn", "secure", "test", "dev", "api", "admin", "shop", 
    "cloud", "app", "staging", "ftp", "portal", "mysql", "m", "support", 
    "beta", "hosting", "vps", "email", "status", "cdn", "crm", "static", 
    "demo", "alpha", "git", "gitlab", "jira", "wiki", "docs", "forum", 
    "help", "analytics", "tools", "panel", "panel-admin", "manage", "manager", 
    "dashboard", "login", "signin", "auth", "oauth", "sso", "register", 
    "signup", "account", "accounts", "user", "users", "profile", "payment", 
    "billing", "invoice", "store", "cart", "checkout", "market", 
    "internal", "intranet", "corp", "office", "hr", "payroll", "staff", 
    "employee", "work", "local", "localhost", "db", "database", "sql", 
    "phpmyadmin", "backup", "backups", "archive", "storage", "files", 
    "download", "downloads", "media", "images", "img", "video", "assets", 
    "public", "private", "hidden", "secret"
]

Banner =  r"""
▄█▄  █▄ ▄█████ ▄████▄ ▄█  █▄  ██ ▄████▄   ███   ▄█     ██████
██▀█ ██ ██▄▄     ██   ██  ██  ██   ██    ██ ██  ██     █▄▄▄▄▄
██ █▄██ ██▀▀     ██   ██  ██  ██   ██   ██▀▀▀██ ██     ▀▀▀▀██
▀█  ██▀ ▀█████   ██    ▀██▀   ██   ██    ██ ██  ▀█████ ██████"""
def Menu():
    return f"""                         
  ╭─────────────────╮         ╭────────────────────╮
  |Network Discovery| --</>-- | Network Essensials |
  ╰─────────────────╯         ╰────────────────────╯
                
    [1] Ip Lookup              [7] Network BruteForcer.
    [2] Url Lookup             [8] Password Genarator.
    [3] Whois Lookup           [9] Deauth Attack.
    [4] Sniffer                [10] Nmap Simplified.
    [5] Subdomain Enumerator   [11] Arp Spoof.
    [6] Discord ID Lookup      [12] HotSpot.

             {T.COLOR_LIGHTGRAY}by: BinaryAbyss Studios, LLC {T.COLOR_BLUE} 
        [99] Exit    [01] More Options   [02] clear {T.COLOR_RESET}"""


def IpLookup(ip):
    if not ip:
        print(f"{T.LOG_ERROR} Invalid Ip (argument)")
        return
    try:
        Response = requests.get(f'https://ipinfo.io/{ip}/json', timeout=10)

        if not Response.ok:
            print(f"{T.LOG_ERROR} Request failed with status {Response.status_code}: {Response.text}")
            return

        print(f"{T.LOG_SUCCESS} Request Made.")
        data = Response.json()
        print(f"{T.LOG_SUCCESS} Converted to a Json Response.")

        ip = data.get('ip', 'N/A')
        hostname = data.get('hostname', 'N/A')
        city = data.get('city', 'N/A')
        region = data.get('region', 'N/A')
        country = data.get('country', 'N/A')
        location = data.get('loc', 'N/A')
        org = data.get('org', 'N/A')
        postal = data.get('postal', 'N/A')
        timezone = data.get('timezone', 'N/A')

        Compressed_data = f"""
   {T.LOG_INFO}  Request Results
ip (internet protocol) = {ip}
hostname = {hostname}
city = {city}
region = {region}
country = {country}
location = {location}
org = {org}
postal = {postal}
timezone = {timezone}
── extras ────
google geolocation = https://www.google.com/maps?q={location}
"""
        print(Compressed_data)
        del Compressed_data
    except Exception as ex:
        print(f"{T.LOG_ERROR} {ex}")


def UrlLookup(url):
    try:
        parased_url = urlparse(url)
        domain = parased_url.hostname
        if not domain:
            print(f"{T.LOG_ERROR} Could not parse a valid Domain From the url")
            return
        print(f"{T.LOG_SUCCESS} Resolving Domain: {domain}")
        ip_address = socket.gethostbyname(domain)
        print(f"{T.LOG_SUCCESS} ip Address: {ip_address}")
        IpLookup(ip_address)
    except Exception as ex:
        print(f"{T.LOG_ERROR} {ex}")

def clean_value(v):
    """Flatten lists to first item, convert dates to strings"""
    print(f"{T.LOG_SUCCESS} Flattering {v}")
    if isinstance(v, list):
        v = v[0] if v else None
    if isinstance(v, datetime):
        v = v.strftime("%Y-%m-%d %H:%M:%S")
    return v


def whois_lookup(domain):
    w = whois.whois(domain)
    print(f"{T.LOG_SUCCESS} Request Made.")
    if not w.domain_name:
        return {f"{T.LOG_WARN} No WHOIS data found for this domain"}

    result = {
        "domain_name": clean_value(w.domain_name),
        "registrar": clean_value(w.registrar),
        "creation_date": clean_value(w.creation_date),
        "expiration_date": clean_value(w.expiration_date),
        "updated_date": clean_value(w.updated_date),
        "name_servers": w.name_servers if isinstance(w.name_servers, list) else [w.name_servers],
        "status": w.status if isinstance(w.status, list) else [w.status],
        "country": clean_value(getattr(w, "country", None)),
        "org": clean_value(getattr(w, "org", None)),
    }
    return result

    
def sniffer():
    packets_ = input(f"{T.LOG_INFO} show number of bytes (Enter for default) ")
    try:
        if not packets_:
            packets_ = 50
        else:
            packets_ = int(packets_)
    except ValueError:
        print(f"{T.LOG_ERROR} Value Error, please enter a real number\n running default")
        packets_ = 50 # Default = 50
    try:
        sniffer = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
        print(f"{T.LOG_SUCCESS} Sniffing network traffic... Press Ctrl+C to stop.")

        while True:
            raw_packet, address = sniffer.recvfrom(65565)
            src_ip = socket.inet_ntoa(raw_packet[12:16])
            ip_header_len = (raw_packet[0] & 0x0F) * 4
            tcp_header_len = (raw_packet[ip_header_len + 12] >> 4) * 4
            payload_start = ip_header_len + tcp_header_len
            payload_len = max(0, len(raw_packet) - payload_start)

            print(f"received {payload_len} Bytes From: {src_ip}")
            print(f" Raw Packet : {raw_packet[:packets_]}")
    except PermissionError:
         print(f"{T.LOG_ERROR} You must run this script with root/administrator privileges.")
         return
    except KeyboardInterrupt:
        print(f"\n{T.LOG_WARN} Packet Sniffing has been Stopped. KeyboardInterrupt")



def check_subdomains(target_domain, subdomain_list):
    """Tests a list of subdomains against a target domain with a progress bar."""
    print(f"\n[*] Starting scan on: {target_domain}")
    print(f"{T.LOG_SUCCESS} Scanning {len(subdomain_list)} subdomains...\n")
    discovered = []
    total_subs = len(subdomain_list)

    for index, sub in enumerate(subdomain_list, start=1):
        full_url = f"{sub}.{target_domain}"

        # 1. Calculate progress percentage and bar width
        percent = int((index / total_subs) * 100)
        bar_length = 20
        filled_length = int(bar_length * index // total_subs)
        bar = "=" * filled_length + "-" * (bar_length - filled_length)

        # 2. Print the progress bar (using \r to stay on the same line)
        sys.stdout.write(f"\rProgress: |{bar}| {percent}% ({index}/{total_subs})")
        sys.stdout.flush()

        try:
            ip_address = socket.gethostbyname(full_url)
            # 3. Clear the line temporarily to print the discovery neatly
            sys.stdout.write("\r" + " " * 60 + "\r")
            print(f"{T.LOG_INFO} Found: {full_url} -> {ip_address}")
            discovered.append(f"{full_url} -> {ip_address}")
        except socket.gaierror:
            pass

    # 4. Final cleanup line when done
    print(f"\n\n[+] Scan complete! Found {len(discovered)} active subdomains.")

def Discord_ID_Lookup(ID_):
    try:
        TOKEN = input(f"Program Require a Bot Token to Authentication for security reasons with in discord.\nEnter Token > ").strip()
        if not TOKEN:
            print(f"{T.LOG_WARN} Enter a Vaild Token")
            return

        headers = {
            "Authorization": f"Bot {TOKEN}"
        }
        response = requests.get(f"https://discord.com/api/v10/users/{ID_}", headers=headers)
        print(f"{T.LOG_SUCCESS} Request Made.")

        if response.status_code == 404:
            print(f"{T.LOG_ERROR} User Not found.")

        user_data = response.json()
        print(f"{T.LOG_SUCCESS} Converted to a Json Response.")
        compressed_data_ID = f"""
Username : {user_data.get('username')}
ID : {user_data.get('id')}")
Bio : {user_data.get('bio')}
Avatar: {user_data.get('avatar')}
Banner: {user_data.get('banner')}
"""
        print(compressed_data_ID)
    except Exception as e:
        print(f"{T.LOG_ERROR} {e}")

    
def More_Options():
    Section = f"{T.COLOR_MAGENTA}[1]{T.COLOR_RESET} Visit Website {T.COLOR_MAGENTA}[2]{T.COLOR_RESET} Visit Source Code {T.COLOR_MAGENTA}[3]{T.COLOR_RESET} Return"
    print(Section)
    while True:
        choice = input("More Options~> ")
        if choice == "1":
            webbrowser.open('https://lobby.binaryabyssstudios.workers.dev/')
        elif choice =="2":
            webbrowser.open('https://github.com/BinaryAbyss-Studios/NetVitals-CLI')
        elif choice =="3":
            return
        else:
            print(f"{T.LOG_ERROR} Invalid Input")
            
stop_event.set()
t.join()
def EntryBoot():
    print(f"""
{Banner}
{Menu()}
""")
    while True:
        try:
            cmd = input("~$ ").strip().lower()
        #Tools Commands.
            if cmd == "1":
                Target = input("Enter ip > ").strip()
                IpLookup(Target)
            elif cmd == "2":
                Target = input("Enter Url > ").strip()
                if not Target.startswith(('http://', 'https://')):
                    Compressed_url = 'http://' + Target
                    print(f"{T.LOG_INFO} Compressed Url: {Compressed_url}")
                    UrlLookup(Compressed_url)
                else:
                    UrlLookup(Target)
            elif cmd == "3":
                while True:
                    Target = input("Enter Target Domain> ").strip()
                    if not Target:
                        print(f"{T.LOG_WARN} Enter a vaild domain.")
                        print(f"{T.LOG_INFO} Exiting")
                        break
                    else:
                        result = whois_lookup(Target)
                        print(json.dumps(result, indent=2))
                        break
            elif cmd == "4":
                sniffer()
            elif cmd == "5":
                while True:
                    Target = input("Enter Target Domain> ").strip()
                    if not Target:
                        print(f"{T.LOG_WARN} Invalid Target: Cannot enter Void.")
                        break
                    WorldList_path = input("Enter Worldlist Full Path (leave it for default)").strip()
                    if not WorldList_path:
                        print(f"{T.LOG_INFO} Using default built-in wordlist...")
                        check_subdomains(Target, Default_wordlist)
                        break 
                    elif os.path.exists(WorldList_path):
                        try:
                            with open(WorldList_path, "r", encoding="utf-8") as file:
                                wordlist = [line.strip() for line in file if line.strip()]

                            print(f"{T.LOG_SUCCESS} Successfully loaded {len(wordlist)} subdomains.")
                            check_subdomains(Target, wordlist)
                            break
                        except Exception as e:
                            print(f"{T.LOG_ERROR} Error reading file: {e}")
                            break
                    else:
                        print(f"{T.LOG_ERROR} The file path '{WorldList_path}' does not exist.")
            elif cmd == "6":
                while True:
                    ID_ = input("Enter ID > ")
                    if not ID_:
                        print(f"{T.LOG_WARN} Enter a Vaild IP")
                        break
                    Discord_ID_Lookup(ID_)
                    break
            elif cmd == "7":
                if has_nmcli:
                    print(f"{T.LOG_INFO} Running Script.")
                    bruteforcer.main()
                else:
                    print(nmcli_warn)
            elif cmd == "8":
                print(f"{T.LOG_INFO} Running Script.")
                PW.main()
            elif cmd == "9":
                if os_name == 'Linux':
                    da_attack.main()
                else:
                    print(f"{T.LOG_WARN} this script only supports GNU/Linux os (operating System)")
            elif cmd == "10":
                print(f"{T.LOG_INFO} Running Script.")
                NTool.main()
            elif cmd == "11":
                if os_name == 'Linux':
                    ASP.main()
                else:
                    print(f"{T.LOG_WARN} this script only supports GNU/Linux os (operating System)")
            elif cmd == "12":
                if has_nmcli:
                    print(f"{T.LOG_INFO} Running Script.")
                    HP.main()
                else:
                    print(nmcli_warn)
        # Other nessesary Commands
            elif cmd == "02" or cmd == "clear":
                Clear_Console()
            elif cmd == "01":
                More_Options()
            elif cmd in ['menu']:
                print(f"""
        {Banner}
        {Menu()}
        """)
            elif cmd in ["99", "exit"]:
                print(f"{T.LOG_INFO} Goodbye.")
                sys.exit()
            else:
                print(f"{T.LOG_ERROR} Invaild Input")
        except KeyboardInterrupt:
            sys.exit(f"\n{T.LOG_INFO} CTRL C , KeyboardInterrupt , Closing Program.")
        except Exception as e:
            print(f"{T.LOG_ERROR} Critical Error has Occured : {e}")

if __name__ == "__main__":
    sys.exit(f"{T.LOG_WARN} re execute this script by using main.py.")
