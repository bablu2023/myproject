from django.contrib import admin
from django.urls import path
from myapp.views import home, soft_computing_ml, contact

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('soft-computing-ml/', soft_computing_ml, name='soft_computing_ml'),
    path('contact/', contact, name='contact'),  # Fixes NoReverseMatch
]