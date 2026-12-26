from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AccountForm, CommentForm, PostForm
from .models import Category, Comment, Post
from .queries import page_for, publication_list

User = get_user_model()


def index(request):
    context = {'page_obj': page_for(request, publication_list())}
    return render(request, 'blog/index.html', context)


def category_posts(request, category_slug):
    category = get_object_or_404(
        Category, is_published=True, slug=category_slug,
    )
    posts = publication_list(category.publications.all())
    context = {'category': category, 'page_obj': page_for(request, posts)}
    return render(request, 'blog/category.html', context)


def profile(request, username):
    owner = get_object_or_404(User, username=username)
    posts = publication_list(
        owner.publications.all(), only_published=owner != request.user,
    )
    return render(request, 'blog/profile.html', {
        'profile': owner, 'page_obj': page_for(request, posts),
    })


def post_detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    if request.user != post.author:
        post = get_object_or_404(publication_list(), pk=post_id)
    context = {
        'post': post,
        'comments': post.responses.select_related('author'),
        'form': CommentForm(),
    }
    return render(request, 'blog/detail.html', context)


@login_required
def create_post(request):
    form = PostForm(request.POST or None, request.FILES or None)
    if not form.is_valid():
        return render(request, 'blog/create.html', {'form': form})
    publication = form.save(commit=False)
    publication.author = request.user
    publication.save()
    return redirect('blog:profile', username=request.user.username)


@login_required
def edit_post(request, post_id):
    publication = get_object_or_404(Post, pk=post_id)
    if publication.author != request.user:
        return redirect('blog:post_detail', post_id=post_id)
    form = PostForm(
        request.POST or None, request.FILES or None, instance=publication,
    )
    if not form.is_valid():
        return render(request, 'blog/create.html', {'form': form})
    form.save()
    return redirect('blog:post_detail', post_id=post_id)


@login_required
def delete_post(request, post_id):
    publication = get_object_or_404(Post, pk=post_id, author=request.user)
    if request.method != 'POST':
        return render(request, 'blog/create.html', {
            'form': PostForm(instance=publication),
        })
    publication.delete()
    return redirect('blog:profile', username=request.user.username)


@login_required
def edit_profile(request):
    form = AccountForm(request.POST or None, instance=request.user)
    if not form.is_valid():
        return render(request, 'blog/user.html', {'form': form})
    account = form.save()
    return redirect('blog:profile', username=account.username)


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    if request.user != post.author:
        post = get_object_or_404(publication_list(), pk=post_id)
    form = CommentForm(request.POST or None)
    if form.is_valid():
        response = form.save(commit=False)
        response.author = request.user
        response.post = post
        response.save()
    return redirect('blog:post_detail', post_id=post_id)


@login_required
def edit_comment(request, post_id, comment_id):
    response = get_object_or_404(Comment, pk=comment_id, post_id=post_id)
    if response.author != request.user:
        return redirect('blog:post_detail', post_id=post_id)
    form = CommentForm(request.POST or None, instance=response)
    if not form.is_valid():
        return render(request, 'blog/comment.html', {
            'comment': response, 'form': form,
        })
    form.save()
    return redirect('blog:post_detail', post_id=post_id)


@login_required
def delete_comment(request, post_id, comment_id):
    response = get_object_or_404(
        Comment, pk=comment_id, post_id=post_id, author=request.user,
    )
    if request.method != 'POST':
        return render(request, 'blog/comment.html', {'comment': response})
    response.delete()
    return redirect('blog:post_detail', post_id=post_id)
