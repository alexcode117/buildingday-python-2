# 📚 Guía Completa de Scripts para Hive Blockchain

Este proyecto contiene una colección de scripts en Python para interactuar con la blockchain de Hive. Estos scripts te permiten realizar diversas operaciones como publicar posts, comentar, votar, transferir fondos y más.

## 📋 Tabla de Contenidos

- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Scripts Disponibles](#scripts-disponibles)
  - [1. Publicar un Post](#1-publicar-un-post-broadcast_postpy)
  - [2. Comentar en un Post](#2-comentar-en-un-post-broadcast_commentpy)
  - [3. Votar en un Post](#3-votar-en-un-post-broadcast_votepy)
  - [4. Transferir Fondos](#4-transferir-fondos-broadcast_fundspy)
  - [5. Enviar Custom JSON (Genérico)](#5-enviar-custom-json-genérico-broadcast_custom_jsonpy)
  - [6. Enviar Asistencia](#6-enviar-asistencia-broadcast_attendancepy)
  - [7. Obtener Balance](#7-obtener-balance-get_balancepy)
  - [8. Escuchar Asistencias](#8-escuchar-asistencias-get_attendancepy)

---

## 🔧 Requisitos Previos

Antes de comenzar, necesitas tener instalado:

1. **Python 3.7 o superior** - Puedes descargarlo desde [python.org](https://www.python.org/downloads/)
2. **Una cuenta en Hive** - Si no tienes una, puedes crearla en [HiveOnboard](https://hiveonboard.com/)
3. **Claves de tu cuenta de Hive** - Necesitarás tus claves privadas (Posting Key y Active Key)

### ¿Qué son las claves de Hive?

Hive utiliza diferentes tipos de claves para diferentes operaciones:

- **Posting Key**: Se usa para operaciones sociales (publicar posts, comentar, votar). Es la más segura para uso diario.
- **Active Key**: Se usa para operaciones financieras (transferir fondos, cambiar claves). Debe mantenerse muy segura.
- **Owner Key**: La clave maestra. Solo se usa en emergencias.
- **Memo Key**: Se usa para encriptar memos en transferencias.

> ⚠️ **IMPORTANTE**: Nunca compartas tus claves privadas con nadie. Quien tenga tus claves puede controlar tu cuenta.

---

## 📦 Instalación

### Paso 1: Clonar o descargar el proyecto

Si tienes el proyecto en una carpeta, simplemente navega hasta ella en tu terminal:

```bash
cd broadcast
```

### Paso 2: Crear un entorno virtual (recomendado)

Un entorno virtual aísla las dependencias del proyecto. Para crearlo:

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**En Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Paso 3: Instalar dependencias

El proyecto usa la librería `beem` para interactuar con Hive. Instálala con:

```bash
pip install beem python-dotenv
```

O si ya tienes un archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuración

### Crear archivo .env

Crea un archivo llamado `.env` en la raíz del proyecto con el siguiente contenido:

```env
# Tu nombre de usuario en Hive
HIVE_USERNAME=tu_usuario_aqui

# Tu Posting Key (para posts, comentarios, votos)
HIVE_POSTING_KEY=tu_posting_key_aqui

# Tu Active Key (para transferencias)
HIVE_ACTIVE_KEY=tu_active_key_aqui

# Variables adicionales para comentarios (opcional)
AUTHOR=autor_del_post
PERMLINK=permlink_del_post
USER=tu_usuario
ACTIVE_KEY=tu_active_key
COMMENT=tu_comentario_aqui
```

### ¿Dónde encontrar tus claves?

1. Inicia sesión en [Hive Keychain](https://hive-keychain.com/) o [PeakD](https://peakd.com/)
2. Ve a la sección de configuración/ajustes de tu cuenta
3. Busca la opción para ver tus claves privadas
4. Copia las claves necesarias y pégalas en tu archivo `.env`

> ⚠️ **SEGURIDAD**: El archivo `.env` contiene información sensible. Nunca lo subas a GitHub o lo compartas públicamente. Asegúrate de que esté en tu `.gitignore`.

---

## 📜 Scripts Disponibles

### 1. Publicar un Post (`broadcast_post.py`)

**¿Qué hace?**  
Este script publica un nuevo post en la blockchain de Hive.

**¿Cuándo usarlo?**  
Cuando quieras crear una nueva publicación en Hive desde Python.

**Configuración necesaria:**
- `HIVE_USERNAME` en `.env`
- `HIVE_POSTING_KEY` en `.env`

**Cómo personalizarlo:**

Abre el archivo `broadcast_post.py` y modifica estas líneas:

```python
title = "Dos perros por un dolar"  # Cambia por tu título
body = "Son perros pero calientes"  # Cambia por el contenido de tu post
tags=["python", "hive"]             # Cambia por tus etiquetas
```

**Cómo ejecutarlo:**
```bash
python broadcast_post.py
```

**Qué esperar:**
- El script publicará tu post en Hive
- Verás un mensaje de confirmación con la URL de tu post
- El post aparecerá en PeakD, Ecency y otras aplicaciones de Hive

**Ejemplo de salida:**
```
¡Post publicado!
URL:
https://peakd.com/@tu_usuario
Permlink:
dos-perros-por-un-dolar-20251122t193411z
```

---

### 2. Comentar en un Post (`broadcast_comment.py`)

**¿Qué hace?**  
Este script publica un comentario en respuesta a un post existente de Hive.

**¿Cuándo usarlo?**  
Cuando quieras responder automáticamente a un post específico.

**Configuración necesaria en `.env`:**
```env
AUTHOR=nombre_del_autor_del_post
PERMLINK=permlink_del_post
USER=tu_usuario
ACTIVE_KEY=tu_posting_key_o_active_key
COMMENT=tu_comentario_aqui
```

**Explicación de variables:**
- `AUTHOR`: El nombre de usuario del autor del post original
- `PERMLINK`: El identificador único del post (lo encuentras en la URL del post)
- `USER`: Tu nombre de usuario (quien comenta)
- `ACTIVE_KEY`: Tu posting key o active key
- `COMMENT`: El texto de tu comentario

**Cómo encontrar el PERMLINK:**
Si la URL del post es: `https://peakd.com/@autor/dos-perros-por-un-dolar-20251122t193411z`
- `AUTHOR` = `autor`
- `PERMLINK` = `dos-perros-por-un-dolar-20251122t193411z`

**Cómo ejecutarlo:**
```bash
python broadcast_comment.py
```

**Qué esperar:**
- Tu comentario será publicado como respuesta al post
- Verás un mensaje de confirmación con el ID de la transacción

**Ejemplo de salida:**
```
✅ Comentario publicado con éxito
TXID: abc123def456...
```

---

### 3. Votar en un Post (`broadcast_vote.py`)

**¿Qué hace?**  
Este script vota (da like/upvote) a un post en Hive.

**¿Cuándo usarlo?**  
Cuando quieras votar automáticamente por un post específico.

**Configuración necesaria:**
- `HIVE_POSTING_KEY` en `.env`

**Cómo personalizarlo:**

Abre el archivo `broadcast_vote.py` y modifica estas líneas:

```python
voter = "alexcode117"              # Tu nombre de usuario (quien vota)
author = "testdevshive"            # Autor del post a votar
permlink = "dos-perros-por-un-dolar-20251122t193411z"  # Permlink del post
weight = 10000.0                   # Peso del voto (10000 = 100%, 5000 = 50%)
```

**Explicación del peso del voto:**
- `10000` = 100% (voto completo)
- `5000` = 50% (medio voto)
- `1000` = 10% (voto pequeño)
- `0` = Retirar voto

**Cómo ejecutarlo:**
```bash
python broadcast_vote.py
```

**Qué esperar:**
- El voto será registrado en la blockchain
- Verás un mensaje de confirmación con el ID de la transacción

**Ejemplo de salida:**
```
✅ Voto realizado con éxito
TXID: abc123def456...
```

---

### 4. Transferir Fondos (`broadcast_funds.py`)

**¿Qué hace?**  
Este script transfiere fondos (HIVE o HBD) de tu cuenta a otra cuenta.

**¿Cuándo usarlo?**  
Cuando necesites enviar tokens a otra cuenta de forma automatizada.

**⚠️ ADVERTENCIA:** Este script usa tu Active Key, que es muy sensible. Úsalo con precaución.

**Configuración necesaria:**
- `HIVE_ACTIVE_KEY` en `.env`
- `HIVE_USERNAME` en `.env`

**Cómo personalizarlo:**

Abre el archivo `broadcast_funds.py` y modifica estas líneas:

```python
to = "mclarenf11"                    # Usuario que recibirá los fondos
amount = 1.000                        # Cantidad a transferir
asset = "HIVE"                        # Tipo de token: "HIVE" o "HBD"
memo = "Transferencia desde Python"   # Mensaje opcional (puede estar encriptado)
```

**Tipos de activos:**
- `"HIVE"`: El token principal de Hive
- `"HBD"`: Hive Backed Dollar (dólar respaldado por Hive)

**Cómo ejecutarlo:**
```bash
python broadcast_funds.py
```

**Qué esperar:**
- Los fondos serán transferidos a la cuenta destino
- Verás un mensaje de confirmación con el ID de la transacción
- La transferencia es irreversible, así que verifica bien los datos antes de ejecutar

**Ejemplo de salida:**
```
Transferencia enviada.
TXID: abc123def456...
```

---

### 5. Enviar Custom JSON (Genérico) (`broadcast_custom_json.py`)

**¿Qué hace?**  
Este script envía datos personalizados en formato JSON a la blockchain. Es útil para aplicaciones personalizadas que necesitan almacenar información en Hive.

**¿Cuándo usarlo?**  
Cuando quieras almacenar datos personalizados en la blockchain para tu aplicación.

**Configuración necesaria:**
- `HIVE_POSTING_KEY` en `.env`
- `HIVE_USERNAME` en `.env`

**Cómo personalizarlo:**

Abre el archivo `broadcast_custom_json.py` y modifica estas líneas:

```python
ID_OPERACION = 'test-app-python'  # ID único de tu aplicación (máx. 32 caracteres)

PAYLOAD_JSON = {
    'mensaje': 'Tu mensaje personalizado aquí',
    # Puedes agregar más campos:
    # 'campo1': 'valor1',
    # 'campo2': 'valor2',
}
```

**Explicación:**
- `ID_OPERACION`: Identificador único para tu aplicación. Debe ser único y descriptivo.
- `PAYLOAD_JSON`: Un diccionario Python que contiene los datos que quieres enviar. Se convertirá automáticamente a JSON.

**Cómo ejecutarlo:**
```bash
python broadcast_custom_json.py
```

**Qué esperar:**
- Los datos serán enviados a la blockchain
- Verás un mensaje de confirmación con el ID de la transacción
- Los datos estarán disponibles para ser leídos por otros scripts (como `get_attendance.py`)

**Ejemplo de salida:**
```
📡 Enviando custom_json con ID: test-app-python
✅ Transacción de custom_json enviada con éxito.
Transacción ID: abc123def456...
```

---

### 6. Enviar Asistencia (`broadcast_attendance.py`)

**¿Qué hace?**  
Este script es un caso específico de custom_json que envía una confirmación de asistencia a un evento.

**¿Cuándo usarlo?**  
Cuando quieras confirmar asistencia a un evento o reunión de forma automatizada.

**Configuración necesaria:**
- `HIVE_POSTING_KEY` en `.env`
- `HIVE_USERNAME` en `.env`

**Cómo personalizarlo:**

Abre el archivo `broadcast_attendance.py` y modifica estas líneas:

```python
ID_OPERACION = 'attendance-app-python'  # ID de la aplicación de asistencia

PAYLOAD_JSON = {
    'confirmacion': 'Confirmo asistencia a Building Day 2',  # Tu mensaje de confirmación
}
```

**Cómo ejecutarlo:**
```bash
python broadcast_attendance.py
```

**Qué esperar:**
- Tu confirmación de asistencia será enviada a la blockchain
- Verás un mensaje de confirmación con el ID de la transacción
- Los organizadores pueden usar `get_attendance.py` para ver todas las asistencias

**Ejemplo de salida:**
```
📡 Enviando asistencia de Building Day con ID: attendance-app-python
✅ Transacción de custom_json enviada con éxito.
Transacción ID: abc123def456...
```

---

### 7. Obtener Balance (`get_balance.py`)

**¿Qué hace?**  
Este script consulta y muestra el balance disponible de una cuenta en Hive.

**¿Cuándo usarlo?**  
Cuando necesites verificar cuántos tokens tiene una cuenta.

**Configuración necesaria:**
- Ninguna (este script no requiere claves privadas, solo lee información pública)

**Cómo personalizarlo:**

Abre el archivo `get_balance.py` y modifica esta línea:

```python
acc = Account("mclarenf11", blockchain_instance=h)  # Cambia por el usuario que quieres consultar
```

También puedes cambiar el tipo de token:

```python
print(acc.get_balance("available", "HIVE"))  # Para HIVE
print(acc.get_balance("available", "HBD"))   # Para HBD
```

**Cómo ejecutarlo:**
```bash
python get_balance.py
```

**Qué esperar:**
- Verás el balance disponible de la cuenta especificada
- El resultado se muestra en la terminal

**Ejemplo de salida:**
```
Balance de la cuenta es:
100.500 HIVE
```

---

### 8. Escuchar Asistencias (`get_attendance.py`)

**¿Qué hace?**  
Este script escucha en tiempo real las transacciones de custom_json en la blockchain y filtra las que coinciden con un ID específico.

**¿Cuándo usarlo?**  
Cuando quieras monitorear en tiempo real las confirmaciones de asistencia o cualquier otro custom_json.

**Configuración necesaria:**
- `HIVE_USERNAME` en `.env` (opcional, solo para referencia)

**Cómo personalizarlo:**

Abre el archivo `get_attendance.py` y modifica esta línea:

```python
if id_json == "test-app-python":  # Cambia por el ID que quieres escuchar
```

**Explicación:**
- El script se conecta a la blockchain y escucha todas las transacciones
- Filtra solo las que tienen el ID que especificaste
- Muestra el autor y los datos JSON de cada transacción

**Cómo ejecutarlo:**
```bash
python get_attendance.py
```

**Qué esperar:**
- El script comenzará a escuchar transacciones en tiempo real
- Verás cada transacción que coincida con el ID especificado
- Para detener el script, presiona `Ctrl + C`

**Ejemplo de salida:**
```
📡 Escuchando stream de bloques para custom_json de estudiantes...
Author: usuario1
JSON Data: 
{"mensaje": "Aca alguien va a brindar los perritos a un dolar..."}
Author: usuario2
JSON Data: 
{"confirmacion": "Confirmo asistencia a Building Day 2"}
```

---

## 🔍 Solución de Problemas

### Error: "ModuleNotFoundError: No module named 'beem'"

**Solución:** Instala las dependencias:
```bash
pip install beem python-dotenv
```

### Error: "Faltan variables en .env"

**Solución:** Asegúrate de que tu archivo `.env` tenga todas las variables necesarias para el script que estás ejecutando.

### Error: "Invalid Key"

**Solución:** Verifica que las claves en tu archivo `.env` sean correctas y estén completas (sin espacios adicionales).

### Error de conexión a la blockchain

**Solución:** Verifica tu conexión a internet. El script necesita conectarse a los nodos de Hive.

### El script se ejecuta pero no hace nada

**Solución:** 
- Verifica que las claves sean correctas
- Asegúrate de que la cuenta tenga los permisos necesarios
- Revisa que los valores personalizados (usernames, permlinks, etc.) sean correctos

---

## 📝 Notas Importantes

1. **Seguridad**: Nunca compartas tus claves privadas. El archivo `.env` debe mantenerse privado.

2. **Límites de Rate**: Hive tiene límites en la frecuencia de ciertas operaciones. No ejecutes los scripts demasiado rápido.

3. **Costos**: Las operaciones en Hive son gratuitas, pero consumen "Resource Credits" (RC). Si tu cuenta es nueva, puede que tengas límites.

4. **Irreversibilidad**: Las transacciones en blockchain son irreversibles. Verifica bien los datos antes de ejecutar scripts que transfieren fondos.

5. **Testing**: Prueba primero con cantidades pequeñas o en cuentas de prueba antes de usar scripts importantes.

---

## 🆘 Obtener Ayuda

Si tienes problemas:

1. Revisa la sección de [Solución de Problemas](#-solución-de-problemas)
2. Verifica que todas las dependencias estén instaladas
3. Asegúrate de que tu archivo `.env` esté configurado correctamente
4. Consulta la documentación de [beem](https://github.com/holgern/beem)

---

## 📄 Licencia

Este proyecto es educativo y está destinado a aprender sobre la blockchain de Hive.

---

## 🙏 Contribuciones

Si encuentras errores o mejoras, siéntete libre de contribuir al proyecto.

---

**¡Feliz coding en Hive! 🚀**

