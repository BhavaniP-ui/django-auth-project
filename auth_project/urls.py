from django.contrib import admin
from django.urls import path
from accounts import views as acc_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # authentication routes
    path('', acc_views.home_view, name='home'),
    path('register/', acc_views.register_view, name='register'),
    path('login/', acc_views.login_view, name='login'),
    path('logout/', acc_views.logout_view, name='logout'),
]
