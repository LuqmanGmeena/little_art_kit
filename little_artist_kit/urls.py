from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from studio import views as studio_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),  # login/logout/password views
    path('', studio_views.home, name='home'),
    path('studio/', include('studio.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
