from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .models import Event
from .forms import ContactForm

# --- 1. 年表（トップページ） ---
def index(request):
    events = Event.objects.order_by('date')
    context = {'events': events}
    return render(request, 'history/index.html', context)

# --- 2. お問い合わせフォーム ---
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            subject = 'お問い合わせがありました'
            message = f"""
            お名前: {form.cleaned_data['name']}
            メール: {form.cleaned_data['email']}
            内容:
            {form.cleaned_data['message']}
            """
            sender = form.cleaned_data['email']
            recipients = ['admin@example.com']
            send_mail(subject, message, sender, recipients)
            return redirect('index')
    else:
        form = ContactForm()

    return render(request, 'history/contact.html', {'form': form})

# --- 3. プロフィール画面 ---
def profile(request):
    return render(request, 'history/profile.html')

# --- 4. チャンネル一覧（リンク集） ---
def links(request):
    return render(request, 'history/links.html')