from django.db import models

# Create your models here.



class Countries(models.Model):
    name = models.CharField(max_length=150, unique=True)
    abrev = models.CharField(max_length=10, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Departments(models.Model):
    name = models.CharField(max_length=150)
    abrev = models.CharField(max_length=10, blank=True, null=True)
    id_country = models.ForeignKey(
        Countries, on_delete=models.CASCADE, related_name="Departments"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.name
    




class City(models.Model):
  
    name = models.CharField(max_length=100)
    abrev = models.CharField(max_length=10, blank=True, null=True)
    Departments = models.ForeignKey("Departments", on_delete=models.CASCADE, related_name="City")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Users(models.Model):
    firstname = models.CharField(max_length=50)
    lastname = models.CharField(max_length=50, blank=True, null=True)
    mobile_phone = models.CharField(max_length=15, unique=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(max_length=150, unique=True)
    password = models.TextField()
    id_city = models.ForeignKey(
        City, on_delete=models.SET_NULL, null=True, blank=True, related_name="users"
    )
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.firstname} {self.lastname}"
  #2725