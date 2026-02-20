from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.db.models import Count
from django.urls import reverse
from .forms import AdminAddUserForm, AdminEditUserForm
from tweet.models import Tweet, Category
from tweet.forms import TweetForm, CategoryForm    # change to your model

@login_required(login_url='/login/')
@staff_member_required
def index(request):
    total_users = User.objects.count()
    total_posts = Tweet.objects.count()
    total_categories = Category.objects.count()
    staff_users = User.objects.filter(is_staff=True).count()
    all_users = User.objects.order_by('-last_login')[:7]

    all_users = User.objects.annotate(weets_count=Count('tweet')).order_by('-last_login')[:7]

    context = {
        'total_users': total_users,
        'total_posts': total_posts,
        'total_categories': total_categories,
        'staff_users': staff_users,
        'all_users': all_users,

    }
    return render(request, 'dashboard/index.html', context)

@staff_member_required
def add_user(request):
    if request.method == "POST":
        form = AdminAddUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('admin-panel'))
    else:
        form = AdminAddUserForm()
    return render(request, 'dashboard/users/add_user.html', {'form': form})


@staff_member_required
def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == "POST":
        form = AdminEditUserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect(reverse('admin-panel'))
    else:
        form = AdminEditUserForm(instance=user)
    return render(request, 'dashboard/users/edit_user.html', {'form': form})


@staff_member_required
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect(reverse('admin-panel'))

@staff_member_required
def edit_weet(request, tweet_id):
    weet = get_object_or_404(Tweet, pk=tweet_id)
    form = TweetForm(request.POST or None, request.FILES or None, instance=weet)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('all_weets')  # redirect back to admin weets list

    return render(request, 'dashboard/weets/edit_weet.html', {'form': form, 'weet': weet})



@staff_member_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'dashboard/category/category_list.html', {'categories': categories})

@staff_member_required
def add_category(request):
    form = CategoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'dashboard/category/category_form.html', {'form': form, 'is_edit': False})

@staff_member_required
def edit_category(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'dashboard/category/category_form.html', {'form': form, 'is_edit': True, 'category': category})

@staff_member_required
def delete_category(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    if request.method == 'POST':
        category.delete()
        return redirect('category_list')
    return render(request, 'dashboard/category/category_delete.html', {'category': category})

@staff_member_required
def all_weets(request):
    weets = Tweet.objects.select_related('user', 'category').order_by('-created_at')
    return render(request, 'dashboard/weets/all_weets.html', {'weets': weets})


@staff_member_required
def edit_weet(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id)
    form = TweetForm(request.POST or None, request.FILES or None, instance=tweet)
    
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('all_weets')  # redirect back to list
    
    return render(request, 'dashboard/weets/weet_edit.html', {'form': form, 'tweet': tweet})

@staff_member_required
def delete_weet(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id)

    if request.method == 'POST':
        tweet.delete()
        return redirect('all_weets/')

    # Optional: just in case you want a fallback page
    return render(request, 'dashboard/weets/weet_delete.html', {'tweet': tweet})


@staff_member_required
def all_users_list(request):
    users = User.objects.all()
    users = User.objects.annotate(weets_count=Count('tweet')).order_by('-last_login')
    return render(request, 'dashboard/users/all_users.html', {'users': users})

@staff_member_required
def weet_read_admin(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id)
    return render(request, 'dashboard/weets/read_weet_admin.html', {'tweet': tweet})

@staff_member_required
def toggle_important(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id)
    tweet.is_important = not tweet.is_important
    tweet.save()
    return redirect('all_weets')