import jwt 
from datetime import datetime,timedelta,timezone

algo="HS256"
secret_key="my-secret-key"

payload={"user_id":1,"exp":datetime.now(timezone.utc)+timedelta(minutes=30)}
token =jwt.encode(payload,secret_key,algo)

print(token)

try:
    decoded_data = jwt.decode(
        token,
        secret_key,
        algo
    )

    print(decoded_data)

except jwt.InvalidTokenError:
    print("Invalid token")