from django.http import HttpRequest
from django.shortcuts import render


def about(request: HttpRequest):
	return render(request, 'pages/about.html')


def rules(request: HttpRequest):
	return render(request, 'pages/rules.html')
