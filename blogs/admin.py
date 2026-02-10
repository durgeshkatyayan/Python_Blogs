from django.contrib import admin
from .models import Category,Blog
# Register your models here.

class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields={'slug':('title',)}
    list_display=('title','category','author','is_featured','status','featured_image')
    search_fields=('title','category__category_name','status','id')

admin.site.register(Category)
admin.site.register(Blog,BlogAdmin)