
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



# update document
collection.update_one({"name":"gaurav"},{'$set':{"fees":50000}})  # update many
m_count=collection.update_many({"name":"ganesh"},{'$set':{"course":"data science"}})  # update first one
print(m_count.modified_count)   # count modified values

# find many docs
resultmany=collection.find({"name":"ganesh"},{"_id":0}).limit(4)   # second dictionary is filter 1-true 0-false  
for name in resultmany:
    print(name)




