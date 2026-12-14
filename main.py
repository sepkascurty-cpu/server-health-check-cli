import random
import getpass
import os
import sys
from datetime import datetime

anP="\033[37m"
anR="\033[31m"
anY="\033[33m"
anG="\033[32m"

def userlog():

  while True:
    users="admin"
    passwd="admin"

    print(f"{anG}INPUT YOUR KREDENSIAL")
    print()

    user_in=input(f"{anP}USERNAME:")
    user_pass=getpass.getpass(f"{anP}PASSWORD:")

    if user_in == users and user_pass == passwd:
      print(f"WELCOME {user_in}")
      dictionary()
    elif user_in != users and user_in != passwd:
      print("USER OR PASSWORD IS WRONG")
      break

def dictionary():
  print(f"{anG}===WELCOME HEALTH CEK===")
  print()

  while True:

    log_stat=(["offline","online","maintance"])
    service_in={
      "web-prod-01":random.choice(log_stat),
      "db-main":random.choice(log_stat),
      "cache-redis":random.choice(log_stat),
    }

    cpu_info=random.randint(1,100)
    user_ne=input(f"{anP}ENTER A KEYWORD:").strip().lower()
    vldtion=service_in.get(user_ne)

    rp_mtake=user_ne.replace("=","-").replace(" ","-").replace("_","-").strip().lower()
    tz=datetime.now()

    if user_ne in service_in:
      print(f"STATUS OF {user_ne} IS {vldtion} {cpu_info}%")
      if cpu_info >= 80:
        print(f"{anR}[!!]CRITICAL")
        savein=f"critical_save/CRITICAL{tz.strftime("%Y-%m-%d_%H-%M-%S")}.md"
        message=(f"{tz.strftime("%Y-%m-%d_%H-%M-%S")} {user_ne} {cpu_info}%\n")
        with open(savein,"a") as file:
          file.write(message)
        print(f"{anY}STATUS {vldtion} SAVE IN {savein}")
      elif cpu_info >= 50:
        print(f"{anY}[!]WARNING")
      elif cpu_info < 50:
        print(f"{anG}[✓]NORMAL")
    elif user_ne == "exit" or user_ne == "close":
      print(f"{anG}PLEASE COME BACK ANOTHER TIME")
      return False

userlog()
