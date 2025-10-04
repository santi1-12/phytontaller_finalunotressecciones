from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token

# Registro - cualquier usuario puede acceder
@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    username = request.data.get('username')
    email = request.data.get('email', '')
    password = request.data.get('password')

    if not username or not password:
        return Response({'error': 'username y password son requeridos'}, status=status.HTTP_400_BAD_REQUEST)

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Usuario ya existe'}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(username=username, email=email, password=password)
    token, _ = Token.objects.get_or_create(user=user)
    return Response({'message': 'Usuario creado', 'token': token.key}, status=status.HTTP_201_CREATED)


# Login - cualquier usuario puede acceder
@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({'error': 'username y password son requeridos'}, status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(username=username, password=password)
    if user:
        token, _ = Token.objects.get_or_create(user=user)
        return Response({'token': token.key})
    return Response({'error': 'Credenciales inválidas'}, status=status.HTTP_401_UNAUTHORIZED)


# Logout - debe estar autenticado: borramos su token
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    # elimina el token actual del usuario (si existe)
    try:
        request.user.auth_token.delete()
    except Exception:
        pass
    return Response({'message': 'Logout exitoso'}, status=status.HTTP_200_OK)


# Perfil - devuelve id, username, email del usuario autenticado
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def perfil(request):
    user = request.user
    return Response({
        'id': user.id,
        'username': user.username,
        'email': user.email
    }, status=status.HTTP_200_OK)
