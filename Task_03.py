import os 
#current working directory
current_dir = os.getcwd()
 # loo through all files in current dir....
for file in os.listdir(current_dir):
    if file.endswith(".py"):          #check for .py files
        size = os.path.getsize(file)    #get file size
    print(f"{file} - {size} bytes")