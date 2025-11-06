from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # 👇 Барлық students қосымшасының маршруттары
    path('', include('students.urls')),
]

# 📸 Фото немесе профиль суреттерін көрсету үшін
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
