import sys

# check if argument is given
if len(sys.argv) > 1 :
    filename= sys.argv[1]
    print("Filename given:", filename)
else:
    print("No filename provided!")    