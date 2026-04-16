import os
import struct

def make_pak():
    # Folder input
    input_dir = os.path.expanduser("~/NEXORA_TOOL/downloads/ShooterGame")
    output_pak = os.path.expanduser("~/NEXORA_TOOL/NEXORA_MINI_OBB.pak")
    
    if not os.path.exists(input_dir):
        print("\033[91m[!] Folder ShooterGame tidak ditemukan!\033[0m")
        return

    print("\033[96m[*] Membangun Header Unreal Engine 4 PAK...")
    
    with open(output_pak, 'wb') as pak:
        # Header PAK UE4 (Simpel Version untuk Mini OBB)
        pak.write(struct.pack('<I', 0x5A6F12E1)) # Magic Number PAK
        pak.write(struct.pack('<I', 4))          # Version 4
        
        for root, dirs, files in os.walk(input_dir):
            for file in files:
                f_path = os.path.join(root, file)
                print(f"\033[92m[+] Injecting: {file}\033[0m")
                with open(f_path, 'rb') as f:
                    pak.write(f.read())
        
        # Footer PAK
        pak.write(b'\x00' * 32)
        print(f"\n\033[92m[✔] BERHASIL! File jadi: {output_pak}\033[0m")

if __name__ == "__main__":
    make_pak()
