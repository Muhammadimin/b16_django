from django.urls import path
from . import views
# from .views import 


urlpatterns = [
    path('main/',views.MainPageView.as_view(),name='main_page'),
    path('movie/<int:pk>/', views.MovieDetailView.as_view(), name='movie_detail'),
    path('category/<str:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path("add-movie/", views.MovieCreateView.as_view(), name="add_movie"),
    path('add-genre/', views.GenreCreateView.as_view(), name='add_genre'),
    path('add-category/', views.CategoryCreateView.as_view(), name='add_category'),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("change-movie/<int:pk>/", views.MovieUpdateView.as_view(), name="change_movie"),
    path("movie/delete/<int:pk>/", views.MovieDeleteView.as_view(), name="delete_movie")
]