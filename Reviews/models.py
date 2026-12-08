from django.db import models
from accounts.models import User
from course_manage.models import Course
from django.core.validators import MinValueValidator,MaxValueValidator
from Enrolled_manage.models import Enrollment
# Create your models here.
class Review(models.Model):

        student=models.ForeignKey(User,on_delete=models.CASCADE)

        course=models.ForeignKey(Course,on_delete=models.CASCADE)

        feedback=models.TextField(null=True)

        rating=models.DecimalField(max_digits=3,decimal_places=1,validators=[MinValueValidator(1),
                                             MaxValueValidator(10)],null=True)

        created_at=models.DateTimeField(auto_now_add=True)

        updated_at = models.DateTimeField(auto_now=True)

        def __str__(self):
            return f"{self.student.username} - {self.course.name}"

