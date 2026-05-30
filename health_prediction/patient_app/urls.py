from django.urls import path
from . import views

urlpatterns = [

    path('', views.index, name='index'),
    path('add/', views.add_patient, name='add_patient'),
    path('update/<int:id>/',views.update_patient,name='update_patient'),
    path('delete/<int:id>/',views.delete_patient,name='delete_patient'),
    path('delete/<int:id>/',views.delete_patient,name='delete_patient'),
]