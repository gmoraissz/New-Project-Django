from django.shortcuts import render
from django.http import HttpResponse
from utils.recipes.factory import make_brazilian_recipes, make_recipe

def home(request):
    return render(request, 'recipes/pages/home.html', context={
         'recipes': make_brazilian_recipes(),
         })


def recipe(request, id):
    return render(request, 'recipes/pages/recipe-view.html', context={
        'recipe': make_recipe(),
    })

