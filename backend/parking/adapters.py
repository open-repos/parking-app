from allauth.account.adapter import DefaultAccountAdapter


class NoUsernameAccountAdapter(DefaultAccountAdapter):
    def save_user(self, request, user, form, commit=True):
        user = super().save_user(request, user, form, commit=False)
        user.username = None  # Supprime le champ username
        user.save()
        return user

    def clean_username(self, username, shallow=False):
        return None
