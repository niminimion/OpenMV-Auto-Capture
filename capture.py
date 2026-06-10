import pyautogui
import time
import keyboard
import tkinter as tk

# Configuration
intervalle = 3
is_running = False

# Initialisation de l'interface graphique (GUI)
root = tk.Tk()
root.overrideredirect(True)
root.attributes("-topmost", True)
root.attributes("-alpha", 0.8)
root.configure(bg='black')

screen_width = root.winfo_screenwidth()
# Size 200x120, position near top-right corner
root.geometry(f"200x120+{screen_width - 700}+50")

label = tk.Label(root, text="", font=("Arial", 60, "bold"), fg="#00FF00", bg="black")
label.pack(expand=True)
root.withdraw() # Hide window on initial state

def toggle_capture(e):
    global is_running
    is_running = not is_running
    if is_running:
        print("\nDemarrage ! (Script active)")
    else:
        print("\nPause ! (Script en pause)")

def decrease_interval(e):
    global intervalle
    if intervalle > 1:
        intervalle -= 1
        print(f"\n[-] Temps reduit : {intervalle} sec")
    else:
        print(f"\n[!] Minimum atteint : {intervalle} sec")

def increase_interval(e):
    global intervalle
    if intervalle < 5:
        intervalle += 1
        print(f"\n[+] Temps augmente : {intervalle} sec")
    else:
        print(f"\n[!] Maximum atteint : {intervalle} sec")

# Keyboard shortcuts
keyboard.on_press_key("F9", toggle_capture)
keyboard.on_press_key("left", decrease_interval)   # Left arrow decreases interval
keyboard.on_press_key("right", increase_interval)  # Right arrow increases interval

print("Script pret.")
print("Appuyez sur [ F9 ] pour demarrer ou mettre en pause.")
print("Appuyez sur [ <- ] ou [ -> ] pour ajuster le temps (1 a 5 sec).")
print("Appuyez sur [ Ctrl+C ] dans ce terminal pour quitter.")
print("--------------------------------------------------")

try:
    while True:
        # Keep Tkinter interface updated
        root.update()
        
        if is_running:
            root.deiconify() # Afficher la fenetre
            
            # Countdown synchronized with current interval
            for i in range(intervalle, 0, -1):
                if not is_running:
                    break # If F9 is pressed, stop immediately
                
                label.config(text=str(i))
                root.update()
                
                # Split each second into 0.1 second blocks for responsive F9 pause
                for _ in range(10):
                    if not is_running:
                        break
                    time.sleep(0.1)
                    root.update()
            
            if is_running:
                # Countdown finished, trigger screenshot
                label.config(text="SAVE")
                root.update()
                print("Simulation : Ctrl + Shift + S")
                pyautogui.hotkey('ctrl', 'shift', 's')
                
                # Slight pause for 0.5 seconds to display SAVE text
                for _ in range(5):
                    if not is_running:
                        break
                    time.sleep(0.1)
                    root.update()
        else:
            root.withdraw() # Cacher la fenetre
            time.sleep(0.1)

except KeyboardInterrupt:
    print("\nArret complet.")
    root.destroy()