from django import template

register = template.Library()

# Custom filter to add a CSS class to form fields
@register.filter
def add_class(field, css_class):
    """Add a CSS class to a form field."""
    return field.as_widget(attrs={'class': css_class})

# You can add more custom filters or tags here
