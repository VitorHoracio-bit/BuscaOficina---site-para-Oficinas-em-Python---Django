import os
from django.core.wsgi import get_wsgi_application
from dotenv import load_dotenv  # <-- Importar

load_dotenv()  # <-- Carregar

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'oficina_prj.settings')

application = get_wsgi_application()