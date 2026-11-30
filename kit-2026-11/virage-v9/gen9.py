#!/usr/bin/env python3
"""Kit SOD v9 (virage 30 nov. 2026) : tutoiement, style du site (nuit, or, Hanken Grotesk, Instrument Serif),
fond echiquier du roi. 1080x1350 pour Facebook / LinkedIn."""
import os, subprocess, sys

D = os.path.dirname(os.path.abspath(__file__))
F = "/home/claude/kit/fonts9"
W, H = 1080, 1350

CSS = f"""<style>
@font-face{{font-family:HG;src:url(file://{F}/fontsource-hanken-grotesk-5.3.0/files/hanken-grotesk-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:HG;src:url(file://{F}/fontsource-hanken-grotesk-5.3.0/files/hanken-grotesk-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:HG;src:url(file://{F}/fontsource-hanken-grotesk-5.3.0/files/hanken-grotesk-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:HG;src:url(file://{F}/fontsource-hanken-grotesk-5.3.0/files/hanken-grotesk-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:HG;src:url(file://{F}/fontsource-hanken-grotesk-5.3.0/files/hanken-grotesk-latin-800-normal.woff2);font-weight:800}}
@font-face{{font-family:IS;src:url(file://{F}/fontsource-instrument-serif-5.3.0/files/instrument-serif-latin-400-normal.woff2)}}
@font-face{{font-family:IS;font-style:italic;src:url(file://{F}/fontsource-instrument-serif-5.3.0/files/instrument-serif-latin-400-italic.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#07080b;color:#f4efe4;font-family:HG,sans-serif;position:relative}}
.bg{{position:absolute;inset:0;background:url(file://{D}/bg-edu.jpg) center/cover}}
.veil{{position:absolute;inset:0;background:linear-gradient(180deg,#07080bcc 0%,#07080b99 35%,#07080bee 75%,#07080b 100%)}}
.wrap{{position:absolute;left:84px;right:84px;top:84px;bottom:150px;display:flex;flex-direction:column;justify-content:center;z-index:2}}
.brand{{display:flex;align-items:center;gap:18px;font-size:20px;font-weight:700;letter-spacing:7px;color:#d9b46a}}
.brand i{{display:block;width:56px;height:2px;background:linear-gradient(90deg,#d9b46a,#d9b46a00)}}
.chip{{display:inline-block;margin-top:34px;border:1.5px solid #d9b46a88;border-radius:40px;padding:10px 22px;font-size:19px;font-weight:700;letter-spacing:3px;color:#e8c98a;background:#d9b46a12}}
h1{{font-family:IS;font-weight:400;font-size:98px;line-height:.98;margin-top:22px;letter-spacing:-.5px}}
h1 em{{font-style:italic;color:#e3bf74}}
.sub{{font-size:28px;line-height:1.4;color:#f4efe4c0;margin-top:22px}}
.card{{margin-top:48px;border-radius:26px;padding:40px 44px;background:linear-gradient(160deg,#ffffff10,#ffffff04);border:1.5px solid #d9b46a40;box-shadow:0 30px 80px #000c,inset 0 1px 0 #ffffff12;backdrop-filter:blur(6px)}}
.row{{display:flex;gap:24px;align-items:flex-start;margin:14px 0}}
.n{{flex:0 0 54px;height:54px;border-radius:50%;border:1.5px solid #d9b46a;color:#e3bf74;font-family:IS;font-size:34px;display:flex;align-items:center;justify-content:center}}
.t{{font-size:30px;font-weight:700;line-height:1.2}}
.s{{font-size:23px;color:#f4efe4a8;line-height:1.4;margin-top:5px}}
.note{{margin-top:22px;padding-left:78px;font-family:IS;font-style:italic;font-size:32px;color:#e3bf74}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:28px}}
.h{{font-size:18px;font-weight:800;letter-spacing:4px;color:#d9b46a;margin-bottom:14px}}
.li{{font-size:24px;line-height:1.75;color:#f4efe4d0}}
.ok{{color:#86d6a0;font-weight:800}} .no{{color:#e98b7c;font-weight:800}}
.box{{margin-top:28px;border-top:1px solid #d9b46a40;padding-top:24px;font-size:26px;font-weight:600;line-height:1.4}}
.foot{{position:absolute;left:84px;right:84px;bottom:64px;display:flex;justify-content:space-between;align-items:center;z-index:2;font-size:19px;font-weight:700;letter-spacing:5px}}
.foot .u{{color:#d9b46acc}} .foot .c{{color:#07080b;background:linear-gradient(135deg,#b88a3e,#f3d58f 50%,#c99a4c);padding:14px 24px;border-radius:40px;letter-spacing:3px}}
/* vente */
.top{{position:absolute;left:0;top:0;width:{W}px;height:602px;background:url(file://{D}/roi-top.jpg) center/cover}}
.top:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#07080b55 0%,#07080b00 30%,#07080b00 60%,#07080b 100%)}}
.sale{{position:absolute;left:84px;right:84px;top:470px;z-index:2}}
.sale h1{{font-size:92px}}
.coups{{margin-top:26px;display:grid;gap:10px}}
.cp{{display:flex;gap:18px;align-items:center;font-size:26px;font-weight:600}}
.cp b{{font-family:IS;font-weight:400;font-size:32px;color:#e3bf74;width:30px}}
.offer{{margin-top:30px;border:1.5px solid #d9b46a66;border-radius:22px;padding:26px 30px;background:#d9b46a0f}}
.offer .big{{font-family:IS;font-size:52px;line-height:1}} .offer .big em{{font-style:italic;color:#e3bf74}}
.offer .sm{{font-size:22px;color:#f4efe4c8;line-height:1.5;margin-top:12px}}
.tx{{font-size:16px;color:#f4efe470;margin-top:10px;letter-spacing:1px}}
</style>"""


