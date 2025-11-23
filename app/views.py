from django.shortcuts import redirect,render
from app.models import Book
from app.forms import BookForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
# Create your views here.
@login_required
def home(request):
    books=Book.objects.all()
    return render(request,'app/home.html',{'books':books})
def detail(request,id):
    book=Book.objects.get(id=id)
    return render(request,'app/book_detail.html',{'book':book})
def add_book(request):
    if request.method=='POST':
        form=BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_success')
    else:        
        form=BookForm()
    return render(request,'app/add_book.html',{'form':form})
def success_view(request):
    return render(request,'app/success.html')

def register(request):
    if request.method=='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid:
            form.save()
            return redirect('login')
    else:
        form=UserCreationForm()
    return render(request,'app/register.html',{'form':form})
