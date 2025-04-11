from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _


class CustomMinimumLengthValidator:
    def validate(self, password, user=None):
        if len(password) < 8:
            raise ValidationError(
                _("Le mot de passe doit contenir au moins 8 caractères."),
                code="password_too_short",
            )

    def get_help_text(self):
        return _("Votre mot de passe doit contenir au moins 8 caractères.")
