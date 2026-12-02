from rest_framework.response import Response

from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView

from .serializers import TaskSrializer

from .models import Task

from rest_framework.authentication import TokenAuthentication

from rest_framework.permissions import IsAuthenticated


class TaskListCreateView(ListCreateAPIView) :

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]

    serializer_class = TaskSrializer

    def get_queryset(self) :

        return Task.objects.filter(user=self.request.user)

    def perform_create(self, serializer):

        serializer.save(user=self.request.user)

class TaskRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView) :

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]

    serializer_class = TaskSrializer

    def get_queryset(self) :

        return Task.objects.filter(user=self.request.user)