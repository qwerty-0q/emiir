from rest_framework import serializers
from .models import (UserProfile, Country, Director, Actor, Genre, Movie,
                     MovieLanguages, Moments, Rating, FavoriteMovie, History, Favorite)

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model =  UserProfile
        fields = '__all__'


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'


class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = '__all__'


class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = '__all__'


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'


class MovieListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'


class MovieLanguagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = ['movie_image','movie_name','year','country','genre','status_movie']


class MovieDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = ['movie_name','year','country','director','actor','genre',
                   'types','movie_time','movie_image','movie_trailer','description','status_movie']



class MomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = '__all__'


class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = '__all__'


class FavoriteMovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'

class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'


class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'
