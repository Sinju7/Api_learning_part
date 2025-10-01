from django.urls import path
from .views import*

urlpatterns = [
    path('',StudentAPI.as_view(),name='api'),
    path('alter/<int:student_id>/',StudentAPI.as_view(),name='patching'),
    path('task/',TaskView.as_view(),name='taskpath'),
    path('taskid/<int:task_id>/',TaskViewById.as_view(),name='taskbyid')
]
