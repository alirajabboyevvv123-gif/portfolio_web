from django.db import models


class Project(models.Model):
    image = models.ImageField()
    title = models.CharField()
    about = models.CharField()
    link = models.CharField()

    def __str__(self):
        return self.title





class Servis(models.Model):
    image = models.ImageField()
    title = models.CharField()
    about = models.CharField()

    def __str__(self):
        return self.title



class Termin(models.Model):
    image = models.ImageField()
    about = models.CharField()
    full_name = models.CharField()
    job = models.CharField()

    def __str__(self):
        return self.full_name



class Contact(models.Model):
    name = models.CharField()
    gmail = models.CharField()
    subject = models.CharField()
    message = models.TextField()

    def __str__(self):
        return self.name
