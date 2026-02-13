from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
# Importamos directamente la vista de tu app 'catalogo'
from catalogo.views import home 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Esta línea le dice a Django: 
    # "Cuando alguien entre a la raíz (vacío), muestra la vista 'home'"
    path('', home, name='home'),
]

# Configuración para las imágenes
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)