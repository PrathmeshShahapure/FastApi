from pwdlib import PasswordHash

password_hash= PasswordHash.recommended()

user={}

def register(username:str,password:str):

    hashed_password=password_hash.hash(password)
    user[username]=hashed_password

    return "User Register Successfully"

def login(username:str,password:str):
    stored_hash=user.get(username)

  
    if stored_hash is None:
        return "User not found"

    is_valid = password_hash.verify(password, stored_hash)

    if not is_valid:
        return "Invalid password"

    return "Login successful"


print(register("prath", "prath123"))

print(login("prath", "prath123"))

print(login("prath", "wrong123"))