from django.db import models
from Enrolled_manage.models import Enrollment
from django.core.validators import MaxValueValidator,MinValueValidator

# Create your models here.
class Review(models.Model):

    enrollment=models.OneToOneField(Enrollment,on_delete=models.CASCADE)

    feedback=models.CharField(max_length=200)

    rating=models.DecimalField(max_digits=3,decimal_places=1,validators=[MinValueValidator(1),MaxValueValidator(10)])

    created_at=models.DateTimeField(auto_now_add=True)

    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.enrollment.created_by}-{self.rating}"