import re

from User.models import UserCustom


def normalize_username(username):
    username = username.lower()
    username = username.replace(' ', '_')
    username = re.sub(r'[^a-z0-9_-]', "", username)
    return username or 'user'

def _generate_username(email:str):

    email_base = email.split('@')[0]
    email_base = email_base[:24]
    base_username =normalize_username(email_base)
    if not UserCustom.objects.filter(username=base_username).exists():
        return base_username
    suffix=1
    new_username = f'{base_username}{suffix}'
    while UserCustom.objects.filter(username=new_username).exists():
        suffix+=1
        new_username=f"{base_username}{suffix}"
    return new_username