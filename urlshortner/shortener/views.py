from django.shortcuts import render, redirect, get_object_or_404
from .forms import URLForm
from .models import URL
from .utils import generate_short_code

def home(request):
    form = URLForm()
    short_url = None

    if request.method == 'POST':
        form = URLForm(request.POST)
        if form.is_valid():
            long_url = form.cleaned_data['long_url']
            existing = URL.objects.filter(long_url=long_url).first()
            if existing:
                short_url = request.build_absolute_uri('/') + existing.short_code
            else:
                short_code = generate_short_code()
                while URL.objects.filter(short_code=short_code).exists():
                    short_code = generate_short_code()
                url = URL.objects.create(long_url=long_url, short_code=short_code)
                short_url = request.build_absolute_uri('/') + short_code

    return render(request, 'shortener/home.html', {'form': form, 'short_url': short_url})

def redirect_short_url(request, short_code):
    url = get_object_or_404(URL, short_code=short_code)
    return redirect(url.long_url)
