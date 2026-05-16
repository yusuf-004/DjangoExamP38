from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.shortcuts import render, redirect

from apps.models import User, Post

from django.contrib.auth import login

# Create your views here.


def register_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        queryset = User.objects.filter(email=email)
        if queryset.exists():
            messages.error(request,"Bunday email mavjud")
            return redirect('register')
        if password != confirm_password:
            messages.error(request,"Parol Noto'g'ri !")
            return redirect('register')
        email = User.objects.filter(email=email)

        if email.exists():
            messages.error(request,"Bunday email mavjud")
            return redirect('register')

        User.objects.create(first_name=first_name, username=username, last_name=email, email=email, password=make_password(password))


    else:
        return render(request,'register.html')







def login_view(request):
    error = None

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = User.objects.filter(email=email).first()

        if not user:
            error = "Email noto‘g‘ri!"
        else:
            if not check_password(password, user.password):
                error = "Parol noto‘g‘ri!"
            else:
                login(request, user)
                return redirect('home')

    return render(request, 'login.html', {'error': error})







def dashboard_view(request):
    posts = Post.objects.all()
    context = {'posts': posts}
    return render(request, 'dashboard.html', context=context)








def create_view(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        is_published = request.POST.get('is_published')
        author = request.user
        post = Post.objects.create(title=title, content=content, author=author, is_published=is_published)
        post.save()
        return redirect('dashboard')
    else:
        return render(request, 'createpost.html')




def delete_view(request):
    Post.objects.all().delete()
    return redirect('dashboard')





