from .views import (UserProfileViewSet, RoomViewSet, ImagesRoomViewSet, RegionViewSet, DistrictViewSet,
                    PropertyListViewSet, PropertyDetailViewSet, ReviewViewSet, RegisterView, CustomLoginView, LogoutView)
from rest_framework import routers
from django.urls import path , include

router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename='user_profile')
router.register(r'room', RoomViewSet, basename='room')
router.register(r'images_room', ImagesRoomViewSet, basename='images_room')
router.register(r'region', RegionViewSet, basename='region')
router.register(r'district', DistrictViewSet, basename='district')
router.register(r'property', PropertyListViewSet, basename='property')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'property_detail', PropertyDetailViewSet, basename='property_detail')

urlpatterns = [
    path('', include(router.urls)),
    path('accounts/', include('allauth.urls')),

    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
]




