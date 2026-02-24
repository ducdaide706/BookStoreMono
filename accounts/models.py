from django.db import models
from django.contrib.auth.models import AbstractUser

class Customer(AbstractUser):
    # id tự động tạo
    name = models.CharField(max_length=150)  # có thể dùng first_name + last_name của AbstractUser
    email = models.EmailField(unique=True)
    
    # password đã có sẵn trong AbstractUser
    
    USERNAME_FIELD = 'email'           # đăng nhập bằng email thay vì username
    REQUIRED_FIELDS = ['name', 'username']  # username vẫn cần vì AbstractUser
    
    class Meta:
        db_table = 'customer'
        
    def __str__(self):
        return self.email