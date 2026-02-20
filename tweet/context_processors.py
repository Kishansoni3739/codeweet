'''from .models import CATEGORY_CHOICES

def available_categories(request):
    """
    Makes the CATEGORY_CHOICES from models.py available globally 
    in the template context as 'available_categories_list'.
    """
    category_labels = [label for value, label in CATEGORY_CHOICES]
    return {
         # This variable is now a flat list like ['Tech', 'Life', ...]
        'available_category_labels': category_labels,
        'available_categories_list': CATEGORY_CHOICES
    }'''
