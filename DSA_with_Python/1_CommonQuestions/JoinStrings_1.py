#write a Programm to join two string alternatively 
#Ex "Hello","World123"="HWeolrldo123"
#Approach_1:        
str1="thisIsGood"
str2="ForMe"

counter=0
result=''
while counter<len(str1)and counter<len(str2):
  result+=str1[counter]
  result+=str2[counter]
  counter+=1
result+=str1[len(str2):]+str2[len(str1):]

print(f'result of approach_1:{result}')

#Approach_2:

result="".join(a+b for a,b in zip(str1,str2)) + str1[len(str2):]+str2[len(str1):]
print(f'result of approach_2:{result}')

