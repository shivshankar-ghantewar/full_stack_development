# find many docs
resultmany=collection.find({"name":"ganesh"},{"name":0,"_id":0})   # second dictionary is filter 1-true 0-false 
resultcount=collection.count_documents({"name":"ganesh"},{"name":0,"_id":0})   # second dictionary is filter 1-true 0-false 
print(resultcount)
print(resultmany.count_documents())
for name in resultmany:
    print(name)