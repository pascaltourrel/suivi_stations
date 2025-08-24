from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('stations/', include('stations.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('relevages/', include('relevages.urls')),
    path('step_guillestre/', include('step_guillestre.urls')),
    path('planning/', include('planning.urls')),
    path('releves_hebdomadaires/', include('releves_hebdomadaires.urls')),
    path('preleveurs/', include('preleveurs.urls')),
    path('', views.accueil, name='accueil'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
