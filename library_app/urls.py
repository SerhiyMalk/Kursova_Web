from django.urls import path
from . import views

urlpatterns = [
    path('my-shelf/', views.my_shelf, name='my_shelf'),
    path('update-status/<int:item_id>/', views.update_status, name='update_status'),
    path('remove-book/<int:item_id>/', views.remove_from_shelf, name='remove_from_shelf'),
    
    # НОВИЙ МАРШРУТ: Сторінка відгуків для конкретної книги
    path('book/<int:book_id>/reviews/', views.book_reviews, name='book_reviews'),
    path('club/', views.club_book, name='club_book'),
]