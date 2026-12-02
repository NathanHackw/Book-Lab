import numpy as np
import seaborn as sea
import matplotlib.pyplot as plt
def remove_punctuation(line):
    line = line.replace("—"," ").replace("-"," ").replace("."," ")
    line = line.replace(","," ").replace(";"," ").replace("?"," ")
    line = line.strip("\'").replace(":", " ")
    line = line.replace('“'," ").replace('”'," ").replace("‘"," ")
    line = line.replace(")"," ").replace("("," ").replace("\""," ").replace("!"," ")
    return line

vocab = list()
fhand = open('75918-0.txt',"r", encoding='utf-8')
for line in fhand:
    line = remove_punctuation(line)
    
    pieces = line.split()
    
    word_list = [i.lower() for i in pieces]

    for word in word_list:
        vocab.append(word)

word_set = set(vocab)
count = 0

for word in word_set:
    print(word)
    count+=1
    if count > 40: break
print("Total words in the book = ", len(vocab))
print("Number of distinct words = ", len(word_set))

assert len(word_set) < len(vocab)

total = len(vocab)
vocab_used = len(word_set)
sea.scatterplot(x = total, y = vocab_used)
plt.show()
