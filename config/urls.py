from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from tienda import views
from tienda.api import ComicViewSet, EditorialViewSet, ReservaViewSet

router = DefaultRouter()
router.register('editoriales', EditorialViewSet)
router.register('comics', ComicViewSet)
router.register('reservas', ReservaViewSet, basename='reserva')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('reservar/<int:id_comic>/', views.reservar),
    path('comprobante/<int:id_reserva>/', views.comprobante),
    path('registrar/', views.registrar_usuario),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='Iniciar sesión'),
    path('logout/', auth_views.LogoutView.as_view(), name='Cerrar sesión'),
    path('mis-reservas/', views.mis_reservas, name='Mis reservas'),
    path('api/', include(router.urls)),
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
