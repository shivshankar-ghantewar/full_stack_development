
import pymongo

if __name__=="__main__":
    print("welcome to pymongo")
    client=pymongo.MongoClient("mongodb://localhost:27017/")
    print(client)
    db=client['seconddb']    # connect to database
    collection=db['mysecondcollection']   # connect to collection
    showcollection=db.list_collection_names()  # show collection
    print(showcollection)

# show databases
alldatabases=client.list_database_names()
print(alldatabases)



    # student1={'name':"pravin",'marks':50}
    # collection.insert_one(student1)

    # fortunecloud=[
    #     {"name":"gaurav","course":"python","fees":35000},
    #     {"name":"gautam","course":"java","fees":30000},
    #     {"name":"ganesh","course":"python","fees":35000},
    #     {"name":"shailesh","course":"react","fees":45000},
    # ]

# # custom id 
#     fortunecloud=[
#         {"_id":1,"name":"gaurav","course":"python","fees":35000},
#         {"_id":2,"name":"gautam","course":"java","fees":30000},
#         {"_id":3,"name":"ganesh","course":"python","fees":35000},
#         {"_id":4,"name":"shailesh","course":"react","fees":45000},
#     ]

#     collection.insert_many(fortunecloud)



# # find a document 
# resultone=collection.find_one({"name":"shailesh"})
# print(resultone)

# # count of items
# resultone=collection.count_documents({"name":"shailesh"})
# print(resultone)


# # find many docs
# resultmany=collection.find({"course":"python"},{"_id":0}).limit(2)   # second dictionary is filter 1-true 0-false  
# for name in resultmany:
#     print(name)



# # update document
# collection.update_one({"name":"gaurav"},{'$set':{"fees":50000}})  # update many
# m_count=collection.update_many({"name":"ganesh"},{'$set':{"course":"data science"}})  # update first one
# print(m_count.modified_count)   # count modified values

# # find many docs
# resultmany=collection.find({"name":"ganesh"},{"_id":0}).limit(4)   # second dictionary is filter 1-true 0-false  
# for name in resultmany:
#     print(name)

# delete one 
del_one=collection.delete_one({"name":"pravin"})  
print(del_one)  


#delete many
del_many=collection.delete_many({"name":"gautam"})
print(del_many.deleted_count)
print(del_many)

# comparasion operator


# greater than
print("greater")
greater=collection.find({"fees":{"$gt":40000}})
for fees in greater:
    print(fees)


# lesser than
print("lesser than")
lesser=collection.find({"fees":{"$lt":40000}})
for les in lesser:
    print(les)


# greater than equal
print("greater than equal")
greaterequal=collection.find({"fees":{"$gte":40000}})
for gte in greaterequal:
    print(gte)

# lesser than equal
print("lesser than equal")
lesserequal=collection.find({"fees":{"$lte":40000}})
for lte in lesserequal:
    print(lte)


# in => find values
print("in")
matched=collection.find({"fees":{"$in":[45000,35000]}})
for f in matched:
    print(f)

# nin => find values not in
print("not in")
matched_not=collection.find({"fees":{"$nin":[45000,35000]}})
for mt in matched_not:
    print(mt)


# not equal
print("equal")
equal=collection.find({"fees":{"$eq":45000}})
for e in equal:
    print(e)

# not equal
print("not equal")
notequal=collection.find({"fees":{"$ne":45000}})
for ne in notequal:
    print(ne)

 





