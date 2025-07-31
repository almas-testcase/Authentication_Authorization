from django.shortcuts import render,redirect
from .forms import SignupForm , ChangeUserData
from django.contrib import messages

from django.contrib.auth.forms import AuthenticationForm ,PasswordChangeForm,SetPasswordForm
from django.contrib.auth import authenticate, login, logout ,update_session_auth_hash

# Create your views here.
def home(request):
    return render(request,'home.html')



def signup(request):
    if not request.user.is_authenticated:
        if request.method=='POST':
            form = SignupForm(request.POST)
            if form.is_valid():
                messages.success(request,'Account created successfully')
                # messages.warning(request,'Warning alert')
                # messages.info(request,'info')
                form.save()
                return redirect('login')
        else:
            form = SignupForm()
        return render(request,'signup.html',{'form':form})
    else:
        return redirect('profile')


def user_login(request):
    if not request.user.is_authenticated:
        if request.method=='POST':
            form = AuthenticationForm(request=request, data = request.POST)
            if form.is_valid():
                name = form.cleaned_data['username']
                password = form.cleaned_data['password']
                user = authenticate(username = name, password = password)
                if user is not None:
                    login(request,user)
                    messages.success(request,'Logged In Successfully.')
                    return redirect('profile')
        else:
            form = AuthenticationForm()
        return render(request,'login.html',{'form': form})
    else:
        return redirect('profile')

def profile(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = ChangeUserData(request.POST, instance=request.user)
            if form.is_valid():
                form.save()
                messages.success(request, 'Account updated successfully.')
        else:
            form = ChangeUserData(instance=request.user)
        return render(request, 'profile.html', {'form': form})
    else:
        return redirect('login')

    
def user_logout(request):
    logout(request)
    messages.success(request,'Logged Out Successfully')
    return redirect('home')

def change_pass(request):
     if request.method == 'POST':
         form = PasswordChangeForm(user = request.user , data = request.POST)
         if form.is_valid():
             user = form.save()
             update_session_auth_hash(request, user)
             return redirect('profile')
         
     else:
       form = PasswordChangeForm(user = request.user)
     return render(request, 'change_pass.html', {'form': form}) 



def change_pass_without_old_pass(request):
    if request.method=='POST':
        form =SetPasswordForm(user = request.user , data = request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request,user)
            return redirect('profile')
    else:
        form = SetPasswordForm(user = request.user)
    return render(request,'change_pass_without_old_pass.html',{'form':form})