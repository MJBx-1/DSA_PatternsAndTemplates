# wrint a program to find first non repeating character
#EX: Input: "swiss"
#    Output: "w"

#approach 1:

str="swwiiss"
visited=[]
result=[]
for character in str:
  if character not in visited:
    visited.append(character)
    result.append(character)
  else:
    if character in result:
      result.remove(character)
if result:
  print(result[0])
else:
  print(None)
