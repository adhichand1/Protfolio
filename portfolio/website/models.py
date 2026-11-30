from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=100)
    designation = models.CharField(max_length=200)
    short_bio = models.TextField()

    email = models.EmailField()
    phone = models.CharField(max_length=20)

    location = models.CharField(max_length=100)

    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)

    resume = models.FileField(
        upload_to="resume/",
        blank=True,
        null=True
    )

    profile_image = models.ImageField(
        upload_to="profile/",
        blank=True,
        null=True
    )

    years_experience = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name