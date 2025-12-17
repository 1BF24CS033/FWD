from django.urls import path
from django.contrib import admin
from django.urls import include
from .views import (
    get_todos,
    logout,
    register,
    is_logged_in
)

urlpatterns = [
    path('logout/', logout, name='logout'),
    path('todos/', get_todos, name='todos'),
    path('register/', register, name='register'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('admin/', admin.site.urls),
    path('api/', include('base.urls')),
    path('authenticated/', is_logged_in, name='authenticated'),
    path('checkout/', views.checkout, name='checkout'),
]
