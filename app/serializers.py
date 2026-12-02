from rest_framework import serializers

from authentication.serializers import UserSerializer

from .models import Task

from authentication.models import User

class UserField(serializers.PrimaryKeyRelatedField) :

    def get_attribute(self, instance) :

        return getattr(instance,self.source_attrs[0])

    def to_representation(self, value) :

        return UserSerializer(value).data

class TaskSrializer(serializers.ModelSerializer) :

    user = UserField(queryset=User.objects.filter(role='user'))

    class Meta :

        model = Task

        fields = '__all__'

        read_only_fields = ['user']