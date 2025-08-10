from django.db import models
from django.contrib.auth.models import  AbstractBaseUser, BaseUserManager  

# Create your models here.

class MyAccountManager (BaseUserManager):
    def create_user (self , first_name, last_name, user_name, email ,  password = None , ):#phone_number

        if not email:
            raise ValueError('you must have an email address')

        if not user_name:
            raise ValueError ('you must have an user name') 

        user = self.model(
        first_name = first_name,
        last_name = last_name,
        user_name = user_name,
        email = self.normalize_email(email)
        )
        user.set_password(password)
        user.save(using= self._db)
        return user


    def create_superuser (self, first_name, last_name, user_name, email, password):
        user = self.create_user(
            first_name = first_name,
            last_name  = last_name,
            user_name  = user_name,   
            email      = email,
            password   = password,   
        )
        user.is_admin      = True
        user.is_active     = True
        user.is_superadmin = True
        user.is_staff      = True
        user.save(using = self._db)
        return user
class Account (AbstractBaseUser):
    first_name= models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    user_name = models.CharField (max_length=50 , unique=True)
    email     = models.EmailField(max_length=100 , unique=True)
    phone_number = models.CharField(max_length=50)

    date_joined = models.DateTimeField(auto_now_add = True)
    last_login  = models.DateTimeField (auto_now = True)
    is_admin    = models.BooleanField(default= False)
    is_staff    = models.BooleanField(default= False)
    is_superadmin    = models.BooleanField(default= False)
    is_active    = models.BooleanField(default= False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name' , 'last_name' , 'user_name']
    # هيطلب منك في صفحة الادمن

    objects = MyAccountManager()

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj= None):
        return self.is_admin

    def has_module_perms(self, add_label):
        return True
      
#AUTH_USER_MODEL = accounts.Account
#   (تحت خانة التمبلت)





