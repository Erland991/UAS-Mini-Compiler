import subprocess
import sys
import os

def make_executable():
    # Use PyInstaller to make a single-file executable for cli.py
    cmd = [sys.executable, '-m', 'PyInstaller', '--onefile', 'cli.py']
    print('Running:', ' '.join(cmd))
    subprocess.check_call(cmd)

if __name__ == '__main__':
    make_executable()
