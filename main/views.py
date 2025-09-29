import main.models as models
import main.forms as forms

from django.shortcuts import render
from django.views.generic import View

class HomeView(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'main/home.html', context={})
    
    def post(self, request):
        pass

class AboutView(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'main/about.html', context={})
    
    def post(self, request):
        pass

class DetailUser(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'main/profile.html', context={})
    
    def post(self, request):
        pass

class ListPosts(View):
    def get(self, request, *args, **kwargs):
        
        all_posts = models.Post.objects.all()
        
        return render(request, 'main/posts_list.html', context={
            "all_posts": all_posts
        })

    def post(self, request):
        pass

class DetailPost(View):
    def get(self, request, *args, **kwargs):
        
        post_id = kwargs.get("post_id")
        
        post_data = models.Post.objects.get(id=post_id)
        
        return render(request, 'main/posts_detail.html', context={
            "post_data": post_data
        })
    
    def post(self, request):
        pass

class DeletePost(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'main/posts_delete.html', context={})
    
    def post(self, request):
        pass

class UpdatePost(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'main/posts_update.html', context={})
    
    def post(self, request):
        pass
    
class CreatePost(View):
    def get(self, request, *args, **kwargs):
        
        form = forms.PostForm()
        
        return render(request, 'main/posts_create.html', context={
            "form": form
        })
    
    def post(self, request):
        form = forms.PostForm(data=request.POST)
        
        if form.is_valid():
            form.instance.created_by = request.user
            form.save()
        
        return render(request, 'main/posts_create.html', context={
            "form": form
        })