def foot(cta="ÉCRIS-MOI DÉMO"):
    return f'<div class=foot><span class=u>STRATEGIEOPTIMALEDIGITALE.COM</span><span class=c>{cta}</span></div>'


def head(chip, title, sub=""):
    s = f'<div class=sub>{sub}</div>' if sub else ""
    return (f'<div class=brand><i></i>STRATÉGIE OPTIMALE | DIGITALE</div>'
            f'<div><span class=chip>{chip}</span></div><h1>{title}</h1>{s}')


def rows(items):
    o = ""
    for i, (t, s) in enumerate(items, 1):
        o += f'<div class=row><div class=n>{i}</div><div><div class=t>{t}</div><div class=s>{s}</div></div></div>'
    return o


def edu(chip, title, card, sub="", cta="ÉCRIS-MOI DÉMO"):
    return f'<div class=bg></div><div class=veil></div><div class=wrap>{head(chip, title, sub)}<div class=card>{card}</div></div>{foot(cta)}'


P = {}
P["v9-01-crm-portail-app"] = edu("GUIDE · LES OUTILS", "CRM, portail, app terrain :<br><em>c'est quoi la différence?</em>", rows([
    ("Le CRM : le cerveau du bureau", "Demandes, soumissions, relances, finances. Toi et ton adjointe."),
    ("Le portail client : la vitrine", "Ton client suit son projet, signe et paie. Sans t'appeler."),
    ("L'app terrain : les bras", "Punch, photos, rapports, signature sur place. Sur le cell de tes gars."),
]) + '<div class=note>Le vrai gain : quand les trois se parlent.</div>', cta="VOIS LES DÉMOS")

P["v9-02-avis-google"] = edu("MÉTHODE · AVIS GOOGLE", "Le meilleur moment pour demander un avis?<br><em>Le jour même.</em>", rows([
    ("Quand le client est content", "Pas 3 semaines plus tard. Le soir de la fin des travaux."),
    ("Un lien direct", "Pas « cherche-nous sur Google ». Un clic, la page d'avis s'ouvre."),
    ("Un message personnel, avec son prénom", "« Merci Pierre, si t'es satisfait, un avis nous aide beaucoup. »"),
    ("Une seule relance", "Deux jours après. Ensuite, on lâche prise."),
]))

P["v9-03-pipeline"] = edu("GUIDE · VENTES", "Ton pipeline de ventes<br><em>en 6 étapes.</em>", rows([
    ("Nouvelle demande", "Elle vient d'entrer. Réponds en moins d'une heure."),
    ("Contacté", "Vous vous êtes parlé. Le besoin est clair."),
    ("Visite ou évaluation", "La date est au calendrier."),
    ("Soumission envoyée", "La relance part toute seule."),
    ("Négociation", "Questions, ajustements."),
    ("Gagné ou perdu", "Et tu notes pourquoi. C'est là que tu apprends."),
]), sub="Chaque demande est à une seule étape. Toujours.")

P["v9-04-abonnement-sur-mesure"] = edu("GUIDE · CHOISIR", "Abonnement ou sur mesure?<br><em>Comment choisir.</em>",
    '<div class=cols><div><div class=h>ABONNEMENT</div><div class=li>'
    '<span class=ok>✓</span> Rapide à démarrer<br><span class=ok>✓</span> Mises à jour incluses<br>'
    '<span class=no>✕</span> C\'est toi qui t\'adaptes<br><span class=no>✕</span> Des modules inutiles<br>'
    '<span class=no>✕</span> Le prix monte avec l\'équipe</div></div>'
    '<div><div class=h>SUR MESURE</div><div class=li>'
    '<span class=ok>✓</span> Bâti autour de tes étapes<br><span class=ok>✓</span> À tes couleurs<br>'
    '<span class=ok>✓</span> Seulement ce qui sert<br><span class=no>✕</span> Un bon partenaire à choisir<br>'
    '<span class=no>✕</span> Plus de décisions au départ</div></div></div>'
    '<div class=box>La bonne question : ta façon de travailler te démarque? Ne la change pas pour entrer dans un logiciel.</div>')

