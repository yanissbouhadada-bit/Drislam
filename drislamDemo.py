# الرحيم الرحمان الله بسم
# importing the libraries
import sys
import os
import time
from rich.progress import track
from rich import print
# -----------------------------------
sys.stdout.reconfigure(encoding="utf-8")

print("---------------------------------created in ramdan 2026--------------------")
time.sleep(2)
os.system("cls" if os.name == "nt" else "clear")
print("---------------------------------by yaniss bouhadada-----------------------")
time.sleep(2)
os.system("cls" if os.name == "nt" else "clear")
print("------------------------------this app made in algeria---------------------")
time.sleep(2)
os.system("cls" if os.name == "nt" else "clear")
print("---------------------------note : this project is demo---------------------")
time.sleep(2)
os.system("cls" if os.name == "nt" else "clear")
print("laoding...")
for i in track(range(10)):
    output = "[white]laoding...[/green]"
    time.sleep(0.2)
os.system("cls" if os.name == "nt" else "clear")
print("Welcome to decision rule app")
print("this app created for upgrade your faith to allah or returning to the islam")
print("after committing an act of disbelief or error is a grave sin")

run = True

while run:
    print("1 - eating in ramadan before the sunset")

    cause = input("insert this act : ")
    if cause == "1":
        print("A - intentionally")
        print("B - by mistake")
        c1 = input("how did you eat : ")
        if c1 == "a":
            print("this act : it does not invalidate the fast")
            print("[green]bonus+[/green] : according to the words of the messenger of allah : { whoever forgets")
            print(" while fasting and eats or drinks should complete his fast , for it is only")
            print("allah who has fed and given him drink }")
            print("this is a little demo test of the full application and the beta is realesed in { coming soon }")
            q = input("do you want to retry [y/n]: ")
            if q == "y":
                os.system("cls" if os.name == "nt" else "clear")
                pass
            elif q == "n":
                run = False
        elif c1 == "b":
            print("this act : it invalidate the fast and it is a sin and a major sin")
            print("the person who breaks the fast must sincerely repent , fell remorse , and")
            print("make up the missed days , if the breaking of the fast was throught sexuel intercourse , a")
            print("severe expiation is required (freeing a slave , fasting for two consecutive months , or")
            print("feeding 60 poor people")
            print("this is a little demo test of the full application and the beta is realesed in { coming soon }")
            q = input("do you want to retry [y/n]: ")
            if q == "y":
                os.system("cls" if os.name == "nt" else "clear")
                pass
            elif q == "n":
                run = False
