# Historial de Cambios (Changelog) - Apex Drive Systems

## [1.7.0] - 2026-12-17
### Añadido
- **Familia Progresiva 10–60**: 51 transmisiones por camión (10, 11, 12 ... hasta 60 marchas hacia adelante), todas con 3 marchas atrás, precio 2 y desbloqueo en nivel 0.
- **Cobertura Total**: 2,295 archivos de transmisión (45 camiones × 51 velocidades).
- **Nomenclatura Clara**: Cada variante usa su propio ID (`apex10`–`apex60`), archivo (`apex_10_speed.sii`–`apex_60_speed.sii`) y nombre visible ("Apex 10-Speed"–"Apex 60-Speed").

### Cambiado
- **Manifiesto**: Versión 1.7.0 y nombre "Apex Drive Systems: 10-60 Speed Suite".
- **Documentación**: README, descripción, wiki, CI y changelog actualizados a la familia 10–60.

## [1.6.0] - 2026-12-17
### Añadido
- **Familia Progresiva 10–40**: 31 transmisiones por camión (10, 11, 12 ... hasta 40 marchas hacia adelante), todas con 3 marchas atrás, precio 2 y desbloqueo en nivel 0.
- **Cobertura Total**: 1,395 archivos de transmisión (45 camiones × 31 velocidades).
- **Nomenclatura Clara**: Cada variante usa su propio ID (`apex10`–`apex40`), archivo (`apex_10_speed.sii`–`apex_40_speed.sii`) y nombre visible ("Apex 10-Speed"–"Apex 40-Speed").

### Cambiado
- **Manifiesto**: Versión 1.6.0 y nombre "Apex Drive Systems: 10-40 Speed Suite".
- **Documentación**: README, descripción, wiki y changelog actualizados a la familia 10–40.

## [1.5.8] - 2026-04-30
### Añadido
- **Rebranding Total**: Transición de marca a **Apex Drive Systems**.
- **Suite de Alto Rendimiento**: Optimización bilingüe (ES/EN) de toda la documentación.
- **Gestión Ágil**: Nueva estructura de proyecto Kanban (Backlog, Development, QA, Release).
- **8 Tareas Técnicas**: Implementación de issues bilingües para el control de calidad v1.58.
- **Soporte ATS**: 19 camiones nativos de American Truck Simulator (v1.62).
- **Camiones ETS2 completos**: Añadidos DAF XF Electric, Scania S 2024e, Volvo FH 2021 y Volvo FH 2024 (26 camiones en total).

### Cambiado
- **Naming Strategy**: Eliminación de referencias al nombre anterior. Nueva nomenclatura "Apex" en archivos `.sii`.
- **Estructura del Repositorio**: Espejo bilingüe en README y Wiki.
- **Packer**: Actualizado para generar el archivo `Apex_Drive_Systems_40_Speed.scs`.

### Corregido
- **Estabilidad de Par**: Ajuste de ratios en el generador para asegurar sincronización con motores de 30k CV.
- **Paquete SCS**: Los paquetes incluyen entradas de directorio ZIP para que el juego muestre la transmisión nueva.
- **Formato de Transmisión**: Marchas atrás negativas, `differential_ratio: 3.0` y `@include "sound.sui"`.
- **Manifiesto e Icono**: Categoría `tuning_parts` e icono JPG 276x162 válido para el Gestor de Mods.
- **Limpieza**: Eliminados archivos antiguos `ag40_transmission.sii` y referencias al nombre anterior.
