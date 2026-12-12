from django.contrib.staticfiles import finders
from django.test import SimpleTestCase
from django.templatetags.static import static

from utils.recipes.factory import BRAZILIAN_RECIPES, RECIPE_COVERS


class RecipeCoverTests(SimpleTestCase):
    def test_home_uses_local_recipe_images(self):
        response = self.client.get('/')
        html = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(BRAZILIAN_RECIPES), 6)
        self.assertIn('static/recipes/images/', html)
        self.assertNotIn('loremflickr.com', html)
        self.assertEqual(html.count('class="recipe recipe-list-item"'), 6)
        for recipe in BRAZILIAN_RECIPES:
            cover = recipe['cover']['url']
            self.assertIn(recipe['title'], html)
            self.assertIn(recipe['description'], html)
            self.assertIn('src="{}"'.format(static(cover)), html)
            self.assertIsNotNone(finders.find(cover))
        self.assertEqual(len(RECIPE_COVERS), 6)
