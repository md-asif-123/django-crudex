from django.shortcuts import redirect, render
from crud.forms import UserRegistrationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User


def super_user_login(request):
    # return redirect('login')
    if request.user.is_authenticated:
        return render(request, 'index.html')
    else:
        # //form = AuthenticationForm()
        return redirect('login')   
    # return render(request, 'registration/login.html', {'form': form})

@login_required
def super_user_home(request):
    return render(request, 'index.html')

@login_required
def super_user_reg(request):
   
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            return redirect('super_user_home')
    else:
        form = UserRegistrationForm()
    
    return render(request,'super-user-reg.html', {'form': form})

def super_user_list(request):
    users = User.objects.all()
    return render(request, 'super-user-list.html',{'users': users})