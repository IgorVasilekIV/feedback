from dotenv import load_dotenv; from os import getenv
load_dotenv()

CHAT_ID = int(getenv("CHAT_ID"))
OWNER_ID = int(getenv("OWNER_ID"))