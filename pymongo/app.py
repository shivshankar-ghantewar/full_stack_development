
import pymongo

if __name__=="__main__":
    print("welcome to pymongo")
    client=pymongo.MongoClient("mongodb://localhost:27017/")
    print(client)
    db=client['seconddb']
    collection=db['mysecondcollection']
    student1={'name':"pravin",'marks':50}
    collection.insert_one(student1)