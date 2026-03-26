import os
import secrets
from itsdangerous import URLSafeSerializer
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY', 'dev_secret')
ADMIN_TOKEN = os.getenv('ADMIN_TOKEN', 'admin-token')

serializer = URLSafeSerializer(SECRET_KEY, salt='booking-salt')

def create_booking_token():
    raw = secrets.token_urlsafe(24)
    token = serializer.dumps({'t': raw})
    return token

def validate_admin_token(token: str) -> bool:
    return token == ADMIN_TOKEN
