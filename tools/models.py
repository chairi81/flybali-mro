from django.db import models

class SpecialTool(models.Model):
    name = models.CharField(max_length=100)
    part_number = models.CharField(max_length=100, blank=True, null=True)
    serial_number = models.CharField(max_length=100, unique=True)
    last_calibrated = models.DateField(blank=True, null=True)
    next_due_date = models.DateField(blank=True, null=True)
    certificate = models.FileField(upload_to='certificates/', blank=True, null=True, help_text="Upload PDF, PNG, or JPEG")

    def __str__(self):
        return f"{self.name} (S/N: {self.serial_number})"