from rest_framework_simplejwt.tokens import RefreshToken


def TokenService(user):
    refresh = RefreshToken.for_user(user)
    return {
        "access_token": str(refresh.access_token),
        "refresh": str(refresh),
    }

