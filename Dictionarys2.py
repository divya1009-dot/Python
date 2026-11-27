test_dict={'class':2,'code':2,'music':1,'language':2}
k=2
print("original dictionary",test_dict)
result=0
for i in test_dict:
    if test_dict[i]==k:
        result+=1
print('k is used'+str(result))