from django.contrib import admin
from .models import Category
                    
class category_admin(admin.ModelAdmin):
    list_display =('name','image')

admin.site.register(Category,category_admin)


# from blog.models import category
# from blog.models import post

# # Register your models here.
# class postAdmin(admin.ModelAdmin):
#     prepopulated_fields = {"slug":("title",)}

# admin.site.register(category)
# admin.site.register(post,postAdmin)