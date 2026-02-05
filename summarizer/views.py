from django.shortcuts import render
from django.http import JsonResponse
from summarizer.utils import summarize_text

def summarize(request):
    if request.method == 'POST':
        data = request.POST
        text = data.get('text', '')
        summary = summarize_text(text)
        return JsonResponse({'summary': summary})
    return JsonResponse({'error': 'Invalid request method'})

# Create your views here.
