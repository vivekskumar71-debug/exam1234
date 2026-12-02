from django.urls import path
from . import views

urlpatterns = [
    path('taskmanagement/',views.TaskListCreateView.as_view()),
    path('taskmanagement/<int:id>/',views.TaskRetrieveUpdateDestroyView.as_view()),

]

