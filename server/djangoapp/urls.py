from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

app_name = 'djangoapp'

urlpatterns = [
    # Path for registration
    path('register', views.register_user, name='register'),

    # Path for login
    path('login', views.login_user, name='login'),

    # Path for logout
    path('logout', views.logout_user, name='logout'),

    # Path to get car makes and models
    path('get_cars', views.get_cars, name='getcars'),

    # TODO: Add paths for dealer reviews and adding a review
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
