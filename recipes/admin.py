from django.contrib import admin

# Registering recipe models here.
from .models import User,Recipe,Comment

admin.site.register(Recipe)

#registering comment model from here:
# from.models import Comment

admin.site.register(Comment)