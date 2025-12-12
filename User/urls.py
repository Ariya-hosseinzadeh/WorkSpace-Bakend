from django.urls import path

from .serializers import ResendVerificationEmailSerializer
from .views import *

urlpatterns = [
    path('sign-up/', SignupAPIView.as_view(), name="signup"),
    path('verify-email/<str:token>/', VerifyEmailAPIView.as_view(), name="verify-email"),
    path('login/',LoginAPIView.as_view(), name="login"),
    path('complete-profile/',CompleteProfileView.as_view(), name="complete-profile"),
    path('image-profile/',ImageProfileGenerationAPIView.as_view(), name="image-profile"),
    path('resent-verify/',ResendEmailVerificationApiView.as_view(), name="resent-verify"),
path("login/", LoginAPIView.as_view(), name="login"),
    path("token/refresh/", RefreshTokenAPIView.as_view(), name="token-refresh"),
    path("logout/", LogoutAPIView.as_view(), name="logout"),

]