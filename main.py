import subprocess

files = ["5_1.py", "5_2.py", "5_3.py"]

for file in files:
    subprocess.run(["python", file])