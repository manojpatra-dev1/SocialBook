

from django.contrib.auth.models import User
from django.contrib.auth.views import redirect_to_login
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.urls import reverse_lazy


from .models import Post

from django.views.generic import (
ListView,DetailView,CreateView,UpdateView,DeleteView
)
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin

from django.conf import settings



class PostListView(ListView):
    model = Post
    context_object_name = 'post_list'
    template_name = 'blog/home.html'
    ordering = ['-created_at']

    paginate_by = 2



class PostCreateView(CreateView):
    model = Post
    fields = ["title","content"]
    context_object_name = 'form'
    template_name = 'blog/post_form.html'

    def form_valid(self, form):
        form.instance.author=self.request.user
        return super().form_valid(form)



class PostDetailView(DetailView):
    model = Post
    context_object_name = "post"
    template_name = "blog/post_detail.html"





class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    fields = ["title", "content"]
    context_object_name = 'form'
    template_name = 'blog/post_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        return False

    def handle_no_permission(self):
        return redirect_to_login(
            self.request.get_full_path(),
            self.get_login_url(),
            self.get_redirect_field_name()
        )





class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    context_object_name = 'post'
    template_name = 'blog/post_delete.html'
    success_url = reverse_lazy("home-page")

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        return False


    def handle_no_permission(self):
        return redirect_to_login(
            self.request.get_full_path(),
            self.get_login_url(),
            self.get_redirect_field_name()
        )



class UserPostListView(ListView):
    model = Post
    context_object_name = 'post_list'
    template_name = 'blog/user_post.html'
    ordering = ['-created_at']
    paginate_by = 2

    def get_queryset(self):
        self.profile_user = get_object_or_404(
            User,
            username=self.kwargs["username"]
        )

        return Post.objects.filter(
            author=self.profile_user
        ).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["profile_user"] = self.profile_user

        return context



def about_view(request):
    return render(request,'blog/about.html')


def contact_view(request):
    return render(request,"blog/contact.html")


def interview_view(request):
    return render(request,'blog/interview_question.html')

'''
def home_view(request): #db---> orm query --> queryset --> context.object --> send to template
    post_list=Post.objects.all().order_by('-created_at') #queryset
    context={
        "post_lists":post_list
    }
    return render(request,'blog/home.html',context)

'''





