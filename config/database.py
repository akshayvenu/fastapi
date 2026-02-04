from pymongo import MongoClient

client = MongoClient("mongodb+srv://akshayvenugopal2002_db_user:24WRrTNnMoeWKJDU@cluster0.thzl87u.mongodb.net/?appName=Cluster0")

db = client.todo_db

collection = db['todo_collection']

