# 🛡️ Saint Figures: Brave Shop (Web)

Plataforma de comercio electrónico temático desarrollada con **Django (Python)**. El proyecto simula una tienda de figuras de colección con un sistema de categorización basado en "Rangos de Armadura" (Bronce, Plata, Oro, Divina).

## 🚀 Características Principales
* **Catálogo Dinámico:** Renderizado de productos según su categoría (Armaduras) utilizando el motor de plantillas de Django.
* **Gestión de Base de Datos:** Modelos relacionales para manejar stock, precios y descripciones de figuras.
* **Interfaz Temática:** Estilos CSS personalizados por tipo de armadura (ver `static/css/armaduras/`).
* **Arquitectura MVT:** Implementación limpia del patrón Modelo-Vista-Template.

## 🛠️ Tecnologías
* **Backend:** Python 3, Django 5.2.7
* **Frontend:** HTML5, CSS3
* **Base de Datos:** SQLite3 (Entorno de desarrollo)

## 📦 Instalación
1. Clonar el repositorio.
2. Crear entorno virtual: `python -m venv venv`
4. Ejecutar migraciones: `python manage.py migrate`
5. Correr servidor: `python manage.py runserver`
