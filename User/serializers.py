from io import BytesIO

from django.core.files.base import ContentFile
from rest_framework import serializers
from .services.username_generator import _generate_username
from User.models import UserCustom
from .validators import validate_username
from PIL import Image
from .services.validate_pass_service import validate_pass
class SingnupSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate_email(self, email):
        if UserCustom.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email already exists")
        return email
    def validate_password(self, password):
        validate_pass(password)
        return password
    def create(self, validated_data):
        email = validated_data['email']
        password = validated_data['password']

        user_name= _generate_username(email)
        user =UserCustom.objects.create_user(
            email=email,
            username=user_name,
            password=password
        )
        return user

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    def validate(self, data):
        try:
            user = UserCustom.objects.get(email=data['email'])
        except UserCustom.DoesNotExist:
            raise serializers.ValidationError("User does not exist")
        if not user.check_password(data['password']):
            raise serializers.ValidationError({'message': 'Wrong username or password.'})
        if not user.is_verified:
            raise serializers.ValidationError({'message': 'you are not verified.please verify your email'})
        data['user']=user

        return data

class CompleteProfileSerializer(serializers.ModelSerializer):

    email = serializers.EmailField(allow_blank=True)
    class Meta:
        model = UserCustom
        fields = ('username','email','first_name','last_name','password','password')
        extra_kwargs = {'email': {'required': False},'username':{'required': False},'avatar':{'required': False},'first_name':{'required': True},'last_name':{'required': True},'password': {'write_only': True, 'required': False},}
    def validate_password(self, password):
        validate_pass(password)
        return password
    def validate_username(self,username):
        validate_username(username)
        return username
    def validate_email(self,email):
        if UserCustom.objects.filter(email=email).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("Email already exists")
        return email

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for key, value in validated_data.items():
            setattr(instance, key, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance

class ImageProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserCustom
        fields=['avatar',]
    def validate_avatar(self,value):
        if value is None:
            return value
        try:
            img = Image.open(value)
            img.verify()
        except Exception:
            raise serializers.ValidationError("Invalid image file")

        value.seek(0)
        img = Image.open(value)

        max_pixels = 40_000_000
        if img.size[0] * img.size[1] > max_pixels:
            raise serializers.ValidationError("Invalid image file")

        allowed_formats = ['PNG', 'JPG', 'WEBP', 'JPEG']
        if img.format.upper() not in allowed_formats:
            raise serializers.ValidationError("Invalid image file")

        img = img.convert('RGB')
        img.thumbnail((600, 600))

        buffered = BytesIO()
        img.save(buffered, format='JPEG', quality=75)
        buffered.seek(0)

        return ContentFile(buffered.getvalue(), name='avatar.jpg')


class ResendVerificationEmailSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    def validated_data(self,validated_data):
        try:
            user = UserCustom.objects.get(email=validated_data['email'])
        except UserCustom.DoesNotExist:
            raise serializers.ValidationError("email or password does not wrong")

        if user.is_verified:
            raise serializers.ValidationError("your email is already verified")

        if not user.check_password(validated_data['password']):
            raise serializers.ValidationError("Wrong username or password")

        return validated_data

#
# class RefreshTokenSerializer(serializers.Serializer):
#     refresh = serializers.CharField(allow_blank=True)#برای تست است وگرنه احتیاج ندارد چون از کوکی میگیرد
