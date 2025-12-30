
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from components import views as component_views

urlpatterns = [
    path('', include('components.urls')),
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('components/', include('components.urls')),
    path('accounts/', include('django.contrib.auth.urls')),

    
]

if settings.DEBUG:
   urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)