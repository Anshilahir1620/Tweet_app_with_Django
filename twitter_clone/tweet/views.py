from django.shortcuts import render


from .models import Tweet
from .forms import Tweetforms ,UserRegistrationForm
from django.shortcuts import  get_object_or_404 , redirect
from django.contrib.auth.decorators import login_required

from django.contrib.auth import login


# Create your views here.
def clone(requset):
    return render(requset,'index.html')

def Tweet_list(requset):
    tweets = Tweet.objects.all().order_by('create_at')
    return render(requset,'tweet_list.html' , {'tweets':tweets})

@login_required
def tweet_create(requset):
    if requset.method ==  "POST":
        form  = Tweetforms(requset.POST , requset.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = requset.user
            tweet.save()
            return redirect('Tweet_list')
    else:
        form = Tweetforms()
    return render(requset , 'tweet_from.html' , {'form':form})

@login_required
def tweet_edit(request,tweet_id):
    tweet = get_object_or_404(Tweet,pk=tweet_id,user = request.user)
    if request.method == 'POST':
        form = Tweetforms(request.POST , request.FILES,instance=tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            return redirect('Tweet_list')
    else:
        form = Tweetforms(instance=tweet)
    return render(request , 'tweet_from.html' , {'form':form})


def tweet_deleted(request, tweet_id):
    tweet = get_object_or_404(Tweet,pk=tweet_id,user = request.user)
    if request.method == 'POST':
       tweet.delete()
       return redirect('Tweet_list')
    return render(request , 'tweet_confirm_delete.html' , {'tweet':tweet})
    



def registration(requset):
    if requset.method == 'POST':
        form = UserRegistrationForm(requset.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(requset , user)
            return redirect('Tweet_list')


    else:
        form = UserRegistrationForm()
    return render(requset , 'registration/registration.html' , {'form':form})
