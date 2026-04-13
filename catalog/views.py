from django.shortcuts import render
from .forms import BookForm
from django.contrib.auth.decorators import login_required

@login_required
def index(request):
    form = BookForm()
    return render(request, 'catalog/index.html', {'form': form})