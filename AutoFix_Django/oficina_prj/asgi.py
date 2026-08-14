import os
from django.core.asgi import get_asgi_application
from dotenv import load_dotenv  # <-- Importar

load_dotenv()  # <-- Carregar

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'oficina_prj.settings')

application = get_asgi_application()
