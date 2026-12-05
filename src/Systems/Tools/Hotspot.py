import subprocess
import platform
import shutil
os_name = platform.system()
device_name = platform.node()
def Menu_():
    return f"""
1. Start HotSpot
2. Stop HotSpot

3. Modify HotSpot Settings

Current SSID ({SSID})
Current PASSWORD ({PASSWORD})
"""

SSID = f"{device_name} Hotspot"
PASSWORD = "MyStrongPassword@123"

def Settings_Menu():
    global SSID
    global PASSWORD
    SMenu =  f"""
[1] Change SSID
[2] Change PASSWORD
[3] Exit Settings
"""
    print(SMenu)
    while True:
        user_settings_input = input("Settings~# ").strip()
        if not user_settings_input:
            print("[-] Invalid Input")
        elif user_settings_input == "1":
            tmp = input("Enter_New_SSID~# ").strip()
            if len(tmp) >= 32:
                print("[!] To Long SSID, Max allowed are 31")
            else:
                SSID = tmp
                print(f"[+] Changed to {SSID}")
        elif user_settings_input == "2":
            tmp = input("Enter_New_PASSWORD~# ")
            PASSWORD = tmp
            print(f"[+] Changed to {PASSWORD}")
        elif user_settings_input == "3":
            print(Menu_())
            break
# ====== Linux ====================
wifi_card = ""

def list_adapters():
    global wifi_card
    List_Current_adapters = subprocess.run(['ip', '-o', 'link', 'show'], capture_output=True, text=True)
    interfaces = []

    for line in List_Current_adapters.stdout.splitlines():
        name = line.split(": ")[1].split("@")[0]
        interfaces.append(name)
    print(interfaces)
    while not wifi_card:
        print("[=] Enter Current Wifi Card/Adapter , wlp, wlan ...")
        wifi_adapter_temp = input("~$ ").strip()
        if wifi_adapter_temp not in interfaces:
            print('[-] Device Is not Avaliable, Check if there is a Typo.')
        else:
            print('[+] Device Found.')
            wifi_card = wifi_adapter_temp

def start_hotspot():
    result = subprocess.run([
        "nmcli", "device", "wifi", "hotspot",
        "ifname", f"{wifi_card}",
        "ssid", SSID,
        "password", PASSWORD
        ], check=True)
    if result.returncode == 0:
        print("[+] HotSpot Started")
    else:
        print(f"[-] Failed with a return code {result.returncode}")

def stop_hotspot():
    result = subprocess.run(["nmcli", "connection", "down", "Hotspot"], check=True)
    if result.returncode == 0:
        print("[+] HotSpot Stopped")
    else:
        print(f"[-] Failed with a return code {result.returncode}")


# ====== Windows ==================
def start_hotspotW():
    result = subprocess.run(
        f'netsh wlan set hostednetwork mode=allow ssid={SSID} key={PASSWORD}',
        shell=True, check=True)
    subprocess.run('netsh wlan start hostednetwork', shell=True, check=True)
    if result.returncode == 0:
        print("[+] HotSpot Started")
    else:
        print(f"[-] Failed with a return code {result.returncode}")

def stop_hotspotW():
    result = subprocess.run('netsh wlan stop hostednetwork', shell=True, check=True)
    if result.returncode == 0:
        print("[+] HotSpot Stopped")
    else:
        print(f"[-] Failed with a return code {result.returncode}")


def main():
    if os_name == "Linux":
        if shutil.which('nmcli') is None:
            print("[!] This Mechine Dosent Contain the Package needed for this tool (nmcli) returning.")
            return
        list_adapters()
    print(Menu_())
    try:
        while True:
            user_input = input("HotSpot~$ ").lower().strip()
            if not user_input:
                print("[-] Invaild Input")
            elif user_input == "1":
                if os_name == "Windows":
                    start_hotspotW()
                elif os_name == "Linux":
                    start_hotspot()
            elif user_input == "2":
                if os_name == "Windows":
                    stop_hotspotW()
                elif os_name == "Linux":
                    stop_hotspot()
            elif user_input == "3":
                Settings_Menu()
    except KeyboardInterrupt:
        print("\n[!] Keyboard Interrupt. Cleaning up")
    finally:
        if os_name == 'Linux':
            stop_hotspot()
        else:
            stop_hotspotW
    return
