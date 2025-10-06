from django.db import models

class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='news/', null=True, blank=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title


class Announcement(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title


class Faculty(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='faculties/', null=True, blank=True)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='teachers')
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to='teachers/', null=True, blank=True)

    def __str__(self):
        return self.name


class Contact(models.Model):
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    address = models.TextField()
    map_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.phone
