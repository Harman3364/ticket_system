from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User

class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['email', 'name']

    def create(self, validated_data):
        validated_data['password'] = str(random.randint(19429838,98129838192))
        user = User.objects.create_user(**validated_data)
        user.generate_otp()
        print('xxxx otp xxxxxx')
        print(user.otp)
     
        return user
    
    
class OTPVerifySerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)

    def validate(self, data):
        try:
            user = User.objects.get(email=data['email'], otp=data['otp'])
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid OTP or email.")
        user.is_verified = True
        # user.otp = None
        user.save()
        refresh = RefreshToken.for_user(user)

        return {"message": "User verified successfully.", "refresh": str(refresh),
            "access": str(refresh.access_token),}
        
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(email=data['email'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Invalid credentials.")
        if not user.is_verified:
            raise serializers.ValidationError("Please verify your email using OTP.")
        return user
    
    
# ================================
# Forgot Password Serializers
# ================================

class ForgotPasswordRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()    

    def validate(self, data):
        try:
            user = User.objects.get(email=data['email'])
        except User.DoesNotExist:
            raise serializers.ValidationError("No user found with provided name and email.")

        user.generate_otp()
        user.save()

    

        print('Sending Forgot Password OTP:', user.otp)  # For debug/testing
        return {"message": "OTP sent to registered email."}

class ResetPasswordSerializer(serializers.Serializer):
    new_password = serializers.CharField(write_only=True)
    print(" ENter the number  of person ")

    def validate(self, data):
        try:
            user = User.objects.get( otp=data['otp'])
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid OTP or email.")

        user.set_password(data['new_password'])
        user.otp = None
        user.save()
        refresh = RefreshToken.for_user(user)
        return {"message": "Password reset successful.","refresh": str(refresh),
            "access": str(refresh.access_token),}

