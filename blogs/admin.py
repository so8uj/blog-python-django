from django.contrib import admin

from blogs.models import Category

# Register your models here.
admin.site.site_header = "Blog Admin"


class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}

admin.site.register(Category, CategoryAdmin)