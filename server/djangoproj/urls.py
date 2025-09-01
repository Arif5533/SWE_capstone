# djangoproj/urls.py

from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),

    # Include Django app API routes
    path('djangoapp/', include('djangoapp.urls')),

    # React frontend routes
    path('', TemplateView.as_view(template_name="Home.html")),          # Home page
    path('about/', TemplateView.as_view(template_name="About.html")),    # About page
    path('contact/', TemplateView.as_view(template_name="Contact.html")),# Contact page
    path('login/', TemplateView.as_view(template_name="index.html")),
    path('register/', TemplateView.as_view(template_name="index.html")),    # React login page
]

# Serve static/media files in development
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
