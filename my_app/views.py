
# from django.core import paginator
# from django.shortcuts import render
# from blog.models import category,post

# # Create your views here.
# def home(request):
#    featuredposts = post.objects.order_by('-id')[:3]
#    post_lists = post.objects.order_by('-id')
#    categories = category.objects.order_by('-id')

#  # paginator = paginator(post_lists, 2)
#   #page = request.GET.get('page')
#   #posts = paginator.get_page(page)

#    context={
#       'featuredposts' : featuredposts,
#       'post_lists' : post_lists,
#       'categories': categories
#    }
#    return render(request, 'index.html', context)
   

# def categoryview(request):
#   cat= category.objects.order_by('-id')
#   context = {
     
#      'categories':cat
     
      
#   }

#   return render(request, 'cat.html',context)

from django .http import HttpResponse
from django.shortcuts import render



def home(request):
    return render(request,'index.html')

from django.shortcuts import render, get_object_or_404, redirect
from .models import Category
from .forms import CategoryForm

def category_list(request):
    categories = Category.objects.all()
    return render(request, 'category_list.html', {'categories': categories})

# def category_create(request):
#     if request.method == 'POST':
#         form = CategoryForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect('category_list')
#     else:
#         form = CategoryForm()
#     return render(request, 'category_form.html', {'form': form})

# def category_update(request, pk):
#     category = get_object_or_404(Category, pk=pk)
#     if request.method == 'POST':
#         form = CategoryForm(request.POST, request.FILES, instance=category)
#         if form.is_valid():
#             form.save()
#             return redirect('category_list')
#     else:
#         form = CategoryForm(instance=category)
#     return render(request, 'category_form.html', {'form': form})

# def category_delete(request, pk):
#     category = get_object_or_404(Category, pk=pk)
#     if request.method == 'POST':
#         category.delete()
#         return redirect('category_list')
#     return render(request, 'category_confirm_delete.html', {'category': category})
