from django.contrib import admin
from django.urls import path
from events import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name="home"),
    path('add/', views.add_event, name="add_event"),
    path('delete/<int:id>/', views.delete_event, name="delete_event"),
    path('update/<int:id>/', views.update_event, name="update_event"),
]
