# Guía de Instalación y Despliegue

Esta guía cubre todo, desde la instalación básica del mod hasta las builds de código fuente avanzadas para el proyecto Apex Drive Systems.

## 📥 Método 1: Instalación Estándar (Recomendado)

1.  **Descarga**: Ve a la sección de [Releases](../../releases) y descarga el archivo `.scs` más reciente.
2.  **Localizar Carpeta de Mods**: Abre el explorador de archivos de Windows y ve a:
    - ETS2: `%USERPROFILE%\Documents\Euro Truck Simulator 2\mod`
    - ATS: `%USERPROFILE%\Documents\American Truck Simulator\mod`
3.  **Despliegue**: Copia el archivo `.scs` en esta carpeta.
4.  **Activación**:
    - Inicia ETS2 o ATS.
    - Abre el **Gestor de Mods**.
    - Busca "Apex Drive Systems: 10-60 Speed Suite".
    - Haz clic en la flecha para activar y asegúrate de que tenga **Prioridad Alta** (arriba en la lista).

## 🛠️ Método 2: Build para Desarrolladores

Si deseas modificar la lista de camiones o los ratios de marcha tú mismo, sigue estos pasos:

1.  **Requisitos**: Instala [Python 3.x](https://www.python.org/).
2.  **Clonar**: `git clone https://github.com/jpscalero/ets2-transmission-40-speed.git`
3.  **Generar**:
    - Abre una terminal en el directorio del proyecto.
    - Ejecuta `python generator.py`.
    - Esto creará un directorio `mod_files` con la estructura `/def` actualizada.
4.  **Empaquetar**:
    - Ejecuta `python packer.py`.
    - El script crea `Apex_Drive_Systems_40_Speed.scs` con las entradas de directorio necesarias.

## ❓ Solución de Problemas

- **¿El mod no aparece?** Verifica que estés en ETS2 v1.58+ o ATS v1.62+. Revisa el archivo `game.log.txt` para buscar errores de "Entry point not found".
- **¿No ves tu transmisión?** Elige la variante Apex de 10 a 60 marchas en el configurador del camión; todas están disponibles desde el nivel 0 por 2 créditos.
- **¿Física extraña?** Asegúrate de usar un mod de motor compatible con Apex Drive Systems. Con transmisiones de pocas marchas y motores muy potentes, los cambios pueden ser bruscos.

Para más ayuda, abre un [Reporte de Error](../../issues).
