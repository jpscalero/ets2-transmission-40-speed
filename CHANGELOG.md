# Historial de Cambios (Changelog) - Apex Drive Systems

## [1.5.8] - 2026-04-30
### Añadido
- **Rebranding Total**: Transición de marca a **Apex Drive Systems**.
- **Suite de Alto Rendimiento**: Optimización bilingüe (ES/EN) de toda la documentación.
- **Gestión Ágil**: Nueva estructura de proyecto Kanban (Backlog, Development, QA, Release).
- **8 Tareas Técnicas**: Implementación de issues bilingües para el control de calidad v1.58.
- **Soporte ATS**: 19 camiones nativos de American Truck Simulator (v1.62).
- **Camiones ETS2 completos**: Añadidos DAF XF Electric, Scania S 2024e, Volvo FH 2021 y Volvo FH 2024 (26 camiones en total).

### Cambiado
- **Naming Strategy**: Eliminación de referencias a "Antigravity". Nueva nomenclatura "Apex" en archivos `.sii`.
- **Estructura del Repositorio**: Espejo bilingüe en README y Wiki.
- **Packer**: Actualizado para generar el archivo `Apex_Drive_Systems_40_Speed.scs`.

### Corregido
- **Estabilidad de Par**: Ajuste de ratios en el generador para asegurar sincronización con motores de 30k CV.
- **Paquete SCS**: Los paquetes incluyen entradas de directorio ZIP para que el juego muestre la transmisión nueva.
- **Formato de Transmisión**: Marchas atrás negativas, `differential_ratio: 3.0` y `@include "sound.sui"`.
- **Manifiesto e Icono**: Categoría `tuning_parts` e icono JPG 276x162 válido para el Gestor de Mods.
- **Limpieza**: Eliminados archivos antiguos `ag40_transmission.sii` y referencias a "Antigravity".
