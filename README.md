# PyGo Documentación

## Backend Requiremnts
Lo primero es crear un entorno virtual dentro de nuestra carpeta backend para no tener problemas con las librerias:

`python -m venv .venv`

Las librerias requeridas para el funcionamiento del backend son las siguietes:

```
pip install 
fastapi 
uvicorn 
passlib[bcrypt]==1.7.4 
bcrypt==3.2.2 
python-jose[cryptography]
```
### Iniciar el servicio backend
En la carpeta backend se ejecutara el siguiente comando para lanzar el servicio en el localhost:

`uvicorn main:app --reload`

Con este comando el servicio iniciaria el servicio.

## Frontend Requiriments
Para inicializar el proyecto para establecer el servicio de trabajo, en este caso es vite:

`npm create vite@latest`

### Tailwind
Se esta usando la version 4 de tailwindcss, este es el metodo de instalacion.

Instalacion del plugin oficial de Vite

`npm install -D @tailwindcss/vite`

Instalacion del plugin Router React

`npm install react-router-dom`

Ahora abriremos el archivo `vite.config.js` y lo dejaremos de la siguiente forma, añadiendo a tailwindcss:
```
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
  plugins: [
    react(),
    tailwindcss(),
  ],
})

```

Abriremos `scr/index.css` borramos todo y pondremos:

`@import "tailwindcss";`

En la carpeta frontend se ejecutara el siguiente comando para lanzar el servicio en el localhost:

`npm run dev`

**Encender ambos servicios para trabajar la aplicacion completa**
