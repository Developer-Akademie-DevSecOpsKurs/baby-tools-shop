from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    # Startseite zeigt die Produktliste aus der products-App
    path('', include('products.urls')),
]

# Medien-Dateien (Bilder) im Development ausliefern
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)