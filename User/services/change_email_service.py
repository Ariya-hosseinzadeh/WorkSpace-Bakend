from django.urls import reverse
from rest_framework import status
from rest_framework.response import Response

from User.services.email_service import send_verification_email
from User.services.jwt_serivice import generate_email_verification_token


def change_email(request,new_email,user):

    if not new_email or new_email == user.email:
        return user.email

    user.email = new_email
    user.is_verified = False
    user.save()


    token = generate_email_verification_token(user.id)
    verification_link = request.build_absolute_uri(
            reverse("verify-email", args=[token])
        )
    send_verification_email(user.email, verification_link)

    return user.email