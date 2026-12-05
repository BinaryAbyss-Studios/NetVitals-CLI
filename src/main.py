import Program, shutil, platform, os
os_name = platform.system()
Backup_Themes = r"""#─────Theme styling───────────────
LOG_INFO = "\033[36m[ INFO ]\033[0m"       # Cyan [ INFO ]
LOG_SUCCESS = "\033[32m[ OK ]\033[0m" # Green [ OK ]
LOG_WARN = "\033[33m[ WARN ]\033[0m"       # Yellow [ WARN ]
LOG_ERROR = "\033[1;31m[ FAILED ]\033[0m"   # Bold Red [ Failed ]

COLOR_BLACK = "\033[30m"
COLOR_RED = "\033[31m"
COLOR_GREEN = "\033[32m"
COLOR_YELLOW = "\033[33m"
COLOR_BLUE = "\033[34m"
COLOR_MAGENTA = "\033[35m"
COLOR_CYAN = "\033[36m"
COLOR_WHITE = "\033[37m"
COLOR_LIGHTGRAY = "\033[37m"

COLOR_RESET = "\033[0m"
"""
def Clear_Console():
    if os_name == 'Windows':
        os.system('cls')
    elif os_name in ['Linux', 'Darwin']:
        os.system('clear')
Clear_Console()
# ── Themes fallback system ────────────────
try:
    import Themes
    print(f"{Themes.LOG_SUCCESS} Loaded Themes.")
except ModuleNotFoundError:
    print("[-] Cannot find Themes File.\n running fallback system.")

    with open("Themes.py", 'w', encoding='utf-8') as TH:
        TH.write(Backup_Themes)
    del Backup_Themes # ── useless ─────────────
    import Themes
    print(f"{Themes.LOG_SUCCESS} Loaded Themes (fallback recreated).")

import Themes as T

def universalChecker():
    if os_name == "Linux":
        if shutil.which("aircrack-ng") is None:
            print(f"{T.LOG_WARN} Aircrack-ng  not found. Linux Deauth Packets requires Aircrack-ng.")
        else:
            print(f"{T.LOG_SUCCESS} Found Aircrack-ng Package.")
        if shutil.which('nmcli') is None:
            print(f"{T.WARN} NetworkManager (nmcli) not found. Linux wifi management requires nmcli.")
        else:
            print(f"{T.LOG_SUCCESS} Found nmcli Package")
        if shutil.which("hcxpcapngtool") is None:
            print(f"{T.LOG_WARN} hcxtool not found/not installed. some tools require this package")
        else:
            print(f"{T.LOG_SUCCESS} Found hcxtools Package.")
    if shutil.which("nmap") is None:
        if os_name == "Windows":
            print(f"{T.LOG_WARN} nmap not installed. Some Tools require nmap.\n this maybe a enviroment table error, if you didnt create an variable for (nmap) it can cause this warning")
        else:
            print(f"{T.WARN} Nmap Tool are not installed. Some Tools require namp.")
    else:
        print(f"{T.LOG_SUCCESS} Found Package Nmap.")

    if os_name == "Darwin":
        print(f"{T.LOG_INFO} MacOS Systems arent Tested with this Program. and Some tools arent Supported, Due to some Security and Operating System Reasons.")


universalChecker()
if __name__ == "__main__":
    Program.EntryBoot()