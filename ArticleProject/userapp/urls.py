from multiprocessing.resource_tracker import register
from tempfile import template

from django.urls import path


from . import views as user_views



from django.contrib.auth import views as auth_views


urlpatterns=[
    path("logout/",user_views.logout_view,name="logout-page"),
    path("login/",auth_views.LoginView.as_view(
        template_name='userapp/login.html'),name='login-page'),

    path('register/',user_views.register_view,name="register-page"),
    path('profile/',user_views.profile_view,name="profile-page"),

    path('follow/<str:username>/', user_views.follow_user,name='follow-user'),
    path(
    'password-reset/',
    auth_views.PasswordResetView.as_view(
        template_name='userapp/password_reset.html'
    ),
    name='password_reset'
),

path(
    'password-reset/done/',
    auth_views.PasswordResetDoneView.as_view(
        template_name='userapp/password_reset_done.html'
    ),
    name='password_reset_done'
),

path(
    'reset/<uidb64>/<token>/',
    auth_views.PasswordResetConfirmView.as_view(
        template_name='userapp/password_reset_confirm.html'
    ),
    name='password_reset_confirm'
),

path(
    'reset/done/',
    auth_views.PasswordResetCompleteView.as_view(
        template_name='userapp/password_reset_complete.html'
    ),
    name='password_reset_complete'
),


]