from django.urls import path
from . import views
urlpatterns = [
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('delete-account/', views.delete_account, name='delete_account'),
    path('<str:username>/', views.user_detail, name='user_detail'),
    path('update/<str:username>/', views.update_user, name='update_user'),
    path('change-password/<str:username>/', views.change_password, name='change_password'),
]
