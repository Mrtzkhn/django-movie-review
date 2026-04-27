from django.contrib import admin
from django.utils.text import slugify

from .models import User


class UserAdmin(admin.ModelAdmin):
    # Specify which fields to display in the list view in the admin panel
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_admin')

    # Define custom actions in the admin panel (this one for deleting users)
    actions = ['delete_users']  # Custom delete action only

    # Overriding save_model method to customize saving logic in the admin panel
    def save_model(self, request, obj, form, change):
        # Retrieve the user instance but do not save yet
        user = form.save(commit=False)

        # Access the avatar field from the form
        avatar = form.cleaned_data.get('avatar')

        if avatar:
            # Set a custom avatar filename using the username, ensuring it’s unique and clean
            avatar.name = f"{slugify(user.username)}_{avatar.name}"
            user.avatar = avatar  # Assign the avatar to the user object

        # Save the user object (now with the avatar updated)
        user.save()

        # Call the parent method to handle the rest of the saving logic
        super().save_model(request, user, form, change)

    # Custom action to delete users. Avatar deletion is handled by the model’s delete method.
    def delete_users(self, request, queryset):
        for user in queryset:
            user.delete()  # Call the delete method of the User model, which handles avatar deletion
        self.message_user(request, "Selected users have been deleted.")

    delete_users.short_description = "Delete selected users"  # Description shown in the admin UI

    # Override the get_actions method to remove the default 'delete selected' action
    def get_actions(self, request):
        actions = super().get_actions(request)
        # Remove the default 'delete selected' action
        if 'delete_selected' in actions:
            del actions['delete_selected']
        return actions


# Register the User model with the custom UserAdmin class
admin.site.register(User, UserAdmin)
