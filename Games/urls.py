
from django.contrib import admin
from django.urls import path, include

from mastermind.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('mastermind/', include('mastermind.urls')),
]
