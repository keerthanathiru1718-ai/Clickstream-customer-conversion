import subprocess
import os
import sys

log_file = os.path.join(os.getcwd(), 'subprocess_debug.txt')

with open(log_file, 'w') as f:
    f.write(f"Working Directory: {os.getcwd()}\n")
    f.write(f"Python Executable: {sys.executable}\n")
    f.write("-" * 20 + "\n")
    
    commands = [
        ['python', '--version'],
        ['pip', '--version'],
        ['streamlit', '--version'],
        ['where', 'python'],
        ['where', 'streamlit'],
        ['pip', 'show', 'streamlit']
    ]
    
    for cmd in commands:
        f.write(f"Running: {' '.join(cmd)}\n")
        try:
            output = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
            f.write(output + "\n")
        except Exception as e:
            f.write(f"FAILED: {str(e)}\n")
        f.write("-" * 20 + "\n")
