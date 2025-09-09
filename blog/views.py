# blog/views.py
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView

from .models import Post


class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"  # default: blog/post_list.html
    context_object_name = "posts"
    ordering = ["-created_at"]
    paginate_by = 10  # optional


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"  # default: blog/post_detail.html
    context_object_name = "post"


class PostCreateView(CreateView):
    model = Post
    fields = ["title", "body"]  # or use a ModelForm
    template_name = "blog/post_form.html"  # default: blog/post_form.html
    success_url = reverse_lazy("post_list")  # or implement get_absolute_url in model
