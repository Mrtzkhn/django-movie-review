from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='home'),
    path('<str:media_slug>', views.media_detail, name='media_detail')
]
