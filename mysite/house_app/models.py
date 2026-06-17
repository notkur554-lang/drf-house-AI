from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    username = models.CharField(max_length=32, unique=True)
    age = models.PositiveIntegerField(default=0)
    phone_number = PhoneNumberField(region='KG', default='+996')
    ROLE_CHOICES = (
        ('client', 'client'),
        ('owner', 'owner')
    )
    role = models.CharField(max_length=7, choices=ROLE_CHOICES, default='client')


class Room(models.Model):
    ROOM_TYPE = (
        ('Однокомнатный', 'Однокомнатный'),
        ('Двухкомнатный', 'Двухкомнатный'),
        ('трехкомнатная', 'трехкомнатная'),
        ('четырехкомнатная', 'четырехкомнатная'),
    )
    room_type = models.CharField(max_length=20, choices=ROOM_TYPE)
    room_image = models.ImageField(upload_to='room_image/')

class ImagesRoom(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='images_room/')

class Region(models.Model):
    region_name = models.CharField(max_length=100, null=True, blank=True)

class District(models.Model):
    district_name = models.CharField(max_length=100, null=True, blank=True)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)


class Property(models.Model):
    PROPERTY_TYPE_CHOICES = (
        ('Апартаменты', 'Апартаменты'),
        ('Квартира', 'Квартира'),
        ('Студия', 'Студия'),
        ('Дом', 'Дом'),
    )
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPE_CHOICES)
    price = models.PositiveSmallIntegerField()
    address = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField()
    documents = models.TextField()
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)
    district = models.ForeignKey(District, on_delete=models.CASCADE, null=True, blank=True)

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField()




