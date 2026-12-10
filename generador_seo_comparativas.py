#!/usr/bin/env python3
"""
Generador SEO Programático y AEO (AI Search) para Chollos Tech España.
Genera y mantiene actualizadas páginas estáticas comparativas con:
- Tablas comparativas claras orientadas a conversión.
- Datos estructurados Schema.org JSON-LD (Article, ItemList/Product, FAQPage).
- Actualización automática de sitemap.xml e índice de guías en index.html.
- Enlaces 100% monetizados con los IDs activos verificados (Amazon, Awin, Instant Gaming).
"""

import os
import sys
import re
import json
import html
from datetime import datetime, timezone

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_URL = "https://minguez31.github.io/chollostech-bio"

AMAZON_TAG = os.environ.get("AMAZON_TAG", "chollostech0e-21")
AWIN_PID = os.environ.get("AWIN_PID", "3141378")
INSTANT_GAMING_TAG = os.environ.get("INSTANT_GAMING_TAG", "gamer-78d677")


def _amz(asin):
    return f"https://www.amazon.es/dp/{asin}?tag={AMAZON_TAG}"


def _amz_search(query):
    return f"https://www.amazon.es/s?k={query}&tag={AMAZON_TAG}"


def _ig(path="es/"):
    return f"https://www.instant-gaming.com/{path}?igr={INSTANT_GAMING_TAG}"


