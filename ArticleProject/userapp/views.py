from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from .forms import UserRegistrationForm, ProfileUpdateForm, UserUpdateForm

from django.shortcuts import get_object_or_404

from .models import Follow


def logout_view(request):
    logout(request)
    return render(request, 'userapp/logout.html')


def register_view(request):
    if request.method=='POST':
        form=UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            username=request.POST.get('username')
            messages.success(request,f"Account has been created successfully")
            return redirect('login-page')
        else:
            username=request.POST.get('username')
            messages.warning(request,f'Account not created Successfully pls try again! ')
            return redirect("register-page")
    else:
        form=UserRegistrationForm()
        context={"form" : form}
        return render(request,'userapp/register.html',context)


# @login_required(login_url='/user/login/')
# def profile_view(request):
#     context={
#         "user":request.user
#     }
#     return render(request,'userapp/profile.html',context)



@login_required(login_url='/user/login/')
def profile_view(request):

    if request.method == 'POST':

        u_form = UserUpdateForm(
            request.POST,
            instance=request.user
        )

        p_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=request.user.profile
        )

        if u_form.is_valid() and p_form.is_valid():

            u_form.save()
            p_form.save()

            messages.success(
                request,
                "Your Account Updated Successfully!"
            )

            return redirect("profile-page")

        else:

            messages.warning(
                request,
                "Your Account Not Updated Successfully"
            )

            return redirect("profile-page")

    else:

        u_form = UserUpdateForm(
            instance=request.user
        )

        p_form = ProfileUpdateForm(
            instance=request.user.profile
        )

    followers = Follow.objects.filter(
        following=request.user
    )

    following = Follow.objects.filter(
        follower=request.user
    )

    context = {

        "u_form": u_form,

        "p_form": p_form,

        "followers": followers,

        "following": following,

    }

    return render(
        request,
        'userapp/profile.html',
        context
    )






def follow_user(request, username):

    user_to_follow = get_object_or_404(
        User,
        username=username
    )

    if request.user != user_to_follow:

        Follow.objects.get_or_create(
            follower=request.user,
            following=user_to_follow
        )

    return redirect('profile-page')


def unfollow_user(request, username):

    user_to_unfollow = get_object_or_404(
        User,
        username=username
    )

    Follow.objects.filter(
        follower=request.user,
        following=user_to_unfollow
    ).delete()

    return redirect('profile-page')
