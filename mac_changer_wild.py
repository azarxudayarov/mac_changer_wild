print('welcome Azar tools')

import subprocess
import optparse

def get_user_input():
    c=optparse.OptionParser()
    c.add_option('-i', '--interface', dest="interface", help="please input interface")
    (my_inter,args) = c.parse_args()
    return my_inter

def mac_changer(interface):
    subprocess.call(["macchanger",interface,  "-r"])


a = get_user_input()
if a.interface:
    while True:
       mac_changer(a.interface)
else:
   print("Please provide interface with -i option, example: python3 script.py -i eth0")
