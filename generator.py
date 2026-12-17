import logging
import os
import shutil

# ==========================================
# APEX DRIVE SYSTEMS - CONFIGURACIÓN
# ==========================================

# Configuración de Logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger("Apex_Systems_Auditor")

# Prefijo de accesorio (Máximo 12 caracteres para evitar errores de motor)
ACCESSORY_PREFIX = "apex"
SPEED_OPTIONS = list(range(10, 41))
MOD_ROOT = "mod_files"

# Lista de camiones nativos ETS2 (v1.58)
ETS2_TRUCKS = [
    {"internal_name": "daf.2021", "display_name": "DAF 2021"},
    {"internal_name": "daf.xd", "display_name": "DAF XD"},
    {"internal_name": "daf.xf", "display_name": "DAF XF"},
    {"internal_name": "daf.xf_electric", "display_name": "DAF XF Electric"},
    {"internal_name": "daf.xf_euro6", "display_name": "DAF XF Euro 6"},
    {"internal_name": "iveco.hiway", "display_name": "Iveco Hi-Way"},
    {"internal_name": "iveco.stralis", "display_name": "Iveco Stralis"},
    {"internal_name": "iveco.sway", "display_name": "Iveco S-Way"},
    {"internal_name": "man.tgx", "display_name": "MAN TGX"},
    {"internal_name": "man.tgx_euro6", "display_name": "MAN TGX Euro 6"},
    {"internal_name": "man.tgx_2020", "display_name": "MAN TGX 2020"},
    {"internal_name": "mercedes.actros", "display_name": "Mercedes-Benz Actros"},
    {"internal_name": "mercedes.actros2014", "display_name": "Mercedes-Benz New Actros"},
    {"internal_name": "renault.magnum", "display_name": "Renault Magnum"},
    {"internal_name": "renault.premium", "display_name": "Renault Premium"},
    {"internal_name": "renault.t", "display_name": "Renault Range T"},
    {"internal_name": "renault.etech_t", "display_name": "Renault E-Tech T"},
    {"internal_name": "scania.r", "display_name": "Scania R 2009"},
    {"internal_name": "scania.streamline", "display_name": "Scania Streamline"},
    {"internal_name": "scania.r_2016", "display_name": "Scania R 2016"},
    {"internal_name": "scania.s_2016", "display_name": "Scania S 2016"},
    {"internal_name": "scania.s_2024e", "display_name": "Scania S 2024e"},
    {"internal_name": "volvo.fh16", "display_name": "Volvo FH16 2009"},
    {"internal_name": "volvo.fh16_2012", "display_name": "Volvo FH16 2012"},
    {"internal_name": "volvo.fh_2021", "display_name": "Volvo FH 2021"},
    {"internal_name": "volvo.fh_2024", "display_name": "Volvo FH 2024"},
]

# Lista de camiones nativos ATS (v1.62)
ATS_TRUCKS = [
    {"internal_name": "freightliner.cascadia2019", "display_name": "Freightliner Cascadia 2019"},
    {"internal_name": "freightliner.cascadia2024", "display_name": "Freightliner Cascadia 2024"},
    {"internal_name": "intnational.9900i", "display_name": "International 9900i"},
    {"internal_name": "intnational.lonestar", "display_name": "International LoneStar"},
    {"internal_name": "intnational.lt", "display_name": "International LT"},
    {"internal_name": "kenworth.t680", "display_name": "Kenworth T680"},
    {"internal_name": "kenworth.t680_2022", "display_name": "Kenworth T680 2022"},
    {"internal_name": "kenworth.w900", "display_name": "Kenworth W900"},
    {"internal_name": "mack.anthem", "display_name": "Mack Anthem"},
    {"internal_name": "mack.pinnacle", "display_name": "Mack Pinnacle"},
    {"internal_name": "peterbilt.389", "display_name": "Peterbilt 389"},
    {"internal_name": "peterbilt.579", "display_name": "Peterbilt 579"},
    {"internal_name": "volvo.vnl", "display_name": "Volvo VNL"},
    {"internal_name": "volvo.vnl2018", "display_name": "Volvo VNL 2018"},
    {"internal_name": "volvo.vnl2025", "display_name": "Volvo VNL 2025"},
    {"internal_name": "volvo.vnr_e", "display_name": "Volvo VNR Electric"},
    {"internal_name": "westernstar.49x", "display_name": "Western Star 49X"},
    {"internal_name": "westernstar.5700xe", "display_name": "Western Star 5700XE"},
    {"internal_name": "westernstar.57x", "display_name": "Western Star 57X"},
]

TRUCKS = ETS2_TRUCKS + ATS_TRUCKS

# Plantilla de la transmisión .sii (SCS Compliant)
TRANSMISSION_TEMPLATE = """SiiNunit
{{
accessory_transmission_data : {id}.{truck}.transmission
{{
\tname: "Apex {speed}-Speed High-Performance"
\tprice: 2
\tunlock: 0
\ticon: "transmission_generic"

\tdifferential_ratio: 3.0

\t# Gears: {speed} Forward, 3 Reverse
{ratios}

@include "sound.sui"
}}
}}
"""


def generate_ratios(steps):
    """Genera 'steps' marchas lineales de 15.00 a 0.50 y 3 marchas atrás."""
    ratios = []
    start_ratio = 15.0
    end_ratio = 0.5
    decrement = (start_ratio - end_ratio) / (steps - 1)

    for i in range(steps):
        ratio = start_ratio - (i * decrement)
        ratios.append(f"\tratios_forward[{i}]: {ratio:.2f}")

    # Reverse ratios (negative values, standard heavy duty)
    ratios.append("\tratios_reverse[0]: -12.00")
    ratios.append("\tratios_reverse[1]: -9.00")
    ratios.append("\tratios_reverse[2]: -6.00")

    return "\n".join(ratios)


def run_generator():
    logger.info("Iniciando Generación de Apex Drive Systems...")
    if os.path.isdir(MOD_ROOT):
        shutil.rmtree(MOD_ROOT)

    base_dir = os.path.join(MOD_ROOT, "def", "vehicle", "truck")
    ratios_by_speed = {speed: generate_ratios(speed) for speed in SPEED_OPTIONS}

    total_processed = 0
    for truck in TRUCKS:
        internal_name = truck["internal_name"]
        display_name = truck["display_name"]

        # Ruta SCS: /def/vehicle/truck/[nombre]/transmission/
        target_dir = os.path.join(base_dir, internal_name, "transmission")
        os.makedirs(target_dir, exist_ok=True)

        for speed in SPEED_OPTIONS:
            file_path = os.path.join(target_dir, f"apex_{speed}_speed.sii")

            try:
                content = TRANSMISSION_TEMPLATE.format(
                    id=f"{ACCESSORY_PREFIX}{speed}",
                    truck=internal_name,
                    speed=speed,
                    ratios=ratios_by_speed[speed]
                )
                with open(file_path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(content)
                total_processed += 1
            except Exception as e:
                logger.error(f"Error procesando {display_name} ({speed} marchas): {e}")

    logger.info(
        f"Generación completada. {total_processed} archivos creados en {base_dir} "
        f"({len(ETS2_TRUCKS)} ETS2 + {len(ATS_TRUCKS)} ATS, "
        f"{len(SPEED_OPTIONS)} transmisiones por camión: {SPEED_OPTIONS[0]}-{SPEED_OPTIONS[-1]} marchas)"
    )


if __name__ == "__main__":
    run_generator()
