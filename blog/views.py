from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer, LoginSerializer
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterView(APIView):
    
    def post(self, req):
        serializer = RegisterSerializer(data=req.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'success':serializer.data}, status=201)
        return Response({'error':'error'}, status=402)
    
class Login(APIView):
    
    def post(self, req):
        serializer = LoginSerializer(data=req.data)
        
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']
        
            user = authenticate(req, username=username, password=password)
            if user:
                refresh = RefreshToken.for_user(user=user)
                return Response({'access':str(refresh.access_token),'refresh':str(refresh),'user':user.username},status=201)
            return Response({'error':'error'}, status=402)
        
        

