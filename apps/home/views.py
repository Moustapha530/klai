from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

def health(request: HttpRequest) -> HttpResponse:
    return HttpResponse('Ok', status=200)