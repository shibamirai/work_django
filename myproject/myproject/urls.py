from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('exe01/', include('helloapp.urls')),
    path('exe02/', include('bookapp.urls')),
    path('menu/', views.MenuPageView.as_view(), name='menu'),
    path('exe03/', include('todoapp.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
