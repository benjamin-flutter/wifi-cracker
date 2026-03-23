import sys
import scanner
import cracker
from file_manager import save_credentials

def main_menu():
    print("\n" + "="*30)
    print("  WIRK 2.0 - Wireless Crack CLI")
    print("="*30)
    print("1. Scan for Networks")
    print("2. Attempt Crack (Dictionary Attack)")
    print("3. Exit")
    
    choice = input("\nSelect an option: ")
    
    if choice == "1":
        # Note: On Windows, Scapy might fail here. 
        # I'll add a 'fallback' tip below.
        interface = "Wi-Fi" 
        scanner.start_scan(interface)
        main_menu()

    elif choice == "2":
        target = input("Enter SSID to crack: ")
        wordlist = "passwords.txt"
        
        found_pass = cracker.crack_wifi(target, wordlist)
        
        if found_pass:
            save_credentials(target, found_pass)
        else:
            print("[!] Crack failed. Try a different wordlist.")
        main_menu()

    elif choice == "3":
        print("Exiting...")
        sys.exit()
    else:
        print("Invalid choice.")
        main_menu()

if __name__ == "__main__":
    main_menu()