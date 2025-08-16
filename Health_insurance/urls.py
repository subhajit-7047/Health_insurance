
# from django.contrib import admin
# from django.urls import path
# from .views import views

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', views.home, name='home'),  # home page for prediction
# ]

from django.contrib import admin
from django.urls import path
from .views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
]

