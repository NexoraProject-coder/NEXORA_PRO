import os
import time
import sys
from datetime import datetime

# --- KONFIGURASI ---
BASE_DIR = os.path.expanduser("~/NEXORA_TOOL")
REAL_KEY = "SUPERADMINSHESRO"
GAME_PATH = "/sdcard/Android/data/com.pubg.krmobile/files/UE4Game/ShadowTrackerExtra/ShadowTrackerExtra/Saved"
LOG_PATH = os.path.join(GAME_PATH, "Logs")
PAK_PATH = os.path.join(GAME_PATH, "Paks")

# Warna
CYAN, BLUE, GREEN, WHITE, RED, YELLOW, RESET = '\033[96m', '\033[94m', '\033[92m', '\033[97m', '\033[91m', '\033[93m', '\033[0m'

def banner():
    os.system('clear')
    # Ambil Waktu Real-time
    now = datetime.now()
    tgl = now.strftime("%d-%m-%Y")
    jam = now.strftime("%H:%M:%S")
    
    print(f"{CYAN}  ┌────────────────────────────────────────────────────────┐")
    print(f"{CYAN}  │{BLUE}  ███╗   ██╗███████╗██╗  ██╗ ██████╗ ██████╗  █████╗ {CYAN}   │")
    print(f"{CYAN}  │{BLUE}  ████╗  ██║██╔════╝╚██╗██╔╝██╔═══██╗██╔══██╗██╔══██╗{CYAN}   │")
    print(f"{CYAN}  │{BLUE}  ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║██████╔╝███████║{CYAN}   │")
    print(f"{CYAN}  │{BLUE}  ██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║██╔══██╗██╔══██║{CYAN}   │")
    print(f"{CYAN}  │{BLUE}  ██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝██║  ██║██║  ██║{CYAN}   │")
    print(f"{CYAN}  │{BLUE}  ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝{CYAN}   │")
    print(f"{CYAN}  ├────────────────────────────────────────────────────────┤")
    print(f"{CYAN}  │{WHITE} OWNER   : {YELLOW}Shesro Ginoga{CYAN}         {WHITE}SERVER : {GREEN}ONLINE ●{CYAN}      │")
    print(f"{CYAN}  │{WHITE} CHANNEL : {YELLOW}@NEXORAMods{CYAN}           {WHITE}STATUS : {GREEN}PREMIUM{CYAN}       │")
    print(f"{CYAN}  │{WHITE} DATE    : {WHITE}{tgl}{CYAN}            {WHITE}TIME   : {WHITE}{jam}{CYAN}         │")
    print(f"{CYAN}  └────────────────────────────────────────────────────────┘")

def fungsi_compile():
    banner()
    print(f"\n{WHITE}   [ 主 ] MODULE: AUTO COMPILER C++")
    print(f"{BLUE}   ──────────────────────────────────────────")
    if os.path.exists(f"{BASE_DIR}/hook.cpp"):
        print(f"{YELLOW}   [*] Compiling hook.cpp to libNEXORA.so...")
        cmd = f"clang++ -shared -fPIC -static-libstdc++ -llog -O3 {BASE_DIR}/hook.cpp -o {BASE_DIR}/libNEXORA.so"
        res = os.system(cmd)
        if res == 0:
            print(f"{GREEN}   [ ✔ ] SUCCESS! Library Created.")
        else:
            print(f"{RED}   [ ✘ ] COMPILER ERROR!")
    else:
        print(f"{RED}   [ ✘ ] hook.cpp Missing!")
    input(f"\n{WHITE}   Press Enter to back...")

def dashboard():
    while True:
        banner()
        print(f"\n   {CYAN}01 ❯{WHITE} REPACK SYSTEM       {CYAN}05 ❯{WHITE} UNLOCK PAKS")
        print(f"   {CYAN}02 ❯{WHITE} AUTO INJECT PAK     {CYAN}06 ❯{WHITE} FPS OPTIMIZER")
        print(f"   {CYAN}03 ❯{WHITE} BYPASS SECURITY     {GREEN}07 ❯{WHITE} COMPILE HOOK.CPP")
        print(f"   {CYAN}04 ❯{WHITE} CLEAN GAME LOGS     {RED}00 ❯{WHITE} EXIT TOOL")
        print(f"{BLUE}   ──────────────────────────────────────────")
        c = input(f"\n{YELLOW}   NEXORA_PRO @ USER:~$ {RESET}")
        
        if c == '7' or c == '07': fungsi_compile()
        elif c == '6' or c == '06':
             os.system(f"rm -rf {LOG_PATH}/*")
             print(f"{GREEN}   [ ✔ ] Lag Cleared!{RESET}"); time.sleep(1)
        elif c == '4' or c == '04':
             os.system(f"rm -rf {LOG_PATH}/*")
             print(f"{GREEN}   [ ✔ ] Logs Cleared!{RESET}"); time.sleep(1)
        elif c == '3' or c == '03':
             os.system(f"chmod 555 {PAK_PATH}")
             print(f"{GREEN}   [ ✔ ] Bypass Active!{RESET}"); time.sleep(1)
        elif c == '5' or c == '05':
             os.system(f"chmod 777 {PAK_PATH}")
             print(f"{GREEN}   [ ✔ ] Paks Unlocked!{RESET}"); time.sleep(1)
        elif c == '0' or c == '00': sys.exit()
        else: print(f"{YELLOW}   Invalid Option!{RESET}"); time.sleep(1)

if __name__ == "__main__":
    banner()
    # LOGIN SYSTEM
    key = input(f"\n{YELLOW}   ENTER ACCESS KEY » {RESET}").strip().upper()
    if key == REAL_KEY:
        print(f"{GREEN}   [ ✔ ] ACCESS GRANTED!{RESET}")
        time.sleep(1)
        dashboard()
    else:
        print(f"{RED}   [ ✘ ] WRONG KEY! Contact @NEXORAMods{RESET}")
        sys.exit()
