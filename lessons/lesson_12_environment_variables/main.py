import os 
from dotenv import load_dotenv
load_dotenv()

key=os.getenv("SECRET_KEY")
print(key)
