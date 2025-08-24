from django import template

register = template.Library()

@register.filter
def with_args(method, args):
    """
    Appelle une méthode avec plusieurs arguments.
    Usage: {{ object.method|with_args:arg1,arg2,... }}
    """
    if isinstance(args, str):
        # Si un seul argument est passé sans virgule, il est une chaîne
        # de caractères, alors on le met dans une liste.
        args = [args]
    elif not isinstance(args, list):
        # Si plusieurs arguments sont passés (séparés par une virgule),
        # Django les transforme en une liste.
        # Mais le template ne le gère pas automatiquement.
        # C'est la syntaxe du template qui est incorrecte
        # donc cette partie est plus théorique.
        pass # La syntaxe du template est la vraie cause.

    return method(*args)
    
@register.filter
def get_at_index(list, index):
    return list[index]