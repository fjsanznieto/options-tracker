# Contributing

¡Gracias por tu interés en contribuir a Options Tracker!

## Guía de Contribución

### Requisitos Previos

- Python 3.9 o superior
- Git
- pip o conda

### Configuración de Desarrollo

1. Fork y clona el repositorio
```bash
git clone https://github.com/tu-usuario/options-tracker.git
cd options-tracker
```

2. Crea un virtual environment
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instala las dependencias de desarrollo
```bash
pip install -r requirements-dev.txt
```

4. Crea un archivo `.env` con tus credenciales
```bash
cp .env.example .env
# Edita .env con tu MARKETDATA_API_KEY
```

### Hacer Cambios

1. Crea una rama feature
```bash
git checkout -b feature/tu-feature
```

2. Haz tus cambios y escribe tests

3. Ejecuta el linting y tests
```bash
# Lint
flake8 src/
black src/

# Tests
pytest
```

4. Commit y push
```bash
git commit -m "feat: descripción de tu feature"
git push origin feature/tu-feature
```

5. Abre un Pull Request

### Convenciones de Código

- Usa black para formateo
- Sigue PEP 8
- Agrega docstrings a funciones públicas
- Escribe tests para nuevas funcionalidades
- Usa type hints donde sea posible

### Reportar Bugs

Si encuentras un bug, abre un issue con:
- Descripción clara del problema
- Pasos para reproducirlo
- Comportamiento esperado vs actual
- Tu entorno (Python version, OS, etc)

### Preguntas

Si tienes preguntas, abre una Discussion en el repositorio.

## Código de Conducta

- Sé respetuoso
- Acepta crítica constructiva
- Enfócate en lo mejor para la comunidad
