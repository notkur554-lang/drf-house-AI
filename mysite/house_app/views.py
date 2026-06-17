from rest_framework import viewsets, generics, status, permissions
from .models import (UserProfile, Room, ImagesRoom, Region, District, Property, Review)
from .serializers import (UserProfileSerializer, RoomSerializer, ImagesRoomSerializer, RegionSerializer, DistrictSerializer,
                          PropertyListSerializer, PropertyDetailSerializer, ReviewSerializer, LoginSerializer, RegisterSerializer)

from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filter import PropertyFilter
from .paginations import PropertyPagination, RoomPagination
from rest_framework.views import APIView
from .permissions import CheckOwner

from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(APIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    pagination_class = RoomPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


    #filter_backends = [DjangoFilterBackend,OrderingFilter]
    #ordering_fields = ['room_type']

    # filter_backends = [DjangoFilterBackend, SearchFilter]
    #search_fields = ['region_name']

class ImagesRoomViewSet(viewsets.ModelViewSet):
    queryset = ImagesRoom.objects.all()
    serializer_class = ImagesRoomSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class RegionViewSet(viewsets.ModelViewSet):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class DistrictViewSet(viewsets.ModelViewSet):
    queryset = District.objects.all()
    serializer_class = DistrictSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class PropertyListViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all()
    serializer_class = PropertyListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['property_type']
    ordering_fields = ['price']
    filterset_class = PropertyFilter
    pagination_class = PropertyPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class PropertyDetailViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializer
    pagination_class = PropertyPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]






