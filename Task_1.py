with open("merged.txt","r") as f:
    text = f.read()
    #count lines
    lines_count = len(text.splitlines())
    
    
    #count word
words_count = len(text.split())

#count characters
chrs_count = len(text)

print(f"Total lines:{lines_count}")
print(f"Total Words:{words_count}")
print(f"Total character:{chrs_count}")