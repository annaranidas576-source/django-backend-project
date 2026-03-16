from django.db import models
from django.contrib.auth.models import User   # user table model omported from Django build-in user model

# Create your models here.

# recipe table model:
class Recipe(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    ingredients = models.TextField()
    cooking_time = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    image =models.ImageField(upload_to="recipes/",blank =True,null = True)

    def __str__(self):
        return self.title + "<br>" + self.description + "<br>" +self.ingredients + "<br>" + str(self.cooking_time) + "<br>" + str(self.created_at)

# comment table model:
class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    comment_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.comment_text
    

