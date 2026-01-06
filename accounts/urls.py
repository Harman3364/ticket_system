from django.urls import path, include
from .views import  RegisterView, VerifyOTPView, LoginView,ForgotPasswordRequestView, ResetPasswordView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),
     path('forgot-password/', ForgotPasswordRequestView.as_view(), name='forgot-password'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset-password'),
    # path('edit-profile/', UserUpdateView.as_view(), name='edit-profile'),
    
    path('login/', LoginView.as_view(), name='login'),]