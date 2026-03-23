from pathlib import Path

def save_credentials(ssid, password):
    """
    Saves the cracked WiFi credentials to a file on the user's Desktop.
    """
    # Dynamically find the Desktop path
    desktop_path = Path.home() / "Desktop" / "cracked_wifi.txt"
    
    content = f"WiFi Name: {ssid}\nPassword: {password}\n"
    content += "-" * 20 + "\n"

    try:
        # 'a' means append, so we don't overwrite previous finds
        with open(desktop_path, "a") as f:
            f.write(content)
        print(f"[+] Successfully saved {ssid} credentials to {desktop_path}")
    except Exception as e:
        print(f"[!] Error saving to file: {e}")

# Test it
if __name__ == "__main__":
    save_credentials("Redmi 15", "TestPassword123")