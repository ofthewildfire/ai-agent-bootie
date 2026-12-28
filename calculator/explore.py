import os
import glob

print("Current working directory:", os.getcwd())
print("Files in current directory:", os.listdir('.'))

# Search for calculator-related files
for root, dirs, files in os.walk('.'):
    for f in files:
        if 'calc' in f.lower():
            print("Found:", os.path.join(root, f))
