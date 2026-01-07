

from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.formfields import PhoneNumberField
from multiselectfield import MultiSelectField


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region='KG')
    profile_picture = models.ImageField(upload_to='profile_picture/')
    USER_STATUS = (
    ('pro','pro'),
    ('simple','simple')
    )
    status = models.CharField(max_length=10, choices=USER_STATUS,default='simple')

    def __str__(self):
        return self.username


class Director(models.Model):
    director_name = models.CharField(max_length=40)
    bio = models.TextField(null=True, blank=True)
    director_image = models.ImageField(upload_to='director_image/')

    def __str__(self):
        return self.director_name


class Actor(models.Model):
    actor_name = models.CharField(max_length=40)
    bio = models.TextField(null=True,blank=True)
    actor_image = models.ImageField(upload_to='actor_image/')

    def __str__(self):
        return self.actor_name


class Genre(models.Model):
    genre_name = models.CharField(max_length=32)

    def __str__(self):
        return self.genre_name


class Country(models.Model):
    country_name = models.CharField(max_length=32)

    def __str__(self):
        return self.country_name

class Movie(models.Model):
    country = models.ManyToManyField(Country )
    genre = models.ManyToManyField(Genre)
    director = models.ManyToManyField(Director)
    actor = models.ManyToManyField(Actor)
    movie_name = models.CharField(max_length=40)
    movie_image = models.ImageField(upload_to='movie_image/')
    description = models.TextField(null=True, blank=True)
    movie_time = models.PositiveSmallIntegerField(default=0)
    MOVIE_STATUS=(
    ('pro','pro'),
    ('simple','simple')
    )
    status = models.CharField(max_length=10,choices=MOVIE_STATUS,default='simple')
    TYPE_CHOICES = (
    ('1080','1080'),
    ('720', '720'),
    ('480','480'),
    ('360','360'),
    )
    type_quality = MultiSelectField(choices=TYPE_CHOICES)
    movie_trailer = models.FileField(upload_to='movie_trailer/')
    created_at =models.DateField()
    release_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.movie_name}-{self.created_at}'


    def get_avg_rating(self):
        reviews = self.review_movie.all()
        if reviews.exists():
            return sum([i.stars for i in reviews ]) / reviews.count()

        return 0

    def get_count_rating(self):
        reviews = self.review_moview.all()
        if reviews.exists():
            return reviews.count()
        return 0


class MovieLanguage(models.Model):
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE,related_name='movie_language')
    language_name = models.CharField(max_length=32)
    movie_video = models.FileField(upload_to='movie_videos/')


class MovieMoments(models.Model):
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE, related_name='movie_moment')
    movie_moment = models.FileField(upload_to='movie_moments/')


class Review(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE, related_name='review_movie')
    comment = models.TextField(null=True,blank=True)
    stars = models.PositiveSmallIntegerField(choices=[(i,str(i)) for i in range(1,11)])

    def __str__(self):
        return f'user:{self.user}| movie: {self.movie}| {self.stars}'



class Favorite(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

class FavoriteItem(models.Model):
    favorite = models.ForeignKey(Favorite,on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)











