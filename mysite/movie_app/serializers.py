from .models import (UserProfile,Director,Actor,Genre,Country,Movie,
                    MovieLanguage,MovieMoments,Review,Favorite,FavoriteItem)

from rest_framework import serializers

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','username']


class DirectorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id','director_name']




class DirectorDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id','director_name']


class ActorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id','actor_name']


class ActorDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id','actor_name','actor_image','bio']


class GenreSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'

class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'


class MovieListSerializers(serializers.ModelSerializer):
    country = CountrySerializers(many=True)
    genre = GenreSerializers(many=True)
    class Meta:
        model = Movie
        fields = ['id','movie_image','movie_name','get_avg_rating','created_at','country','genre']


    def get_avg_rating(self, obj):
        return obj.get_avg_rating()



class MovieLanguageSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['id','language_name']


class MovieMomentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieMoments
        fields = '__all__'\

class ReviewSimpleSerializers(serializers.ModelSerializer):
    user = UserProfileSerializers()
    class Meta:
        model = Review
        fields = ['id','user','comment','stars']


class ReviewSerializers(serializers.ModelSerializer):
    user = UserProfileSerializers()
    class Meta:
        model = Review
        fields = ['id','movie','user','comment','stars']



class MovieDetailSerializers(serializers.ModelSerializer):
    country = CountrySerializers(many=True)
    genre = GenreSerializers(many=True)
    director = DirectorListSerializers(many=True)
    actor = ActorListSerializers(many=True)
    movie_language = MovieLanguageSerializers(read_only=True , many=True)
    movie_moment = MovieMomentsSerializers(read_only=True, many=True)
    review_movie = ReviewSimpleSerializers(read_only=True, many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id','movie_image','movie_trailer','movie_name','get_avg_rating','get_count_rating','status','created_at','country','genre','director',
                  'actor','description','movie_time','type_quality',
                  'release_date','movie_language','movie_moment','review_movie']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()



class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'


class FavoriteItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'