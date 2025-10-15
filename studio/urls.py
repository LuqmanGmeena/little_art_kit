from django.urls import path
from . import views

urlpatterns = [
    path('canvas/', views.canvas, name='canvas'),
    path('canvas/save/', views.save_canvas, name='save_canvas'),
    path('upload/', views.upload_art, name='upload_art'),
    path('gallery/', views.gallery, name='gallery'),
    path('my/', views.my_art, name='my_art'),
    path('art/<int:pk>/', views.art_detail, name='art_detail'),
    path('art/<int:pk>/delete/', views.art_delete, name='art_delete'),
    path('signup/', views.signup, name='signup'),
]
