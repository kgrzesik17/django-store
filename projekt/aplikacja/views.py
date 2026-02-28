from django.shortcuts import render

# Create your views here.
def glowny_widok(request):
    # return render(request, 'aplikacja/product/list/html', {})
    return render(request, 'aplikacja/product/list.html', {})