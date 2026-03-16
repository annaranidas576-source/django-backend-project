from django.shortcuts import render,redirect,get_object_or_404
from . import models
from .forms import RecipeForm
from .models import Recipe


# create my views here.


base = lambda request: render(request, "base.html")

def home(request):
    recipes = Recipe.objects.all()
    return render (request, "home.html",{"recipes":recipes})

def room1(request):
    variable = models.Recipe.objects.all()
    dictionary ={
        "menu" :variable
    }
    return render(request,"room1.html",dictionary)


room2 = lambda request: render(request, "room2.html")




room3 = lambda request: render(request, "room3.html")


#add_recipe view function:

def add_recipe(request):
    if request.method =="POST":
        form = RecipeForm (request.POST,request.FILES)
        if form.is_valid():
            recipe = form.save(commit =False)
            recipe.user = request.user
            recipe.save()
            return redirect('/')
    else:
        form = RecipeForm()

    return render(request,"add_recipe.html",{"form": form})

def delete_recipe(request,id):
    recipe = get_object_or_404(Recipe,id =id)
    recipe.delete()
    return redirect('/')

def edit_recipe(request,id):
    recipe = get_object_or_404(Recipe,id =id)

    if request.method == "POST":
        form = RecipeForm(request.POST,request.FILES ,instance =recipe)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = RecipeForm(instance=recipe)

        return render (request,"edit_recipe.html",{"form":form})
