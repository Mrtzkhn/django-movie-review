from django.db import models
from django.contrib.auth.models import AbstractUser

import os


class User(AbstractUser):
    is_admin = models.BooleanField(default=False)
    email = models.EmailField(unique=True)
    avatar = models.ImageField(upload_to='user_avatar', blank=True, null=False, default='default_user.png')

    def __str__(self):
        return self.username

    def delete(self, *args, **kwargs):
        # Check if there's an avatar to delete
        if self.avatar and self.avatar != 'default_user.png':
            # Build the full path to the file
            avatar_path = self.avatar.path
            if os.path.isfile(avatar_path):
                os.remove(avatar_path)  # Delete the avatar file

        # Call the original delete method to delete the user
        super().delete(*args, **kwargs)
