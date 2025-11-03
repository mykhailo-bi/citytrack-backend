from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('complaints/', views.ComplaintView.as_view(), 
         name='complaint-list-create'),
    path('complaints/<int:complaint_id>/', views.ComplaintView.as_view(), 
         name = 'complaint-detail')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)