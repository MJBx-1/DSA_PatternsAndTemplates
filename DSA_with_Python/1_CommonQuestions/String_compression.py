# Question: Write a Python function that performs basic string #compression using the counts of repeated characters

# Input: "aabcccccaaa"
# Output: "a2b1c5a3"


sent="aabcccccaaa"
result=[]
counter=0
prev=sent[0]
for char in sent:
  if char == prev:
    counter+=1
  else:
    result.append(prev)
   
    result.append(str(counter))
    prev=char
    counter=1
result+=[prev,str(counter)]
result="".join(result)
print(result)