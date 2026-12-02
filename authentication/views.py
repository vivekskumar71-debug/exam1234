from django.shortcuts import render

from rest_framework.authentication import authenticate

from rest_framework import status

from rest_framework.response import Response

from rest_framework.views import APIView

from .serializers import UserSerializer

from rest_framework.authtoken.models import Token

from .utils import generate_password

class UserLoginView(APIView) :

    def post(self,request,*args,**kwargs) :

        username = request.data.get('username')

        password = request.data.get('password')

        user = authenticate(username=username,password=password)

        if user :

            token = Token.objects.get_or_create(user=user)[0]

            data = {
                'msg':'login successfull',
                'token': token.key
            }

            return Response(data,status=200)


        data = {'msg':'invalid credentials'}

        return Response(data,status=400)

class UserRegisterView(APIView) :

    serializer_class = UserSerializer

    def post(self,request,*args,**kwargs) :

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid() :

            username = serializer.validated_data.get('username')

            profile = serializer.save()

            profile.email = username

            profile.role = 'user'

            password = generate_password()

            profile.set_password(password)

            profile.save()

            data = {'msg':'registration successful',
                    'username' : username,
                    'password' : password}

            return Response(data,status=200)

        return Response(serializer.errors,status=400)