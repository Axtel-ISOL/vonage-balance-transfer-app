# Gestor de Transferencias de Saldo Vonage

Una aplicación web Streamlit para gestionar transferencias de saldo entre cuentas Vonage.

## Características

- **Autenticación Segura**: Inicio de sesión con credenciales de la API de Vonage
- **Transferencias de Saldo**: Transfiere fondos entre cuentas Vonage
- **Montos Preconfigurados**: Selección rápida de cantidades comunes ($5, $10, $25, $50, $100)
- **Consulta de Saldo**: Verifica saldos de cuenta con credenciales separadas
- **UI/UX Mejorada**: Interfaz moderna y responsiva con retroalimentación visual

## Desarrollo Local

### Requisitos Previos

- Python 3.8 o superior
- Gestor de paquetes pip

### Instalación

1. Clona este repositorio:
```bash
git clone <url-de-tu-repo>
cd vonage-balance-transfer-app
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

3. Ejecuta la aplicación:
```bash
streamlit run app.py
```

La aplicación se abrirá en tu navegador predeterminado en `http://localhost:8501`

## Despliegue en Streamlit Cloud

### Paso 1: Subir a GitHub

1. Inicializa el repositorio git (si no lo has hecho):
```bash
git init
git add .
git commit -m "Commit inicial"
```

2. Crea un nuevo repositorio en GitHub

3. Sube tu código:
```bash
git remote add origin <url-de-tu-repo-github>
git branch -M main
git push -u origin main
```

### Paso 2: Desplegar en Streamlit Cloud

1. Ve a [share.streamlit.io](https://share.streamlit.io)
2. Inicia sesión con tu cuenta de GitHub
3. Haz clic en "New app"
4. Selecciona tu repositorio: `<tu-usuario>/vonage-balance-transfer-app`
5. Establece la ruta del archivo principal: `app.py`
6. Haz clic en "Deploy"

Tu aplicación estará en vivo en: `https://<nombre-de-tu-app>.streamlit.app`

## Uso

### 1. Autenticación
- Ingresa tu API Key y API Secret de Vonage
- Haz clic en "Conectar" para validar e iniciar sesión
- Las credenciales se almacenan solo durante la sesión actual

### 2. Transferir Saldo
- Ingresa el API Key de la cuenta origen
- Ingresa el API Key de la cuenta destino
- Selecciona una cantidad usando los botones preconfigurados o ingresa un monto personalizado
- Opcionalmente agrega una nota de referencia
- Haz clic en "Transferir Fondos" para ejecutar la transferencia

### 3. Consultar Saldo
- En la sección "Consultar Saldo de Cuenta"
- Ingresa el API Key y API Secret de la cuenta
- Haz clic en "Consultar Saldo" para ver el saldo

## Notas de Seguridad

- Todas las credenciales son solo de sesión y nunca se almacenan permanentemente
- Las credenciales de la API se transmiten de forma segura a través de HTTPS
- No se guarda ni se almacena en caché ninguna información de cuenta

## Documentación de la API

Esta aplicación utiliza la API de Transferencia de Saldo de Vonage:
- [Documentación de la API de Vonage](https://developer.vonage.com/)

## Requisitos

- `streamlit>=1.28.0`
- `requests>=2.31.0`

## Licencia

Este proyecto se proporciona tal cual para gestionar transferencias de cuentas Vonage.

## Soporte

Para problemas o preguntas sobre:
- **La API de Vonage**: Contacta al [Soporte de Vonage](https://www.vonage.com/support/)
- **Esta Aplicación**: Abre un issue en este repositorio
