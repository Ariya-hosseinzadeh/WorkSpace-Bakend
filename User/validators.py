import re
from rest_framework import serializers
USERNAME_REGEX = re.compile(r'^[a-zA-Z0-9_-]+$')
def validate_username(value):
    if not USERNAME_REGEX.match(value):
        raise serializers.ValidationError("Username contains invalid characters.")
    return value