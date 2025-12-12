import jwt
import datetime
from django.conf import settings
def generate_email_verification_token(user_id:int):
    payload = {
        "user_id":user_id,
        "iat":datetime.datetime.now(datetime.timezone.utc),
        "exp":datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(minutes=30)
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")
def decode_token(token: str):
    return jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])