P["v9-05-trois-automatisations"] = edu("GUIDE · PAR OÙ COMMENCER", "Les 3 automatisations<br><em>à faire en premier.</em>", rows([
    ("Réponse automatique aux demandes", "Ton client a une réponse en quelques minutes, même si t'es sur un toit."),
    ("Relance automatique des soumissions", "Jour 2, jour 5, jour 10. Plus rien ne dort."),
    ("Demande d'avis Google", "Le soir de la fin des travaux, avec un lien direct."),
]) + '<div class=note>Commence par une seule. Mesure un mois.</div>', sub="Pas besoin de tout changer d'un coup.")

P["v9-00-5-coups"] = (
    '<div class=top></div><div class=sale>'
    '<div class=brand><i></i>STRATÉGIE OPTIMALE | DIGITALE</div>'
    '<h1 style="margin-top:18px"><em>5 coups d\'avance</em><br>sur ton concurrent.</h1>'
    '<div class=coups>'
    + "".join(f'<div class=cp><b>{i}</b>{t}</div>' for i, t in enumerate([
        "Un site trouvé par Google et par les IA",
        "Un CRM qui ne perd aucun appel",
        "Des relances qui partent toutes seules",
        "Une app terrain et des portails clients",
        "Savoir ce que ton marketing rapporte"], 1))
    + '</div><div class=offer><div class=big>2 500 $ <em>pour 5 blocs</em></div>'
    '<div class=sm>50 % à la signature. L\'autre 50 % quand t\'es 100 % satisfait.<br>1er mois gratuit, ensuite 497 $/mois.</div>'
    '<div class=tx>PRIX AVANT TAXES</div></div></div>' + foot())

P["v9-06-appels-manques"] = edu("CALCUL · ENTREPRENEURS", "Combien te coûtent<br><em>tes appels manqués?</em>",
    '<div class=h>LA FORMULE</div>'
    '<div class=t style="font-weight:600;line-height:1.7">Appels manqués par semaine<br><span style="color:#e3bf74">×</span> % qui seraient devenus clients<br><span style="color:#e3bf74">×</span> valeur moyenne d\'un contrat<br><span style="color:#e3bf74">×</span> 52 semaines</div>'
    '<div class=box>Exemple : 3 × 25 % × 5 000 $ × 52 = <span style="color:#e3bf74">195 000 $ par année.</span><div class=s style="margin-top:8px">Chiffres d\'exemple. Fais le calcul avec les tiens.</div></div>',
    sub="Ça ne paraît pas dans tes états financiers. Mais ça coûte.")

P["v9-07-relance-soumission"] = edu("MÉTHODE · SOUMISSIONS", "La relance de soumission<br><em>en 3 touches.</em>", rows([
    ("Jour 2 : la vérification", "« As-tu bien reçu la soumission? Des questions? »"),
    ("Jour 5 : la valeur", "Une photo d'un projet semblable, un détail qui rassure."),
    ("Jour 10 : la décision", "« Veux-tu qu'on réserve une date ou qu'on ferme le dossier? »"),
]) + '<div class=note>Le secret : que ça parte tout seul.</div>',
    sub="Une soumission sans relance, c'est un client qui choisit quelqu'un d'autre.")

P["v9-08-loi25"] = edu("LOI 25 · ENTREPRENEURS", "Ton site a un formulaire?<br><em>La Loi 25 te vise.</em>", rows([
    ("Un responsable des renseignements personnels", "Par défaut, c'est toi, le plus haut placé de l'entreprise."),
    ("Son titre et ses coordonnées sur le site", "Une section claire suffit."),
    ("Une politique de confidentialité en français", "Ce que tu recueilles, pourquoi, et les droits des gens."),
    ("Un consentement clair avant tout suivi", "Pas de pixel ni de témoin avant le « j'accepte »."),
]) + '<div class=s style="margin-top:18px;font-size:17px;color:#f4efe470">Source : Commission d\'accès à l\'information (cai.gouv.qc.ca). Pas un avis juridique.</div>',
    sub="Aucune exemption pour les petites entreprises.")


def render(name, body):
    p = f"{D}/html/{name}.html"
    open(p, "w").write(f"<!doctype html><html><head><meta charset=utf-8>{CSS}</head><body>{body}</body></html>")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--virtual-time-budget=3000", f"--window-size={W},{H}",
                    f"--screenshot={D}/png/{name}.png", f"file://{p}"], capture_output=True)


if __name__ == "__main__":
    only = sys.argv[1:]
    for n, b in P.items():
        if not only or n in only:
            render(n, b)
    print(sorted(os.listdir(f"{D}/png")))
