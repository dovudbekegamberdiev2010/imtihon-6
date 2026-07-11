from django.contrib import admin
from django.urls import path , include
from django.conf import settings
from . import views
from django.conf.urls.static import static

urlpatterns = [
    path('' , views.UyListView.as_view() , name = 'home'),
    path('uy_create/' , views.UyCreateView.as_view() , name = 'create'),
    path('uy_detail/<int:pk>/' , views.UyDetailView.as_view() , name = 'detail'),
    path('uy_update/<int:pk>/' , views.UyUpdateView.as_view() , name = 'update'),
    path('uy_delete/<int:pk>/' , views.UyDeleteView.as_view() , name = 'delete'),
] 


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)