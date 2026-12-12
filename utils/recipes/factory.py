from random import choice


BRAZILIAN_RECIPES = (
    {
        'title': 'Feijoada completa',
        'description': (
            'Feijão preto cozido lentamente com carnes suínas e bovinas, '
            'servido com arroz, couve refogada, farofa e laranja.'
        ),
        'preparation_time': 180,
        'preparation_time_unit': 'Minutos',
        'servings': 6,
        'servings_unit': 'Porções',
        'category': {'name': 'Prato principal'},
        'cover': {'url': 'recipes/images/feijoada.jpg'},
    },
    {
        'title': 'Coxinha de frango',
        'description': (
            'Massa macia recheada com frango desfiado e temperado, '
            'empanada e frita até ficar dourada e crocante.'
        ),
        'preparation_time': 90,
        'preparation_time_unit': 'Minutos',
        'servings': 20,
        'servings_unit': 'Unidades',
        'category': {'name': 'Salgado'},
        'cover': {'url': 'recipes/images/coxinha.jpg'},
    },
    {
        'title': 'Pão de queijo mineiro',
        'description': (
            'Quitute assado feito com polvilho e queijo, com casca '
            'levemente crocante e interior macio e elástico.'
        ),
        'preparation_time': 45,
        'preparation_time_unit': 'Minutos',
        'servings': 30,
        'servings_unit': 'Unidades',
        'category': {'name': 'Lanche'},
        'cover': {'url': 'recipes/images/pao-de-queijo.jpg'},
    },
    {
        'title': 'Brigadeiro',
        'description': (
            'Doce de festa preparado com leite condensado, chocolate e '
            'manteiga, enrolado e coberto com granulado.'
        ),
        'preparation_time': 30,
        'preparation_time_unit': 'Minutos',
        'servings': 25,
        'servings_unit': 'Unidades',
        'category': {'name': 'Sobremesa'},
        'cover': {'url': 'recipes/images/brigadeiro.jpg'},
    },
    {
        'title': 'Moqueca baiana',
        'description': (
            'Ensopado de peixe com tomate, pimentão e cebola, cozido com '
            'leite de coco e azeite de dendê.'
        ),
        'preparation_time': 60,
        'preparation_time_unit': 'Minutos',
        'servings': 4,
        'servings_unit': 'Porções',
        'category': {'name': 'Prato principal'},
        'cover': {'url': 'recipes/images/moqueca.jpg'},
    },
    {
        'title': 'Churrasco brasileiro',
        'description': (
            'Carnes temperadas com sal grosso e assadas na brasa, servidas '
            'fatiadas com acompanhamentos como farofa e vinagrete.'
        ),
        'preparation_time': 120,
        'preparation_time_unit': 'Minutos',
        'servings': 6,
        'servings_unit': 'Porções',
        'category': {'name': 'Churrasco'},
        'cover': {'url': 'recipes/images/churrasco.jpg'},
    },
)

RECIPE_COVERS = tuple(recipe['cover']['url'] for recipe in BRAZILIAN_RECIPES)


def make_brazilian_recipes():
    return [recipe.copy() for recipe in BRAZILIAN_RECIPES]


def make_recipe():
    return choice(BRAZILIAN_RECIPES).copy()
