import re
from rest_framework import serializers
USERNAME_REGEX = re.compile(r'^[@,$,!,*,#,%,_]+[A-Z]+[a-z]+[0-9]+$')
def validate_pass(value):
    if not USERNAME_REGEX.match(value):
        raise serializers.ValidationError("your password must contain only letters, numbers, capitalize,character[@,$,!,*,#,%,_].")
    return value