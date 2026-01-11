'''1.Terminal
pip install django-allauth
pip install "django-allauth[socialaccount]"

'''

'''2.settings
AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
]
'''
'''3.installed_app
allauth',
'allauth.account',
'allauth.socialaccount',
'allauth.socialaccount.providers.github',
'allauth.socialaccount.providers.google',
'''

'''4.middlewhere
"allauth.account.middleware.AccountMiddleware",
'''

'''5.urls
path('accounts/', include('allauth.urls')),
'''

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'