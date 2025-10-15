import os
from vercel_wsgi import handle

# Ensure Django settings are configured
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Tablet_Info.settings")

from django.core.wsgi import get_wsgi_application  # noqa: E402

application = get_wsgi_application()


def handler(event, context):
    return handle(event, context, application)

