from django.http import HttpResponse

def home(request):
    return HttpResponse("Bem-vindo à página inicial!")

def contato(request):
    return HttpResponse("Página de contato")
