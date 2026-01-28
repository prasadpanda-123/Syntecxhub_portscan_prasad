import socket
import subprocess
import sys
from datetime import datetime

subprocess.call('clear', shell=True)

remoteserver = input("Enter a remote host to scan: ")
remoteserverip = socket.gethostbyname(remoteserver)
print("-" * 60)
print("Please wait, scanning remote host", remoteserverip)
print("-" * 60)

t1 = datetime.now()
try:
    for port in range(1, 1025):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)
        result = sock.connect_ex((remoteserverip, port))
        if result == 0:
            print("Port {}: Open".format(port))
        sock.close()
except KeyboardInterrupt:
    print("\nExiting program.")
    sys.exit()
except socket.gaierror:
    print("Hostname could not be resolved. Exiting.")
    sys.exit()
except socket.error:
    print("Couldn't connect to server. Exiting.")
    sys.exit()
t2 = datetime.now()
total = t2 - t1
print("Scanning completed in: ", total)
