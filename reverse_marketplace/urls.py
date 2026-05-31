from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('apps.core.urls', namespace='core')),
    path('accounts/', include('apps.accounts.urls', namespace='accounts')),
    path('waste/', include('apps.waste.urls', namespace='waste')),
    path('partners/', include('apps.partners.urls', namespace='partners')),
    path('articles/', include('apps.articles.urls', namespace='articles')),
    path('dashboard/', include('apps.dashboard.urls', namespace='dashboard')),

    # Logout
    path(
        'logout/',
        LogoutView.as_view(next_page='/'),
        name='logout'
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)