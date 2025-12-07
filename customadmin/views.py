from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from blog.models import BlogPost
from django.contrib import messages

def admin_required(view_func):
    return user_passes_test(lambda u: u.is_active and u.is_staff)(view_func)

@admin_required
def dashboard(request):
    return render(request, 'customadmin/dashboard.html')

# User Management Views

@admin_required
def user_list(request):
    users = User.objects.filter(is_superuser=False).order_by('username')
    return render(request, 'customadmin/user_list.html', {'users': users})

@admin_required
def user_edit(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        is_active = request.POST.get('is_active') == 'on'
        is_staff = request.POST.get('is_staff') == 'on'
        user.username = username
        user.email = email
        user.is_active = is_active
        user.is_staff = is_staff
        user.save()
        messages.success(request, f'User {user.username} updated successfully.')
        return redirect('customadmin:user_list')

    return render(request, 'customadmin/user_edit.html', {'user': user})

@admin_required
def user_delete(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if request.method == 'POST':
        user.delete()
        messages.success(request, f'User {user.username} deleted successfully.')
        return redirect('customadmin:user_list')
    return render(request, 'customadmin/user_delete_confirm.html', {'user': user})

@admin_required
def user_toggle_block(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    user.is_active = not user.is_active
    user.save()
    status = "unblocked" if user.is_active else "blocked"
    messages.success(request, f'User {user.username} has been {status}.')
    return redirect('customadmin:user_list')


# Post Management Views

@admin_required
def post_list(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'customadmin/post_list.html', {'posts': posts})

@admin_required
def post_edit(request, post_id):
    post = get_object_or_404(BlogPost, pk=post_id)
    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        post.save()
        messages.success(request, f'Post "{post.title}" updated successfully.')
        return redirect('customadmin:post_list')
    return render(request, 'customadmin/post_edit.html', {'post': post})

@admin_required
def post_delete(request, post_id):
    post = get_object_or_404(BlogPost, pk=post_id)
    if request.method == 'POST':
        post.delete()
        messages.success(request, f'Post "{post.title}" deleted successfully.')
        return redirect('customadmin:post_list')
    return render(request, 'customadmin/post_delete_confirm.html', {'post': post})
