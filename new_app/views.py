from django.shortcuts import render, redirect
from .models import Post


def home(request):
    post = Post.objects.all()
    return render(request, 'index.html', context={'posts':post})

def detail(request, id):
    try:
        post = Post.objects.get(id = id)
    except:
        return render(request, 'detail_post.html', context={'message':"Bu Post mavjud emas"})
    else:
        data = {
            'post':post
        }
    
    return render(request, 'detail_post.html', context=data)

    
def create(request):
    if request.method == "POST":
        sarlavha = request.POST.get('title')
        batafsil = request.POST.get('desc')
        rasm = request.FILES.get('image')

        Post.objects.create(title = sarlavha, desc = batafsil, image = rasm)
        return redirect('/')

    return render(request, 'create_post.html')

def edit(request, id):
    data = Post.objects.get(id=id)
    if request.method == "POST":
        sarlavha = request.POST.get('title')
        batafsil = request.POST.get('desc')
        rasm = request.FILES.get('image')
        
        data.title = sarlavha
        data.desc = batafsil
        # data.image = rasm
        data.save()
        return redirect('/')

    return render(request, 'edit_post.html', context={'post':data})


def delete(request,id):
    try:
        post = Post.objects.get(id=id)
    except:
        return render(request, 'delete_post.html',context={'message':"Bunday topshiriq mavjud emas"})
   
     
    if request.method == "POST":
        post.delete()   
        return redirect('/')
    
    return render(request,'delete_post.html',{'post':post})  
         