from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from catalogo import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # --- ESTA ES LA LÍNEA CLAVE ---
    # Las comillas vacías '' deben apuntar a views.home
    path('', views.home, name='home'), 
    
    # Las otras rutas deben tener nombre
    path('servicios/', views.servicios, name='servicios'),
    path('contacto/', views.contacto, name='contacto'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)