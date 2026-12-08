from django import template
register = template.Library()

def first_eight_upper(value):
    result = value[:8].upper()
    return result

register.filter('f8upper', first_eight_upper)

# or we can register filter with the decorator also
@register.filter('newadd')
def add_new_value(value):
    result = value + ' '+ 'har har mahadev'
    return result
