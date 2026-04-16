import os
import time

def clear():
    os.system('clear')

def banner():
    print("\033[96m")
    print("N   N  EEEE  X   X  OOOO  RRRR   AAAA")
    print("NN  N  E      X X  O    O R   R  A  A")
    print("N N N  EEEE    X   O    O RRRR   AAAA")
    print("N  NN  E      X X  O    O R R    A  A")
    print("N   N  EEEE  X   X  OOOO  R  R   A  A")
    print("\033[92m      WELCOME TO NEXORA MODS PROJECT V1.0")
    print("\033[97m---------------------------------------------------")
    print("\033[93mOwner : \033[92mShesro Ginoga")
    print("\033[97m---------------------------------------------------")

def menu():
    clear()
    banner()
    print("\033[94m[1] \033[97mREPACK OBB (.pak)")
    print("\033[94m[2] \033[97mMODDING ESP (AIDE)")
    print("\033[94m[3] \033[97mCLEAN PROJECT FOLDER")
    print("\033[91m[0] \033[97mEXIT")
    print("\033[97m---------------------------------------------------")
    
    choice = input("\033[93mPilih Menu > \033[97m")
    
    if choice == '1':
        print("\033[92m[*] Menyiapkan proses Repack OBB...")
        time.sleep(2)
        # Nanti kita isi perintah repack di sini
        input("\n\033[93mTekan Enter untuk kembali...")
        menu()
    elif choice == '2':
        print("\033[92m[*] Membuka Workspace ESP (C++)...")
        time.sleep(2)
        input("\n\033[93mTekan Enter untuk kembali...")
        menu()
    elif choice == '3':
        print("\033[91m[*] Membersihkan file sampah...")
        time.sleep(2)
        print("\033[92m[+] Berhasil dibersihkan!")
        time.sleep(1)
        menu()
    elif choice == '0':
        print("\033[96mSampai jumpa, Shesro!")
        exit()
    else:
        print("\033[91m[!] Pilihan salah!")
        time.sleep(1)
        menu()

if __name__ == "__main__":
    menu()

