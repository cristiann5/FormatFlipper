import os
import subprocess
from PIL import Image
from pathlib import Path

# Start-Up

banner = r"""
    ____                    __  ____         
   / __/__  ______ _  ___ _/ /_/ __ _(_)__  ___  ___ ____
  / _// _ \/ __/  ' \/ _ `/ __/ _// / / _ \/ _ \/ -_) __/
 /_/  \___/_/ /_/_/_/\_,_/\__/_/ /_/_/ .__/ .__/\__/_/   
                                    /_/  /_/            
"""
print(banner)

# Inputs

file_path = input("Choose the file you want to convert (Path) and to exit type 'exit': ").strip().strip("\"'")

if file_path == "exit":
    exit()

mode = input("""Type the Number of the format that you need;
1. JXL (Lossless)
2. JXL (Lossy)
3. JPEG
4. PNG
5. WEBP
6. PDF
Again, to exit type 'exit': """)

name_choice = input("Choose your file name (please put the file format extension too): ")


# Conversion

if mode == "1":
    subprocess.run(["cjxl", file_path, name_choice, "-e", "9", "-d", "0"])
elif mode == "2":
    subprocess.run(["cjxl", file_path, name_choice, "-e", "8", "-d", "1"])
elif mode == "3":
   with Image.open(file_path) as image:
    image.convert("RGB").save(name_choice, quality=90)
elif mode == "4":
   with Image.open(file_path) as image:
    image.convert("RGBA").save(name_choice, quality=100)
elif mode == "5":
   with Image.open(file_path) as image:
    image.convert("RGBA").save(name_choice, quality=100)
elif mode == "6":
   with Image.open(file_path) as image:
    image.convert("RGB").save(name_choice, quality=100)
elif mode == "exit":
    exit()

output_path = Path.cwd()

if output_path.is_file:
    print(f"Done! {name_choice} is saved in {output_path}! :)")
else:
    print("Sadly the conversion didn't work :(")