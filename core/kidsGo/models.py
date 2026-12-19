from django.db import models
from django.core.validators import RegexValidator


class TransportApplication(models.Model):

    # Relationship Choices
    class Relationship(models.TextChoices):
        FATHER = 'father', 'Father'
        MOTHER = 'mother', 'Mother'
        GRANDPARENT = 'grandparent', 'Grandparent'
        GUARDIAN = 'guardian', 'Legal Guardian'
        OTHER = 'other', 'Other'


    # Service Type Choices
    class ServiceType(models.TextChoices):
        HOME_TO_SCHOOL = 'home_to_school', 'Home to School'
        SCHOOL_TO_HOME = 'school_to_home', 'School to Home'
        BOTH_WAYS = 'both_ways', 'Both Ways'


    # Application Status
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        CONTACTED = 'contacted', 'Contacted'
        APPROVED = 'approved', 'Approved'
        REJECTED = 'rejected', 'Rejected'


    # Phone Number Validation
    phone_validator = RegexValidator(
        regex=r'^\+?[0-9][0-9\s()-]{5,18}[0-9]$',
        message='Enter a valid phone number.'
    )


    # 1. Student Information

    student_name = models.CharField(
        max_length=150
    )

    student_class = models.CharField(
        max_length=50
    )

    school_name = models.CharField(
        max_length=200
    )

    school_address = models.TextField()


    # 2. Parent Information

    parent_name = models.CharField(
        max_length=150
    )

    relationship = models.CharField(
        max_length=20,
        choices=Relationship.choices
    )

    phone_number = models.CharField(
        max_length=20,
        validators=[phone_validator]
    )

    alternative_phone = models.CharField(
        max_length=20,
        blank=True,
        validators=[phone_validator]
    )


    # 3. Home Address & Transportation

    home_address = models.TextField()

    nearby_landmark = models.CharField(
        max_length=200,
        blank=True
    )

    service_type = models.CharField(
        max_length=30,
        choices=ServiceType.choices
    )


    # Admin Management

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )


    # Timestamps

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )


    def __str__(self):
        return f"{self.student_name} - {self.parent_name}"


    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Transport Application'
        verbose_name_plural = 'Transport Applications'