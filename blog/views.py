from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from .models import BlogPost, Comment
from .forms import BlogPostForm, CommentForm
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Q


# Create your views here.

# List all posts
@login_required
def post_list(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'blog/post_list.html', {'posts': posts})

# View a single post
@login_required
def post_detail(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})

# Create a new post
@login_required
def post_create(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            blog.save()
            messages.success(request, 'Post created successfully.')
            return redirect('blog:post_detail', pk=blog.pk)
    else:
        form = BlogPostForm()
    return render(request, 'blog/post_form.html', {'form': form})

# Update a post
@login_required
def post_update(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    if post.author != request.user:
        return redirect('blog:post_list')
    
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES,instance=post,)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully.')
            return redirect('blog:post_detail', pk=post.pk)
    else:
        form = BlogPostForm(instance=post)
    return render(request, 'blog/post_form.html', {'form': form})

# Delete a post
@login_required
def post_delete(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    if post.author != request.user:
        return redirect('blog:post_list')
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted.')
        return redirect('blog:post_list')
    return render(request, 'blog/post_confirm_delete.html', {'post': post})

@login_required
def add_comment(request, post_id):
    post = get_object_or_404(BlogPost, pk=post_id)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment added successfully!')
            return redirect('blog:post_detail', pk=post.id)
    else:
        form = CommentForm()
    form.instance.post = post
    return render(request, 'blog/comment_form.html', {'form': form})

@login_required
def edit_comment(request, comment_id):
    comment = get_object_or_404(Comment, pk=comment_id)
    if request.user != comment.author:
        return HttpResponseForbidden()

    if request.method == 'POST':
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Comment updated successfully!')
            return redirect('blog:post_detail', pk=comment.post.id)
    else:
        form = CommentForm(instance=comment)
    return render(request, 'blog/comment_form.html', {'form': form})

@login_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, pk=comment_id)
    if request.user != comment.author:
        return HttpResponseForbidden()

    if request.method == 'POST':
        comment.delete()
        messages.success(request, 'Comment deleted.')
        return redirect('blog:post_detail', pk=comment.post.id)
    return render(request, 'blog/comment_confirm_delete.html', {'comment': comment})

# search
def search_view(request):
    query = request.GET.get('q', '').strip()
    users = posts = []

    if query:
        users = User.objects.filter(
            Q(username__icontains=query)
        )
        posts = BlogPost.objects.filter(
            Q(title__icontains=query)
        )

    context = {
        'query': query,
        'users': users,
        'posts': posts,
        'is_admin': request.user.is_staff  # To toggle template
    }

    base_template = 'admin_base.html' if request.user.is_staff else 'base.html'
    return render(request, 'blog/search_view.html', context | {'base_template': base_template})
