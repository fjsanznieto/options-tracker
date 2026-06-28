# Options Tracker

Aplicación Python para seguimiento y búsqueda de opciones financieras en el mercado USA.

## Características

- 📊 Búsqueda de opciones en tiempo real
- 📈 Seguimiento de precios y volatilidad
- 🔔 Alertas personalizables
- 📱 API REST para consultas
- 🗂️ Análisis técnico integrado

## Requisitos

- Python 3.9+
- pip o conda

## Instalación

```bash
git clone https://github.com/fjsanznieto/options-tracker.git
cd options-tracker
pip install -r requirements.txt
```

## Configuración

1. Copia el archivo de ejemplo de configuración:
```bash
cp .env.example .env
```

2. Configura tu token de marketdata.app en `.env`:
```
MARKETDATA_API_KEY=tu_token_aqui
```

## Uso

### Script básico
```python
from src.tracker import OptionsTracker

tracker = OptionsTracker()
options = tracker.search_by_symbol('AAPL')
print(options)
```

### API REST
```bash
python -m src.api.server
# Accede a http://localhost:5000
```

## Estructura del Proyecto

```
options-tracker/
├── src/
│   ├── api/           # API REST
│   ├── tracker.py     # Lógica principal
│   ├── config.py      # Configuración
│   └── utils/         # Utilidades
├── tests/             # Tests unitarios
├── docs/              # Documentación
├── requirements.txt   # Dependencias
├── .env.example       # Ejemplo de variables de entorno
└── README.md
```

## API Reference

### Buscar opciones por símbolo
```
GET /api/options/search?symbol=AAPL&expiration=2026-07-17
```

### Obtener información de contrato
```
GET /api/options/:contract_id
```

## Desarrollo

```bash
# Instalar dependencias de desarrollo
pip install -r requirements-dev.txt

# Ejecutar tests
pytest

# Lint
flake8 src/

# Formateo de código
black src/
```

## Licencia

MIT

## Contribuciones

Las contribuciones son bienvenidas. Por favor abre un Issue o Pull Request.
