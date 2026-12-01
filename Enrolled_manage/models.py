from django.db import models

# Create your models here.
from django.db import models

from accounts.models import User

from course_manage.models import Course

class Enrollment(models.Model):

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    STATUS_CHOICES = (

        ("Active","Active"),
        ("None Active","None Active"),
    )

    status = models.CharField(max_length=50,choices=STATUS_CHOICES,default="Active")
    
    created_by = models.ForeignKey(User,on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    enrollment_date=models.DateField()

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.created_by}-{self.course}"

    class Meta:

        unique_together = ("course","created_by")