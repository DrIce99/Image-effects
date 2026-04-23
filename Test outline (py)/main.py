import cv2
import numpy as np
import urllib.request

def elabora_immagine_a_svg(source, output_name="output.svg", colore="#3498db", precisione=0.0005):
    try:
        if source.startswith(('http://', 'https://')):
            req = urllib.request.Request(source, headers={'User-Agent': 'Mozilla/5.0'})
            resp = urllib.request.urlopen(req)
            data = np.asarray(bytearray(resp.read()), dtype="uint8")
            img = cv2.imdecode(data, cv2.IMREAD_UNCHANGED)
        else:
            img = cv2.imread(source, cv2.IMREAD_UNCHANGED)
        if img is None: raise ValueError("Sorgente non valida.")
    except Exception as e: return f"Errore: {e}"

    if len(img.shape) == 3 and img.shape[2] == 4:
        canale_target = img[:, :, 3]
    else:
        canale_target = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if len(img.shape) == 3 else img

    # --- MASSIMA SENSIBILITÀ ---
    # 1. Rimosso il GaussianBlur per non perdere micro-dettagli
    # 2. Abbassate le soglie di Canny (50, 150 invece di 100, 200)
    edges = cv2.Canny(canale_target, 50, 150)
    
    dist_transform = cv2.distanceTransform(edges, cv2.DIST_L2, 5)

    # 4. GENERAZIONE VETTORIALE (RETR_LIST per prendere tutto, anche i buchi interni)
    contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    h, w = canale_target.shape
    
    svg_lines = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://w3.org">']
    
    for cnt in contours:
        # --- RIDOTTO FILTRO RUMORE ---
        # Abbassato a 1 per non scartare quasi nulla
        if cv2.arcLength(cnt, True) < 2: continue 

        mask = np.zeros(edges.shape, dtype=np.uint8)
        cv2.drawContours(mask, [cnt], -1, 255, -1)
        
        _, loc_max, _, _ = cv2.minMaxLoc(dist_transform, mask=mask)
        # Spessore minimo garantito a 0.5 per le linee finissime
        spessore_locale = max(0.5, loc_max * 1.8)

        epsilon = precisione * cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, epsilon, True)
        
        if len(approx) > 1:
            pts = approx.reshape(-1, 2)
            points_str = " ".join([f"{p[0]},{p[1]}" for p in pts])
            # Usiamo path aperto (non Z finale) se vuoi evitare chiusure forzate su linee sottili
            path_data = f"M {points_str}" 
            
            svg_lines.append(f'  <path d="{path_data}" stroke="{colore}" fill="none" '
                             f'stroke-width="{spessore_locale:.2f}" stroke-linejoin="round" '
                             f'stroke-linecap="round" />')
    
    svg_lines.append('</svg>')

    with open(output_name, "w") as f:
        f.write("\n".join(svg_lines))
    
    return f"Successo! SVG ipersensibile creato: {output_name}"

url_o_percorso = "https://www.sideproject.games/wp-content/uploads/2024/12/zenless_zone_zero_miyabi_guide_guild_copertina.webp"
print(elabora_immagine_a_svg(url_o_percorso, colore="#3498db"))
