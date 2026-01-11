'''1.Terminal
pip install django

pip install django restframework

pip install pillow

django-admin startproject mysite

cd mysite

python manage.py startapp
'''
'''2.settings
1.import os
from dotenv import load_dotenv
2.load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
3.'app',
'rest_framework',
4.LANGUAGE_CODE = 'en'

TIME_ZONE = 'Asia/Bishkek'
5.STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')


MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'

6.pip install python-dotenv  (terminal)
'''
'''3.urls
1.from django.conf import settings
from django.conf.urls.static import static
2.+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
'''


'''model-translation
1.pip install django-modeltranslation  (terminal)
2.settings

USE_L10N = True

LANGUAGES = (
    ('en', 'English'),
    ('ru', 'Russian'),
    ('ky', 'Kyrgyz')
)

MODELTRANSLATION_DEFAULT_LANGUAGE = 'en'
MODELTRANSLATION_LANGUAGES = ('en', 'ru', 'ky')
3.'django.middleware.locale.LocaleMiddleware',          (middlwhere)
4.    'modeltranslation',                               (installed_apps)
5.  urls
from django.conf.urls.i18n import i18n_patterns
'''


