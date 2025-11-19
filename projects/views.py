from django.shortcuts import render, redirect
from .models import Project, ContactMessage

# Create your views here.
def home_page(request):
     
    published_projects = Project.objects.filter(status='published')
    if request.method == 'POST':
        # استقبال البيانات من النموذج
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if not name or not email or not message:
            # إرجاع رسالة خطأ للزبون
            return render(request, 'pages/index.html', {
                'error': 'Please fill in all fields.',
                'projects': published_projects
            })

        # حفظ الرسالة في قاعدة البيانات
        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )
        return redirect('home')  # إعادة توجيه للصفحة الرئيسية بعد الإرسال
    
    # إرسال البيانات إلى القالب
    context = {
        'projects': published_projects
    }
    return  render(request , 'pages/index.html',context)
