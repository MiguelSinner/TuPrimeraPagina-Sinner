# Proyecto Padel Django

Este proyecto permite cargar y listar jugadores de padel usando Django.

## Estructura del proyecto
- club/: app principal con modelos y vistas de jugadores
- padel_django/: carpeta del proyecto Django (settings, urls)
- templates/: templates HTML
- venv/: entorno virtual
- db.sqlite3: base de datos
- manage.py: archivo de gestión de Django
- requirements.txt: dependencias

## Cómo probarlo
1. Activar entorno virtual
2. Instalar dependencias: pip install -r requirements.txt
3. Aplicar migraciones: python manage.py migrate
4. Correr servidor: python manage.py runserver
5. Abrir navegador en http://127.0.0.1:8000/
6. Probar agregar jugadores en /jugadores/nuevo/
