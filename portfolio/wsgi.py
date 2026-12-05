"""
WSGI config for portfolio project.
Exposes both `application` (standard Django WSGI) and `app` (Vercel Python runtime).
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio.settings')

application = get_wsgi_application()
app = application
