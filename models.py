'''1.models
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.contrib.auth.models import AbstractUser

USER_ROLE = (
    ('seller', 'seller'),
    ('client', 'client')d
)

class UserProfile(AbstractUser):
    role = models.CharField(max_length=10, choices=USER_ROLE, default='client')
    phone_number = PhoneNumberField(default='KG', null=True, blank=True)
'''
'''2.settings
"phonenumber_field",  (installed_apps)
AUTH_USER_MODEL = 'app.UserProfile' 
'''

'''3.Terminal
pip install "django-phonenumber-field[phonenumberslite]"
pip install "django-phonenumber-field[phonenumbers]"
'''
'''models-rating
1.rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)
models-avg rating
         def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum([review.stars for review in reviews]) / reviews.count(), 1)
        return 0
2. get_avg_rating = serializers.SerializerMethodField()
get_avg_rating (fields)
3.   def get_avg_rating(self, obj):
        return obj.get_avg_rating()
'''
'''
models-multiselectfield
1.from multiselectfield import MultiSelectField
2.TYPE_CHOICES = (
        ('144p', '144p'),
        ('360p', '360p'),
        ('480p', '480p'),
        ('720p', '720p'),
        ('1080p', '1080p'),
    )

    types = MultiSelectField(max_length=32, choices=TYPE_CHOICES, max_choices=5)'''

