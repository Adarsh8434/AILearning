import os


START_SEQUENCE = "\033[90m" #ANSII escape code  for gray text
END_SEQUENCE="\033[0m" #ANSII escape code for reset text color
def log(text):
    if os.getenv("DEBUG")=="TRUE":
        print(f" {START_SEQUENCE}{text}{END_SEQUENCE}")
