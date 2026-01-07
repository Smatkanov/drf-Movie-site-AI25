from django.contrib import admin

from .models import (UserProfile,Director,Actor,Genre,Country,Movie,
                    MovieLanguage,MovieMoments,Review,Favorite,FavoriteItem)



class MovieMomentsInLine(admin.TabularInline):
    model = MovieMoments
    extra = 1

class MovieLanguageInLine(admin.TabularInline):
    model = MovieLanguage
    extra = 1


class MovieAdmin(admin.ModelAdmin):
    inlines = [MovieMomentsInLine,MovieLanguageInLine]

admin.site.register(UserProfile)
admin.site.register(Director)
admin.site.register(Actor)
admin.site.register(Genre)
admin.site.register(Country)
admin.site.register(Movie, MovieAdmin)
admin.site.register(Review)
admin.site.register(Favorite)
admin.site.register(FavoriteItem)


