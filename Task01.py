# step 1: create first file
with open ("file1.txt","w") as f1:
    f1.write("Hello,this is file1.\nIt has two lines.")
    # step2: create second file
with open ("file2.txt","w") as f2:
    f2.write("Hello,this is file2.\nIt has two lines.")
    # step 3: merg both files into merg.txt
    
with open("file1.txt","r") as f1, open("file2.txt", "r") as f2,open("merged.txt","w")as mf:
        mf.write(f1.read())
        mf.write("\n")    # to separate content
        mf.write("f2.read()")
        
print("file merged successfully into merged.txt")
    