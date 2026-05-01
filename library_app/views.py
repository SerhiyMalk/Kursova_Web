from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Shelves, Book, Comments, ClubBook
from .forms import ShelfStatusForm
from django.shortcuts import render
from .models import Shelves


def book_reviews(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    
    if request.method == 'POST':
        # Отримуємо текст з форми
        comment_text = request.POST.get('text')
        
        if comment_text:
            # Зберігаємо в базу з правильними назвами полів: user та content!
            Comments.objects.create(
                user=request.user, 
                book=book, 
                content=comment_text
            )
            return redirect('book_reviews', book_id=book.id)

    # Отримуємо коментарі (сортуємо від найновіших до найстаріших за датою)
    comments = Comments.objects.filter(book=book).order_by('-created_at')
    
    context = {
        'book': book,
        'comments': comments
    }
    return render(request, 'library_app/reviews.html', context)


def my_shelf(request):
    shelf_items = Shelves.objects.select_related('book').all()
    context = {'shelf_items': shelf_items}
    return render(request, 'library_app/shelf.html', context)

# Логіка оновлення статусу
def update_status(request, item_id):
    if request.method == 'POST':
        # Знаходимо книгу на полиці за її ID
        item = get_object_or_404(Shelves, id=item_id)
        # Отримуємо новий статус з HTML-форми
        new_status = request.POST.get('status')
        
        # Перевіряємо, чи статус валідний, і зберігаємо
        valid_statuses = ['Планую прочитати', 'Читаю', 'Прочитано']
        if new_status in valid_statuses:
            item.status = new_status
            item.save()
            
    return redirect('my_shelf') # Повертаємо користувача назад на полицю

# Логіка видалення
def remove_from_shelf(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(Shelves, id=item_id)
        item.delete() # Видаляємо запис із бази даних
        
    return redirect('my_shelf')

def my_shelf(request):
    # Поки що беремо всі записи з полиць. 
    # Пізніше, коли додасте авторизацію, тут буде фільтр: Shelves.objects.filter(user=request.user)
    shelf_items = Shelves.objects.select_related('book').all()
    
    # Передаємо ці дані в наш шаблон
    context = {
        'shelf_items': shelf_items
    }
    return render(request, 'library_app/shelf.html', context)



def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    
    # Шукаємо, чи є вже ця книга на полиці у поточного користувача
    shelf_item = None
    if request.user.is_authenticated:
        shelf_item = Shelves.objects.filter(user=request.user, book=book).first()

    if request.method == 'POST':
        # Тільки авторизовані можуть керувати полицею [cite: 35]
        if not request.user.is_authenticated:
            return redirect('login')

        # Обробка додавання або оновлення статусу
        if 'update_shelf' in request.POST:
            form = ShelfStatusForm(request.POST, instance=shelf_item)
            if form.is_valid():
                new_shelf_item = form.save(commit=False)
                new_shelf_item.user = request.user
                new_shelf_item.book = book
                new_shelf_item.save()
                return redirect('book_detail', book_id=book.id)
        
        # Обробка видалення з полиці [cite: 26]
        elif 'remove_from_shelf' in request.POST and shelf_item:
            shelf_item.delete()
            return redirect('book_detail', book_id=book.id)

    # Ініціалізуємо форму поточним статусом або порожньою
    form = ShelfStatusForm(instance=shelf_item)

    context = {
        'book': book,
        'shelf_item': shelf_item,
        'form': form,
    }
    return render(request, 'book_detail.html', context)

def club_book(request):
    # Шукаємо єдину активну книгу клубу
    active_club_book = ClubBook.objects.filter(is_active=True).first()
    
    # Якщо активної книги зараз немає
    if not active_club_book:
        return render(request, 'library_app/club_book.html', {'book': None})
        
    book = active_club_book.book
    
    # Логіка додавання коментаря (майже така ж, як у відгуках)
    if request.method == 'POST' and request.user.is_authenticated:
        comment_text = request.POST.get('text')
        if comment_text:
            Comments.objects.create(user=request.user, book=book, content=comment_text)
            return redirect('club_book')

    # Хронологічне відображення: від старих до нових (за датою створення)
    comments = Comments.objects.filter(book=book).order_by('created_at')
    
    context = {
        'book': book,
        'comments': comments
    }
    return render(request, 'library_app/club_book.html', context)