# Catálogo base verificado de productos de referencia (datos reales de ficha y enlaces activos)
GUIAS_CONFIG = [
    {
        "slug": "mejores-monitores-gaming-calidad-precio.html",
        "icono": "🖥️",
        "badge": "COMPARATIVA MONITORES 2026",
        "titulo": "Mejores Monitores Gaming Calidad-Precio en España (100Hz a 240Hz)",
        "descripcion": "Comparativa directa de monitores IPS Full HD y 2K QHD baratos en Amazon y PcComponentes para PC y PS5.",
        "intro": "Elegir monitor sin pagar de más exige mirar tres datos reales: panel IPS frente a VA barato, tasa de refresco real (100Hz para trabajar/ofimática o 180Hz-240Hz para competitivo) y compatibilidad HDMI.",
        "keywords": ["monitor", "ips", "oled", "qhd", "240hz", "144hz", "pantalla"],
        "productos_base": [
            {
                "nombre": "Lenovo L27-4e (27\" IPS Full HD 100Hz)",
                "ideal_para": "Teletrabajo, estudio y consola casual",
                "precio": "84,00 €",
                "precio_num": "84.00",
                "tienda": "Amazon ES",
                "url": _amz("B0FK56N7Q6"),
                "pros": "Panel IPS de 27 pulgadas con marcos ultrafinos por debajo de 90 €."
            },
            {
                "nombre": "Lenovo Legion 27Q-10 (27\" QHD 2K 240Hz 0.5ms)",
                "ideal_para": "PC Gaming competitivo y PS5 a 120Hz",
                "precio": "160,00 €",
                "precio_num": "160.00",
                "tienda": "Amazon ES",
                "url": _amz("B0FLQ62BSG"),
                "pros": "Resolución 1440p real con 240 Hz y HDMI 2.1 a precio de monitor 1080p."
            },
            {
                "nombre": "Catálogo de Monitores Gaming en PcComponentes",
                "ideal_para": "Comparar stock flash 180Hz-240Hz en España",
                "precio": "Desde 69 €",
                "precio_num": "69.00",
                "tienda": "PcComponentes",
                "url": f"https://www.awin1.com/cread.php?awinmid=20981&awinaffid={AWIN_PID}&ued=https%3A%2F%2Fwww.pccomponentes.com%2Fmonitores-pc",
                "pros": "Garantía española y envíos rápidos en campañas de hardware."
            }
        ],
        "faqs": [
            ("¿Qué diferencia real hay entre 100Hz y 240Hz?", "Para trabajar, programar o ver contenido 100Hz ya ofrece mucha fluidez visual. Para shooters competitivos en PC o aprovechar 120Hz en consola, un panel QHD de 180Hz-240Hz marca una diferencia clara."),
            ("¿Full HD o 2K QHD en 27 pulgadas?", "En 27 pulgadas, la resolución 2K (2560x1440) ofrece mucha mayor nitidez de texto que 1080p. Si buscas presupuesto mínimo (<90 €), 1080p IPS cumple sin problemas.")
        ]
    },
    {
        "slug": "mejores-auriculares-gaming-ps5-pc.html",
        "icono": "🎧",
        "badge": "AUDIO & GAMING 2026",
        "titulo": "Mejores Auriculares Gaming Inalámbricos para PS5, PC y Móvil",
        "descripcion": "Comparativa de auriculares inalámbricos con baja latencia 2.4GHz y Bluetooth simultáneo en oferta verificada.",
        "intro": "El fallo más común al comprar auriculares gaming es elegir modelos solo Bluetooth (tienen retardo en juegos) o solo USB (no sirven con el móvil). La clave actual es la conexión dual simultánea.",
        "keywords": ["auriculares", "cascos", "jbl", "microfono", "micrófono", "audio", "sony"],
        "productos_base": [
            {
                "nombre": "JBL Quantum 360P Wireless (2.4GHz + Bluetooth)",
                "ideal_para": "Jugar en PS5/PC y hablar por móvil a la vez",
                "precio": "60,99 €",
                "precio_num": "60.99",
                "tienda": "Amazon ES",
                "url": _amz("B0BWJGT1ZL"),
                "pros": "Conexión dual simultánea sin latencia, micro desmontable y 22 h de batería."
            },
            {
                "nombre": "Razer Seiren V3 Chroma (Micrófono USB RGB)",
                "ideal_para": "Streaming, Discord y locución limpia sin cascos pesados",
                "precio": "78,99 €",
                "precio_num": "78.99",
                "tienda": "Amazon ES",
                "url": _amz("B0CNXKMSJG"),
                "pros": "Botón táctil superior de silencio al instante e iluminación reactiva."
            }
        ],
        "faqs": [
            ("¿Por qué necesito conexión 2.4 GHz para PS5 y PC?", "El Bluetooth estándar introduce retardo de audio perceptible en juegos de acción y comprime el sonido cuando activas el micrófono. El receptor USB de 2.4 GHz elimina ese retardo."),
            ("¿Sirven los JBL Quantum 360P para Switch y PC?", "Sí, su receptor USB-C/USB y modo Bluetooth permiten usarlos en PS5, PC, Nintendo Switch y teléfono móvil.")
        ]
    },
    {
        "slug": "mejores-teclados-y-ratones-setup.html",
        "icono": "⌨️",
        "badge": "PERIFÉRICOS SETUP 2026",
        "titulo": "Mejores Teclados Custom y Ratones Ultraligeros Calidad-Precio",
        "descripcion": "Alternativas reales con switches lubricados y sensor PixArt 3395 frente a periféricos de marca de 150-200 €.",
        "intro": "No hace falta gastar 150 € en un ratón o 200 € en un teclado para tener hardware competitivo. Analizamos las alternativas con componentes equivalentes a menos de la mitad de precio.",
        "keywords": ["teclado", "raton", "ratón", "mouse", "logitech", "razer", "steelseries", "setup"],
        "productos_base": [
            {
                "nombre": "Ratón Attack Shark X3 (49g, Sensor PixArt 3395)",
                "ideal_para": "FPS competitivos sin pagar 150 € por marca",
                "precio": "28,99 €",
                "precio_num": "28.99",
                "tienda": "Amazon ES",
                "url": _amz_search("Attack+Shark+X3+PixArt+3395"),
                "pros": "49 g ultraligero, sensor PixArt 3395 (26.000 DPI) y tri-modo 2.4G/BT/cable."
            },
            {
                "nombre": "Teclado Mecánico Aula F75 (Gasket Mount)",
                "ideal_para": "Escritura cremosa y gaming inalámbrico",
                "precio": "42,99 €",
                "precio_num": "42.99",
                "tienda": "Amazon ES",
                "url": _amz_search("Aula+F75+teclado+mecanico"),
                "pros": "5 capas de insonorización, switches lubricados de fábrica y batería de 4.000 mAh."
            },
            {
                "nombre": "Barra de Luz Monitor Baseus i-Wok",
                "ideal_para": "Iluminar teclado sin reflejos en pantalla",
                "precio": "24,99 €",
                "precio_num": "24.99",
                "tienda": "Amazon ES",
                "url": _amz_search("baseus+barra+de+luz+monitor"),
                "pros": "Óptica asimétrica y 3 temperaturas de color frente a barras de 140 €."
            }
        ],
        "faqs": [
            ("¿Qué tiene de especial el sensor PixArt 3395?", "Es el estándar de gama alta utilizado en ratones profesionales de esports: ofrece seguimiento preciso de hasta 26.000 DPI, 650 IPS y cero aceleración artificial."),
            ("¿Qué significa estructura Gasket Mount en un teclado?", "Los interruptores descansan sobre juntas elásticas internas en lugar de ir atornillados rígidamente al chasis, reduciendo vibraciones y sonido hueco.")
        ]
    },
    {
        "slug": "mejores-gadgets-utiles-menos-25-euros.html",
        "icono": "📍",
        "badge": "TOP COMPRA IMPULSIVA < 25 €",
        "titulo": "Gadgets Útiles de Amazon por Menos de 25 € que Sí Merecen la Pena",
        "descripcion": "Selección verificada de gadgets prácticos por menos de 25 euros en Amazon España: localizadores, sensores, WiFi 6 y limpieza.",
        "intro": "Los mejores chollos diarios no siempre son portátiles de 800 €: son pequeños dispositivos que resuelven un problema real del día a día por menos de lo que cuesta una cena.",
        "keywords": ["ugreen", "tapo", "sensor", "wifi", "cargador", "hub", "dock", "soplador", "cable"],
        "productos_base": [
            {
                "nombre": "Pack 2 Localizadores UGREEN FineTrack (Apple Buscar)",
                "ideal_para": "Llaves, maletas, mochilas y coche sin cuotas",
                "precio": "14,99 €",
                "precio_num": "14.99",
                "tienda": "Amazon ES",
                "url": _amz("B0DGXVMNWY"),
                "pros": "Sale a 7,50 €/ud, compatible app Buscar iOS, altavoz 80 dB y pila CR2032."
            },
            {
                "nombre": "Adaptador USB WiFi 6 UGREEN AX900",
                "ideal_para": "Actualizar PC antiguo o torre sin WiFi a WiFi 6",
                "precio": "8,99 €",
                "precio_num": "8.99",
                "tienda": "Amazon ES",
                "url": _amz("B0DK14GTR2"),
                "pros": "Doble banda 5 GHz y 2,4 GHz en formato compacto por menos de 9 €."
            },
            {
                "nombre": "Sensor Puertas/Ventanas TP-Link Tapo T110",
                "ideal_para": "Alertas de apertura y domótica sin suscripción",
                "precio": "12,90 €",
                "precio_num": "12.90",
                "tienda": "Amazon ES",
                "url": _amz("B0BF5MC9QX"),
                "pros": "Aviso inmediato al móvil y automatizaciones (requiere Hub Tapo)."
            },
            {
                "nombre": "Soplador de Aire Eléctrico 100.000 RPM",
                "ideal_para": "Limpiar PC, consolas y teclado sin gastar en botes",
                "precio": "21,99 €",
                "precio_num": "21.99",
                "tienda": "Amazon ES",
                "url": _amz_search("soplador+aire+comprimido+electrico+pc"),
                "pros": "Recargable por USB-C; amortizado frente a 2 botes de aire desechables."
            }
        ],
        "faqs": [
            ("¿Los localizadores UGREEN FineTrack requieren suscripción?", "No. Se conectan de forma nativa con la red Buscar de Apple en iPhone o iPad sin pagar cuotas mensuales."),
            ("¿El sensor Tapo T110 funciona solo con el móvil?", "Necesita estar vinculado a un Hub Tapo compatible (como Tapo H100 o H200) para enviar alertas y automatizar dispositivos.")
        ]
    },
    {
        "slug": "ofertas-juegos-pc-steam-ps5-switch.html",
        "icono": "🎮",
        "badge": "JUEGOS & CONSOLAS 2026",
        "titulo": "Cómo Comprar Juegos de Steam, PS5, Xbox y Switch Más Baratos",
        "descripcion": "Comparativa de ofertas digitales instantáneas y ediciones físicas con descuento en España.",
        "intro": "Pagar 70-80 € de salida por cualquier juego digital es opcional cuando sabes dónde mirar claves oficiales y rebajas físicas activas en España.",
        "keywords": ["juego", "ps5", "switch", "nintendo", "xbox", "steam", "consola", "playstation"],
        "productos_base": [
            {
                "nombre": "Ofertas Diarias de Claves PC / Steam en Instant Gaming",
                "ideal_para": "Juegos PC, DLCs y tarjetas prepago con entrega al instante",
                "precio": "Hasta -70%",
                "precio_num": "9.99",
                "tienda": "Instant Gaming",
                "url": _ig("es/"),
                "pros": "Entrega inmediata de código oficial y descuentos fuertes en catálogo PC."
            },
            {
                "nombre": "Tarjetas Prepago PSN, Xbox y Nintendo eShop",
                "ideal_para": "Pagar menos por saldo oficial para compras digitales",
                "precio": "Dto. directo",
                "precio_num": "18.99",
                "tienda": "Instant Gaming",
                "url": _ig("es/juegos/playstation-store/"),
                "pros": "Ahorro directo sobre el saldo nominal antes de comprar en la tienda de tu consola."
            },
            {
                "nombre": "Dock Hub 6 en 1 para Steam Deck / ROG Ally / Switch",
                "ideal_para": "Conectar tu consola portátil a TV/Monitor 4K y Ethernet",
                "precio": "28,99 €",
                "precio_num": "28.99",
                "tienda": "Amazon ES",
                "url": _amz("B0BQRB79NR"),
                "pros": "Salida HDMI 4K 60Hz, Gigabit Ethernet, 3x USB 3.0 y carga PD 100W."
            }
        ],
        "faqs": [
            ("¿Las claves digitales de Instant Gaming son legales y válidas en España?", "Sí, son códigos oficiales distribuibles por región EU/Global activables directamente en Steam, PlayStation, Xbox o Nintendo."),
            ("¿Dónde avisan antes de las bajadas flash en consolas?", "En el canal público @chollostech_esp de Telegram se envían alertas en tiempo real cuando cae una edición física o digital.")
        ]
    }
]


