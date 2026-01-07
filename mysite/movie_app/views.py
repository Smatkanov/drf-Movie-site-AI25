

from .models import (UserProfile,Director,Actor,Genre,Country,Movie,
                    MovieLanguage,MovieMoments,Review,Favorite,FavoriteItem)

from .serializers import (UserProfileSerializers,DirectorListSerializers,DirectorDetailSerializers,ActorListSerializers,ActorDetailSerializers,GenreSerializers,
                          CountrySerializers,MovieListSerializers,MovieDetailSerializers,MovieLanguageSerializers,
                          MovieMomentsSerializers,ReviewSerializers,FavoriteSerializers,FavoriteItemSerializers)
from rest_framework import viewsets,generics,permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .filter import MovieFilter
from .pagination import MoviePagination
from .permissions import CheckMovieStatus

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class DirectorListViewSet(generics.ListCreateAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class DirectorDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



class ActorListViewSet(generics.ListCreateAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



class ActorDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CountryViewSet(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class MovieListViewSet(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializers
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['movie_name']
    ordering_fields = ['created_at']
    filterset_class = MovieFilter
    pagination_class = MoviePagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



class MovieDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckMovieStatus]


class MovieLanguageViewSet(viewsets.ModelViewSet):
    queryset = MovieLanguage.objects.all()
    serializer_class = MovieLanguageSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



class MovieMomentsViewSet(viewsets.ModelViewSet):
    queryset = MovieMoments.objects.all()
    serializer_class = MovieMomentsSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class ReviewListViewSet(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permission_classes = [permissions.IsAuthenticated]

class ReviewDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permission_classes = [permissions.IsAuthenticated]


class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



class FavoriteItemViewSet(viewsets.ModelViewSet):
    queryset = FavoriteItem.objects.all()
    serializer_class = FavoriteItemSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

