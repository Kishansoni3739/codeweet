from django.shortcuts import render
from .models import Tweet, Category, User, Profile
from django.db.models import Q
from .forms import TweetForm, UserRegistrationForm, ProfileEditForm, UserEditForm, CategoryForm
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login, logout, authenticate

# Create your views here.

def index(request):
    return render(request, 'index.html')


def tweet_list(request):
    weets = Tweet.objects.order_by('-is_important', '-created_at')
    return render(request, 'tweet_list.html', {'tweets': weets})


def search_weet(request):
    tweets = Tweet.objects.all().order_by('-is_important', '-created_at')
    query = request.GET.get('q')

    if query:
        # Use Q objects for complex lookups (search title OR text, case-insensitive)
        tweets = tweets.filter(
            Q(title__icontains=query) | Q(text__icontains=query) | Q(user__username__icontains=query) |Q(category__name__icontains=query)
            # You can add more fields here using the pipe | operator for OR logic
            # | Q(user__username__icontains=query) 
        ).distinct() # Use .distinct() to prevent duplicate results if a tweet matches both title and text

    return render(request, 'tweet_list.html', {'query': query, 'tweets': tweets})


@login_required
def tweet_create(request):
    if request.method == "POST":
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form = TweetForm()
    return render(request, 'tweet_form.html', {'form': form})


@login_required
def tweet_edit(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user=request.user)
    if request.method == "POST":
        form = TweetForm(request.POST, request.FILES, instance=tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form = TweetForm(instance=tweet)
    return render(request, 'tweet_form.html', {'form': form})
    

@login_required
def tweet_delete(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user=request.user)
    if request.method == 'POST':
        tweet.delete()
        return redirect('tweet_list')
    return render(request, 'tweet_confirm_delete.html', {'tweet': tweet})


def tweet_read(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id)
    return render(request, 'read_weet.html', {'tweet': tweet})

def categories(request):
    return render(request, 'categories.html')

def register(request):
    if request.method =='POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit = False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('tweet_list')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})


def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard:index')
    return render(request, "login.html")


def tweet_category_filter(request, category_name):
    # Filter the tweets based on the category name from the URL
    tweets = Tweet.objects.filter(category=category_name).order_by('-created_at')
    
    context = {
        'tweets': tweets,
        'filter_category': category_name, # Optional: pass the name for a heading
    }
    return render(request, 'tweet_list.html', context) # You can reuse the list template

@login_required
def user_profile(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    tweets = Tweet.objects.filter(user=user).order_by('-created_at')
    context = {
        'profile_user': user,
        'tweets': tweets,
    }
    return render(request, 'user_profile.html', context)

@login_required
def update_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        u_form = UserEditForm(request.POST, instance=request.user)
        p_form = ProfileEditForm(request.POST, request.FILES, instance=profile)

        if u_form.is_valid() and p_form.is_valid():
            p_form.save()
            return redirect('user_profile', user_id=request.user.id)

    else:
        u_form = UserEditForm(instance=request.user)
        p_form = ProfileEditForm(instance=profile)

    return render(request, 'update_profile.html', {
        'u_form': u_form,
        'p_form': p_form
    })

@login_required
def tweet_detail(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id)

    # Read the 'from' query parameter
    print("DEBUG request.GET:", request.GET)  # <-- add this for testing
    show_profile_button = request.GET.get('from') == 'profile'

    return render(request, 'read_weet.html', {
        'tweet': tweet,
        'show_profile_button': show_profile_button
    })
