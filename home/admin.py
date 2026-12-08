from django.contrib import admin
from django.contrib.sessions.models import Session

# Register your models here.
# display session inbult table we use hoome admin page
# first we add a some line into sestings.py file then we register session model here
admin.site.register(Session)
