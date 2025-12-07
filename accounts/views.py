from django.shortcuts import render, redirect, get_object_or_404
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth.models import User
from blog.models import BlogPost

# Create your views here.

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created. You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.userprofile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your profile has been updated.')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.userprofile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'accounts/profile.html', context)

def validate_username(request):
    username = request.GET.get('username', None)
    data = {
        'is_taken': User.objects.filter(username__iexact=username).exists()
    }
    return JsonResponse(data)

def validate_email(request):
    email = request.GET.get('email', None)
    data = {
        'is_taken': User.objects.filter(email__iexact=email).exists()
    }
    return JsonResponse(data)

def public_profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    posts = BlogPost.objects.filter(author=profile_user)

    # Choose base template dynamically
    if request.user.is_authenticated and request.user.is_staff:
        base_template = "admin_base.html"
    else:
        base_template = "base.html"

    return render(request, 'accounts/public_profile.html', {
        'profile_user': profile_user,
        'posts': posts,
        'base_template': base_template,
    })

    
@login_required
def login_redirect(request):
    if request.user.is_staff:
        # Redirect admin users to custom admin dashboard
        return redirect('customadmin:dashboard')  # Make sure this URL name matches your custom admin dashboard URL
    else:
        # Redirect normal users to their profile page
        return redirect('blog:post_list')
    
def home(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'accounts/home.html', {'posts': posts})