def _render_html_guia(guia, ofertas_vivas=None, fecha_iso=None):
    fecha_iso = fecha_iso or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    canonical = f"{BASE_URL}/{guia['slug']}"

    # Filtrar ofertas reales vivas relevantes para esta guía (máximo 4)
    vivas_rel = []
    if ofertas_vivas:
        kws = guia["keywords"]
        for o in ofertas_vivas:
            t_low = o.get("titulo", "").lower()
            link = o.get("link_afiliado", "")
            if link and any(k in t_low for k in kws):
                vivas_rel.append(o)
            if len(vivas_rel) >= 4:
                break

    # Construir JSON-LD ItemList
    item_list_elements = []
    for idx, p in enumerate(guia["productos_base"], start=1):
        item_list_elements.append({
            "@type": "ListItem",
            "position": idx,
            "item": {
                "@type": "Product",
                "name": p["nombre"],
                "description": p["pros"],
                "offers": {
                    "@type": "Offer",
                    "priceCurrency": "EUR",
                    "price": p["precio_num"],
                    "availability": "https://schema.org/InStock",
                    "url": p["url"]
                }
            }
        })

    json_ld_article = json.dumps({
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": guia["titulo"],
        "description": guia["descripcion"],
        "author": {"@type": "Organization", "name": "Chollos Tech España"},
        "publisher": {"@type": "Organization", "name": "Chollos Tech España", "url": f"{BASE_URL}/"},
        "datePublished": "2026-12-10",
        "dateModified": fecha_iso
    }, ensure_ascii=False, indent=2)

    json_ld_list = json.dumps({
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": guia["titulo"],
        "itemListElement": item_list_elements
    }, ensure_ascii=False, indent=2)

    json_ld_faq = json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}
            } for q, a in guia["faqs"]
        ]
    }, ensure_ascii=False, indent=2)

    rows_html = []
    cards_html = []
    for p in guia["productos_base"]:
        nom = html.escape(p["nombre"])
        ideal = html.escape(p["ideal_para"])
        prec = html.escape(p["precio"])
        tnd = html.escape(p["tienda"])
        pros = html.escape(p["pros"])
        url = html.escape(p["url"])
        rows_html.append(
            f"<tr>"
            f"<td><strong>{nom}</strong><br><span class=\"tbl-sub\">{ideal}</span></td>"
            f"<td><span class=\"price-pill\">{prec}</span></td>"
            f"<td>{tnd}</td>"
            f"<td><a href=\"{url}\" target=\"_blank\" rel=\"noopener sponsored\" class=\"tbl-btn\">Ver oferta ➔</a></td>"
            f"</tr>"
        )
        cards_html.append(
            f"<div class=\"technique-box\">"
            f"<div class=\"technique-title\">{nom} <span class=\"price-pill\">{prec}</span></div>"
            f"<p><strong>Ideal para:</strong> {ideal}</p>"
            f"<p>{pros}</p>"
            f"<a href=\"{url}\" target=\"_blank\" rel=\"noopener sponsored\" class=\"tbl-btn\">🛒 Comprobar precio en {tnd}</a>"
            f"</div>"
        )

    vivas_section = ""
    if vivas_rel:
        v_cards = []
        for o in vivas_rel:
            v_tit = html.escape(o["titulo"])
            v_pre = html.escape(o["precio"])
            v_tnd = html.escape(o["tienda"])
            v_url = html.escape(o["link_afiliado"])
            v_cards.append(
                f"<div class=\"live-item\">"
                f"<div><strong>{v_tit}</strong><div class=\"tbl-sub\">Tienda: {v_tnd}</div></div>"
                f"<div class=\"live-right\"><span class=\"price-pill\">{v_pre}</span> "
                f"<a href=\"{v_url}\" target=\"_blank\" rel=\"noopener sponsored\" class=\"tbl-btn\">Ir ➔</a></div>"
                f"</div>"
            )
        vivas_section = (
            "<h2>🔥 Ofertas detectadas hoy en tiempo real</h2>"
            "<div class=\"live-box\">" + "".join(v_cards) + "</div>"
        )

    faq_html = "".join(
        f"<div class=\"faq-item\"><div class=\"faq-q\">{html.escape(q)}</div><p class=\"faq-a\">{html.escape(a)}</p></div>"
        for q, a in guia["faqs"]
    )

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(guia['titulo'])} | Chollos Tech</title>
  <meta name="description" content="{html.escape(guia['descripcion'])}">
  <link rel="canonical" href="{canonical}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">

  <script type="application/ld+json">
  {json_ld_article}
  </script>
  <script type="application/ld+json">
  {json_ld_list}
  </script>
  <script type="application/ld+json">
  {json_ld_faq}
  </script>

  <style>
    :root {{
      --bg: #0b0f19;
      --card-bg: rgba(17, 24, 39, 0.88);
      --card-border: rgba(55, 65, 81, 0.65);
      --accent-yellow: #facc15;
      --accent-cyan: #06b6d4;
      --accent-blue: #38bdf8;
      --accent-green: #10b981;
      --text: #f8fafc;
      --text-muted: #94a3b8;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background-color: var(--bg);
      color: var(--text);
      font-family: 'Plus Jakarta Sans', sans-serif;
      line-height: 1.65;
      padding: 2rem 1rem 4rem 1rem;
      background-image:
        radial-gradient(circle at 50% 0%, rgba(6, 182, 212, 0.12) 0%, transparent 50%),
        radial-gradient(circle at 80% 20%, rgba(250, 204, 21, 0.06) 0%, transparent 40%);
    }}
    .container {{ max-width: 820px; margin: 0 auto; }}
    .nav-bar {{
      display: flex; justify-content: space-between; align-items: center;
      margin-bottom: 2rem; padding-bottom: 1rem; border-bottom: 1px solid var(--card-border);
    }}
    .nav-logo {{ font-weight: 800; font-size: 1.1rem; color: var(--accent-cyan); text-decoration: none; }}
    .nav-btn {{
      background: rgba(56, 189, 248, 0.15); color: var(--accent-blue);
      border: 1px solid rgba(56, 189, 248, 0.3); padding: 0.4rem 0.9rem;
      border-radius: 9999px; font-size: 0.85rem; font-weight: 600; text-decoration: none;
    }}
    .badge-pill {{
      display: inline-block; background: rgba(16, 185, 129, 0.15); color: var(--accent-green);
      border: 1px solid rgba(16, 185, 129, 0.3); font-size: 0.75rem; font-weight: 700;
      padding: 0.25rem 0.75rem; border-radius: 9999px; margin-bottom: 0.75rem;
    }}
    h1 {{
      font-size: 1.95rem; line-height: 1.25; font-weight: 800; margin-bottom: 0.85rem;
      background: linear-gradient(135deg, #ffffff 45%, var(--accent-yellow) 100%);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }}
    .meta-info {{ color: var(--text-muted); font-size: 0.85rem; margin-bottom: 1.5rem; }}
    h2 {{ font-size: 1.35rem; font-weight: 700; margin: 2rem 0 1rem 0; color: #ffffff; }}
    p {{ margin-bottom: 1rem; color: #cbd5e1; }}
    .table-wrap {{ overflow-x: auto; border-radius: 1rem; border: 1px solid var(--card-border); background: var(--card-bg); }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.92rem; }}
    th, td {{ padding: 0.9rem 1rem; text-align: left; border-bottom: 1px solid var(--card-border); }}
    th {{ color: var(--accent-blue); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.04em; }}
    .tbl-sub {{ font-size: 0.8rem; color: var(--text-muted); font-weight: 400; }}
    .price-pill {{
      display: inline-block; background: rgba(250, 204, 21, 0.16); color: var(--accent-yellow);
      border: 1px solid rgba(250, 204, 21, 0.35); padding: 0.15rem 0.55rem;
      border-radius: 9999px; font-weight: 800; font-size: 0.82rem; white-space: nowrap;
    }}
    .tbl-btn {{
      display: inline-block; background: rgba(14, 165, 233, 0.2); color: #38bdf8;
      border: 1px solid rgba(56, 189, 248, 0.4); padding: 0.35rem 0.8rem;
      border-radius: 9999px; text-decoration: none; font-weight: 700; font-size: 0.82rem; white-space: nowrap;
    }}
    .technique-box {{
      background: var(--card-bg); border: 1px solid var(--card-border);
      border-radius: 1rem; padding: 1.35rem; margin: 1.1rem 0;
    }}
    .technique-title {{ font-size: 1.1rem; font-weight: 800; color: #ffffff; margin-bottom: 0.5rem; display: flex; flex-wrap: wrap; gap: 0.5rem; align-items: center; }}
    .live-box {{ background: var(--card-bg); border: 1px solid rgba(16, 185, 129, 0.35); border-radius: 1rem; padding: 1rem; }}
    .live-item {{ display: flex; justify-content: space-between; align-items: center; gap: 1rem; padding: 0.7rem 0; border-bottom: 1px solid var(--card-border); }}
    .live-item:last-child {{ border-bottom: none; }}
    .live-right {{ display: flex; align-items: center; gap: 0.5rem; flex-shrink: 0; }}
    .cta-banner {{
      background: linear-gradient(135deg, rgba(14, 165, 233, 0.2), rgba(250, 204, 21, 0.12));
      border: 2px solid var(--accent-cyan); border-radius: 1rem; padding: 1.6rem; text-align: center; margin: 2.2rem 0;
    }}
    .btn-telegram {{
      display: inline-block; background: linear-gradient(135deg, #0ea5e9, #0284c7);
      color: #ffffff; text-decoration: none; padding: 0.75rem 1.5rem;
      border-radius: 9999px; font-weight: 800; margin-top: 0.75rem;
    }}
    .faq-item {{ background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 0.75rem; padding: 1.15rem; margin-bottom: 0.85rem; }}
    .faq-q {{ font-weight: 700; color: #ffffff; margin-bottom: 0.35rem; }}
    .faq-a {{ font-size: 0.9rem; color: var(--text-muted); margin: 0; }}
    footer {{ margin-top: 2.5rem; font-size: 0.78rem; color: #64748b; text-align: center; }}
  </style>
</head>
<body>
  <div class="container">
    <nav class="nav-bar">
      <a href="index.html" class="nav-logo">⚡ Chollos Tech España</a>
      <a href="https://t.me/chollostech_esp" target="_blank" rel="noopener" class="nav-btn">✈️ Ir al Telegram</a>
    </nav>

    <header>
      <div class="badge-pill">{html.escape(guia['badge'])}</div>
      <h1>{guia['icono']} {html.escape(guia['titulo'])}</h1>
      <div class="meta-info">Actualizado automáticamente el {fecha_iso} · Enlaces verificados España</div>
    </header>

    <p>{html.escape(guia['intro'])}</p>

    <h2>📊 Comparativa rápida</h2>
    <div class="table-wrap">
      <table>
        <thead>
          <tr><th>Producto</th><th>Precio Ref.</th><th>Tienda</th><th>Acceso</th></tr>
        </thead>
        <tbody>
          {"".join(rows_html)}
        </tbody>
      </table>
    </div>

    <h2>🔎 Análisis directo</h2>
    {"".join(cards_html)}

    {vivas_section}

    <div class="cta-banner">
      <h3>🚨 Alertas de bajadas y errores de precio en directo</h3>
      <p>Publicamos al instante solo ofertas verificadas en Amazon, PcComponentes, Miravia e Instant Gaming.</p>
      <a href="https://t.me/chollostech_esp" target="_blank" rel="noopener" class="btn-telegram">✈️ Unirme gratis a @chollostech_esp</a>
    </div>

    <h2>❓ Preguntas frecuentes</h2>
    {faq_html}

    <footer>
      <p>Participamos en programas de afiliación (Amazon Afiliados, Awin e Instant Gaming). Comprar desde estos enlaces no tiene coste extra para ti y financia el rastreador gratuito. | <a href="index.html" style="color:#38bdf8;">Volver al Hub</a></p>
    </footer>
  </div>
</body>
</html>
"""


def actualizar_sitemap(fecha_iso):
    urls = [
        (f"{BASE_URL}/", "daily", "1.0"),
        (f"{BASE_URL}/mejores-canales-telegram-chollos.html", "weekly", "0.8"),
        (f"{BASE_URL}/como-detectar-errores-de-precio-amazon.html", "weekly", "0.8"),
    ]
    for g in GUIAS_CONFIG:
        urls.append((f"{BASE_URL}/{g['slug']}", "daily", "0.9"))

    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, freq, prio in urls:
        lines.extend([
            "  <url>",
            f"    <loc>{loc}</loc>",
            f"    <lastmod>{fecha_iso}</lastmod>",
            f"    <changefreq>{freq}</changefreq>",
            f"    <priority>{prio}</priority>",
            "  </url>",
        ])
    lines.append("</urlset>\n")

    sitemap_path = os.path.join(BASE_DIR, "sitemap.xml")
    with open(sitemap_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return sitemap_path


def actualizar_bloque_index():
    index_path = os.path.join(BASE_DIR, "index.html")
    if not os.path.exists(index_path):
        return False
    with open(index_path, "r", encoding="utf-8") as f:
        contenido = f.read()

    cards = []
    for g in GUIAS_CONFIG:
        cards.append(
            f'      <a href="{g["slug"]}" class="link-card" style="border-left: 3px solid #38bdf8;">\n'
            f'        <div class="icon-box">{g["icono"]}</div>\n'
            f'        <div class="link-info">\n'
            f'          <div class="link-title">{html.escape(g["titulo"][:52])} <span class="price-pill" style="background:rgba(56,189,248,0.2); color:#38bdf8; border-color:rgba(56,189,248,0.4);">GUÍA SEO</span></div>\n'
            f'          <div class="link-sub">{html.escape(g["descripcion"][:88])}</div>\n'
            f'        </div>\n'
            f'        <div class="arrow-icon">➔</div>\n'
            f'      </a>'
        )
    bloque = "      <!-- INICIO_GUIAS_SEO -->\n" + "\n\n".join(cards) + "\n      <!-- FIN_GUIAS_SEO -->"

    patron = re.compile(r'      <!-- INICIO_GUIAS_SEO -->.*?<!-- FIN_GUIAS_SEO -->', re.S)
    if patron.search(contenido):
        nuevo = patron.sub(bloque, contenido, count=1)
    else:
        marcador = "      <!-- Guía SEO: Errores de Precio en Amazon -->"
        if marcador in contenido:
            # Insertar justo después de ese bloque </a>
            idx = contenido.find(marcador)
            end_a = contenido.find("</a>", idx)
            if end_a != -1:
                pos = end_a + len("</a>")
                nuevo = contenido[:pos] + "\n\n" + bloque + contenido[pos:]
            else:
                return False
        else:
            return False

    with open(index_path, "w", encoding="utf-8") as f:
        f.write(nuevo)
    return True


def actualizar_guias_seo(ofertas_vivas=None):
    fecha_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    generadas = []
    for g in GUIAS_CONFIG:
        out_path = os.path.join(BASE_DIR, g["slug"])
        html_doc = _render_html_guia(g, ofertas_vivas=ofertas_vivas, fecha_iso=fecha_iso)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html_doc)
        generadas.append(out_path)

    sitemap_path = actualizar_sitemap(fecha_iso)
    idx_ok = actualizar_bloque_index()
    print(f"🌐 SEO Programático actualizado: {len(generadas)} guías, sitemap.xml y index.html={idx_ok}")
    return generadas, sitemap_path


if __name__ == "__main__":
    actualizar_guias_seo()
