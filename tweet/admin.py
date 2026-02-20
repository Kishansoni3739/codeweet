# your_app/admin.py
from django.contrib import admin
from django.utils.safestring import mark_safe
from django.urls import reverse
from django.utils.html import format_html
from .models import Category, Tweet # Make sure to import your Tweet model and choices

# Use the decorator to register the model using the custom Admin class

class TweetAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'category', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
    list_filter = ('category', 'created_at', 'updated_at', 'user')

admin.site.register(Tweet, TweetAdmin)  # 

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    ordering = ('name',)

admin.site.register(Category, CategoryAdmin)  # 