from django.urls import path
from .views import*

urlpatterns = [
    path('',StudentAPI.as_view(),name='api'),
    path('alter/<int:student_id>/',StudentAPI.as_view(),name='patching')
]
