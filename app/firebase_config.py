import firebase_admin
from firebase_admin import credentials, firestore

cred = credentials.Certificate("skincare-expert-system-firebase-adminsdk-fbsvc-fa583c0b92.json")

if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

db = firestore.client()