from django.db import models

# Create your models here.


class Project(models.Model):
    # الخيارات للحالة (اختياري)
    STATUS_CHOICES = (
        ('draft', 'مسودة'),
        ('published', 'منشور'),
    )

    title = models.CharField(max_length=200, verbose_name="عنوان المشروع")
    description = models.TextField(verbose_name="وصف المشروع")
    image = models.ImageField(
        upload_to='projects/', verbose_name="صورة المشروع", blank=True, null=True)
    project_url = models.URLField(
        verbose_name="رابط المشروع", blank=True, null=True)
    github_url = models.URLField(
        verbose_name="رابط GitHub", blank=True, null=True)
    # علشان نتحكم إذا كان المشروع هيتعرض ولا لاء
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default='draft', verbose_name="الحالة")
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="تاريخ الإنشاء")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "مشروع"
        verbose_name_plural = "المشاريع"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"
