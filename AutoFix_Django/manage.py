#!/usr/bin/env python
import os
import sys
from dotenv import load_dotenv  # <-- 1. Importar

def main():
    load_dotenv()  # <-- 2. Carregar o arquivo .env
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'oficina_prj.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django..."
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()