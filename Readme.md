# 📦 Semana 04 - Dockerización de Aplicación Flask (Caso 2)

## 🧩 Descripción

Se desarrolló una aplicación web en Flask que procesa una lista de DNIs y genera un archivo Excel con información de los ciudadanos (nombre, ubicación, local de votación, etc.).

La aplicación fue containerizada utilizando Docker, aplicando buenas prácticas como:

* Uso de `.dockerignore`
* Optimización con imágenes Alpine
* Implementación de Multi-stage builds

---

## 🚀 Tecnologías utilizadas

* Python 3.11
* Flask
* Pandas
* Docker

---

## 📁 Estructura del proyecto

```
semana04/
│── app.py
│── requirements.txt
│── Dockerfile
│── Dockerfile.optimizado
│── Dockerfile.multistage
│── .dockerignore
│── README.md
```

---

## ⚙️ Instalación y ejecución

### 🔹 1. Construir imagen (básica)

```
docker build -t caso2:v1 .
```

### 🔹 2. Ejecutar contenedor

```
docker run -d -p 5000:5000 -v %cd%:/app --name caso2 caso2:v1
```

---

### 🔹 3. Acceder a la aplicación

Abrir en navegador:

```
http://localhost:5000
```

---

### 🔹 4. Resultado

Al acceder a la ruta principal:

* Se muestra un JSON con los datos
* Se genera automáticamente el archivo:

```
resultado.xlsx
```

en la carpeta del proyecto.

---

## ⚡ Versiones de Docker

### 🟢 Versión base

```
Dockerfile
```

### 🟡 Versión optimizada

```
Dockerfile.optimizado
```

✔ Reduce tamaño usando Alpine
✔ Mejora cache de dependencias

---

### 🔴 Versión Multi-stage

```
Dockerfile.multistage
```

✔ Separa build y runtime
✔ Elimina dependencias innecesarias
✔ Imagen mucho más ligera

---

## 📊 Comparación de tamaños

| Versión     | Tamaño aproximado |
| ----------- | ----------------- |
| v1.0        | ~100MB            |
| v1.1        | ~50MB             |
| v1.2-alpine | ~25MB             |

---

## 🧠 Conclusiones

* Docker permite empaquetar aplicaciones de forma portable
* Alpine reduce significativamente el tamaño de las imágenes
* Multi-stage mejora rendimiento y seguridad
* El uso de volúmenes permite persistir archivos generados

---

## 🔗 Repositorio

(Aquí colocas tu link de GitHub)
