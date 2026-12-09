# Ouvre l'application comme un visiteur et la réveille si elle dort.
from playwright.sync_api import sync_playwright

URL = "https://mortality-catbond-dashboard-5zsbujtapzzhlpzqrubf5a.streamlit.app/"

with sync_playwright() as p:
    navigateur = p.chromium.launch()
    page = navigateur.new_page()
    page.goto(URL, timeout=120_000)
    page.wait_for_timeout(15_000)  # laisse la page se charger

    bouton = None
    for cadre in page.frames:  # le bouton peut être dans un cadre
        b = cadre.get_by_text("Yes, get this app back up")
        if b.count() > 0:
            bouton = b.first
            break

    if bouton:
        bouton.click()
        print("L'application dormait : réveil lancé.")
        page.wait_for_timeout(90_000)  # temps de redémarrage
    else:
        print("L'application était déjà éveillée.")
    navigateur.close()
