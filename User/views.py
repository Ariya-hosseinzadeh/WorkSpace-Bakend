import os
from django.conf import settings
from rest_framework import status, generics, mixins
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import UserCustom
from .serializers import SingnupSerializer, LoginSerializer, CompleteProfileSerializer, ImageProfileSerializer, \
    ResendVerificationEmailSerializer
from django.urls import reverse
from .services.jwt_serivice import generate_email_verification_token,decode_token
from .services.email_service import send_verification_email
from .services.change_email_service import change_email
from .services.Token_service import TokenService
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
# Create your views here.
class SignupAPIView(APIView):
    permission_classes = (AllowAny,)
    serializer_class = SingnupSerializer
    def post(self, request, *args, **kwargs):
        serialize=SingnupSerializer(data=request.data)
        serialize.is_valid(raise_exception=True)
        user =serialize.save()
        token= generate_email_verification_token(user.id)
        verification_link= request.build_absolute_uri(
            reverse("verify-email",args=[token])
        )
        send_verification_email(user.email,verification_link)
        return Response({'message':'User created.Check your email'},status=status.HTTP_201_CREATED)



class VerifyEmailAPIView(APIView):
    permission_classes = (AllowAny,)
    def get(self,request,token):
        try:
            data=decode_token(token)
            user=UserCustom.objects.get(id=data['user_id'])
            if not user.is_verified:
                user.is_verified = True
                user.save()
                return Response({'message':'you Are verified.'},status=status.HTTP_200_OK)
            else:
                return Response({'message':'User is already verified.'},status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'message':str(e)},status=status.HTTP_400_BAD_REQUEST)

COOKIE_NAME = "refresh_token"
class LoginAPIView(APIView):
    permission_classes = (AllowAny,)
    serializer_class = LoginSerializer
    def post(self,request):
        serializer=LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user =serializer.validated_data['user']
        token=TokenService(user)
        resp=Response({'access_token':token["access_token"],'refresh_token':token["refresh"]},status=status.HTTP_200_OK)#refresh for test in response

        resp.set_cookie(
            key=COOKIE_NAME,
            value=token["refresh"],
            httponly=True,
            secure=not settings.DEBUG,
            samesite='Lax',
            max_age=int(settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds())
        )
        return resp
class RefreshTokenAPIView(APIView):
    permission_classes = (AllowAny,)

    def post(self,request):
        raw=request.COOKIES.get(COOKIE_NAME)
        if not raw:
            return Response({"detail": "Refresh token missing"}, status=status.HTTP_401_UNAUTHORIZED)

        try:
            refresh = RefreshToken(raw)
        except TokenError:
            return Response({"detail": "Invalid refresh token"}, status=status.HTTP_401_UNAUTHORIZED)
        except Exception:
                return Response({"detail": "Invalid token data"}, status=status.HTTP_401_UNAUTHORIZED)

        # Get user (may raise DoesNotExist)
        user_id = refresh.get("user_id")
        try:
            user=UserCustom.objects.get(id=user_id)
        except UserCustom.DoesNotExist:
            return Response({"detail": "User not found"}, status=status.HTTP_401_UNAUTHORIZED)
        # If ROTATE_REFRESH_TOKENS=True and BLACKLIST_AFTER_ROTATION=True:
        # blacklist the current refresh (so it can't be reused).
        try:
            refresh.blacklist()
        except Exception:
        # If blacklist app is not configured or token not blacklistable, ignore
            pass
        # Issue fresh tokens
        token=TokenService(user)
        resp = Response({'access_token': token["access_token"]}, status=status.HTTP_200_OK)

        resp.set_cookie(
            key=COOKIE_NAME,
            value=token["refresh"],
            httponly=True,
            secure=not settings.DEBUG,
            samesite='Lax',
            max_age=int(settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds())
        )
        return resp
class LogoutAPIView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        raw = request.COOKIES.get(COOKIE_NAME)
        if raw:
            try:
                refresh = RefreshToken(raw)
                refresh.blacklist()
            except Exception:
                pass

        resp = Response({"detail": "Logged out"}, status=status.HTTP_200_OK)
        resp.delete_cookie(COOKIE_NAME)
        return resp
class CompleteProfileView(APIView):
    #permission_classes = [IsAuthenticated,]
    permission_classes = (AllowAny,)
    serializer_class=CompleteProfileSerializer
    def put(self,request):
        # obj=UserCustom.objects.get(user_id=request.user.id)
        user_obj = UserCustom.objects.get(id=3)
        serializer=CompleteProfileSerializer(user_obj,data=request.data)
        if serializer.is_valid():
            new_email=serializer.validated_data['email']
            change_email(request,new_email,user_obj)
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)

        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class ImageProfileGenerationAPIView(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView
):
    permission_classes = (AllowAny,)
    serializer_class = ImageProfileSerializer
    queryset = UserCustom.objects.all()

    def get_object(self):
        # در حالت واقعی باید request.user.id باشد
        return UserCustom.objects.get(id=3)

    # GET  → return avatar data
    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    # PUT → update avatar
    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    # DELETE → delete avatar safely
    def delete(self, request, *args, **kwargs):
        user = self.get_object()

        if user.avatar:
            user.avatar.delete(save=True)

        return Response(status=status.HTTP_204_NO_CONTENT)

class ResendEmailVerificationApiView(APIView):
    permission_classes = (AllowAny,)
    serializer_class = ResendVerificationEmailSerializer
    def post(self,request):
        #for test
        user=UserCustom.objects.get(id=3)
        serializer=ResendVerificationEmailSerializer(user,data=request.data)
        if serializer.is_valid():
            token=generate_email_verification_token(user.id)
            verify_link=request.build_absolute_uri(
            reverse("verify-email",args=[token])
        )
            send_verification_email(user.email,verify_link)
            return Response({'message':'Email has been sent.'},status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
