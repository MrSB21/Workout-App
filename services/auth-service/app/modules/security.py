import bcrypt
import jwt
import datetime


############################################
###  should move the credintials to .env ###  
###                                      ###
ALGORITHM = 'HS256'
SECRET_KEY = 'THISISANIMPORTANTKEYWESHOULDKEEPTHISSAF3'  
###


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt).decode()

def check_password(plain_pass: str, hashed_pass: str) -> bool:
    return bcrypt.checkpw(plain_pass.encode(), hashed_pass.encode())

def create_token(user_id: str):
    access_token_ttl = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=2)
    refresh_token_ttl = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=7)

    access_token = jwt.encode({"sub": user_id, "exp": access_token_ttl}, SECRET_KEY, algorithm=ALGORITHM)
    refresh_token = jwt.encode({"sub": user_id, "exp": refresh_token_ttl}, SECRET_KEY, algorithm=ALGORITHM)

    return {
        'access_token':access_token,
        'refresh_token':refresh_token
    }

def renew_token(refresh_token):
    try:
        payload = jwt.decode(refresh_token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")

        if not user_id:
            raise ValueError("Refresh Token is not Valid! : Missing user_id")
        
        access_token_ttl = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=2)
        access_token = jwt.encode({"sub": user_id, "exp": access_token_ttl}, SECRET_KEY, algorithm=ALGORITHM)

        return {
            "access_token": access_token
        }
    except jwt.ExpiredSignatureError:
        raise ValueError("Refresh token is expired")
    except jwt.InvalidTokenError:
        raise ValueError("Refresh Token is not Valid!")