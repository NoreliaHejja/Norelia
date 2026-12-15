#!/usr/bin/env python3
"""KDP: Selbstmitgefühl-Tagebuch für Frauen (DE) – a Self-Compassion Journal for Women – 90 napos vezetett napló (OSSZEFUZES.md #2, T3 trend, a Gentle Life Guides mellé).
Fekete-fehér, 8.5x11, fehér háttér. 6 hét-blokk × 15 nap (Neff három eleme: kedvesség, közös emberi tapasztalat, tudatos jelenlét
+ belső kritikus, szükségletek/határok, remény), blokkonként visszatekintő oldal. Nem terápia: ezt a könyv elején kimondjuk.
  python3 scripts/build_kdp_selbstmitgefuehl.py → kdp/selbstmitgefuehl-tagebuch/interior.pdf + meta.json
  borító: python3 scripts/make_sc_cover_art.py + kdp_cover.py (lásd KDP_FELTOLTES.md)"""
import json
import kdp_books as K

SLUG = "selbstmitgefuehl-tagebuch"
TITLE = "Selbstmitgefühl-Tagebuch für Frauen"
SUB = "90 Tage sanfte Fragen, die deine innere Kritikerin leiser machen, Stress lösen und dich mit dir selbst umgehen lassen wie mit einem Menschen, den du liebst"

BLOCKS = [
    ("Wahrnehmen", "Tag 1–15: Werde langsamer und nimm wahr, was wirklich in dir los ist – ohne es zu bewerten.", [
        "Wo in deinem Körper spürst du den Stress von heute? Beschreib es wie eine neugierige Freundin, nicht wie eine Kritikerin.",
        "Welches Gefühl hattest du diese Woche keine Zeit wahrzunehmen? Gib ihm einen Namen.",
        "Schreib über einen Moment heute, in dem du streng mit dir warst. Was genau hat die innere Stimme gesagt?",
        "Was trägst du gerade mit dir herum, das niemand sonst sehen kann?",
        "Vervollständige diesen Satz auf fünf verschiedene Arten: „Gerade jetzt brauche ich …“",
        "Welcher Teil deines Tages war schwer, und welcher war wenigstens ein bisschen leichter?",
        "Denk an das letzte Mal, als du geweint hast oder weinen wolltest. Was lag unter den Tränen?",
        "Was tust du normalerweise, wenn dir alles zu viel wird? Hilft es dir, oder betäubt es nur?",
        "Beschreib deine Energie heute auf einer Skala von leer bis voll. Was hat sie geraubt, was hat sie aufgefüllt?",
        "Schreib drei Gedanken auf, die heute am häufigsten kamen. Welche davon sind Tatsachen, welche Ängste?",
        "Worum hat dein Körper heute gebeten (Ruhe, Essen, Wasser, Bewegung, Stille)? Hast du zugehört?",
        "Bemerke eine kleine, schöne Sache, an der du sonst vorbeigehen würdest. Beschreib sie genau.",
        "Vor welchem Gefühl hast du am meisten Angst? Was würde passieren, wenn du es eine Minute lang zulässt?",
        "Wann hast du dich zuletzt wirklich entspannt gefühlt? Wo warst du, und wer war bei dir?",
        "Schau auf diese fünfzehn Tage zurück. Was hast du über dich gelernt, nur indem du hingeschaut hast?",
    ]),
    ("Freundlichkeit", "Tag 16–30: Übe, mit dir so zu sprechen, wie du mit einer lieben Freundin sprechen würdest.", [
        "Eine Freundin erzählt dir, sie hatte genau deinen Tag. Was würdest du ihr sagen? Jetzt schreib es an dich selbst.",
        "Schreib deinem Körper ein kurzes Dankeschön für etwas, das er heute für dich getan hat.",
        "Was ist eine freundliche Sache, die du in der nächsten Stunde für dich tun kannst? Tu sie und schreib auf, wie es sich angefühlt hat.",
        "Zähl fünf Dinge auf, die dich heute Kraft gekostet haben, auch wenn es niemand bemerkt hat.",
        "Was würde sich ändern, wenn du dir Ruhe erlauben würdest, ohne sie dir erst verdienen zu müssen?",
        "Schreib die Worte auf, die du dir als kleines Mädchen von jemandem gewünscht hättest.",
        "Welchen Fehler aus dieser Woche kannst du dir heute verzeihen? Schreib die Vergebung auf.",
        "Wie sieht „sanft mit mir sein“ an einem vollen Tag aus? Beschreib es in ganz praktischen Schritten.",
        "Schreib über ein Mal, als du jemandem, dem es schlecht ging, freundlich begegnet bist. Kannst du dir dieselbe Freundlichkeit schenken?",
        "Was musst du heute hören? Schreib es in deinen eigenen Worten auf und lies es laut vor.",
        "Nenne eine Art, wie du in letzter Zeit eine gute Freundin für dich selbst warst, egal wie klein.",
        "Beschreib deinen idealen, langsamen Morgen. Welches Stück davon könntest du diese Woche haben?",
        "Womit würdest du aufhören, wenn du wirklich glauben würdest, dass du genug bist?",
        "Schreib eine freundliche Antwort auf den Gedanken „Ich müsste schon viel weiter sein.“",
        "Schau auf diese fünfzehn Tage zurück. Welche freundlichen Worte an dich fühlten sich zuerst fremd an, und welche wahr?",
    ]),
    ("Du bist nicht allein", "Tag 31–45: Erinnere dich daran, dass Schweres zum Menschsein gehört – und kein Beweis ist, dass mit dir etwas nicht stimmt.", [
        "Mit welcher Schwierigkeit kämpfst du, die auch viele andere Frauen kennen? Wie fühlt es sich an zu wissen, dass du nicht die Einzige bist?",
        "Denk an eine Frau, die du bewunderst. Was, glaubst du, fällt ihr schwer?",
        "Schreib über ein Mal, als dir jemand von etwas Schwerem erzählt hat und du dich ihr dadurch näher gefühlt hast.",
        "Welches Gefühl versteckst du, weil du glaubst, dass es sonst niemand hat?",
        "Wenn deine Schwierigkeit sprechen könnte: Was sollten andere Menschen verstehen?",
        "Wer in deinem Leben würde verstehen, was du gerade durchmachst? Was hält dich davon ab, es ihr zu erzählen?",
        "Schreib über ein Mal, als Um-Hilfe-Bitten besser ausging, als du erwartet hattest.",
        "Wofür schämst du dich, wofür du eine Freundin niemals verurteilen würdest, wenn sie es dir erzählte?",
        "Beschreib einen Moment der Verbundenheit in letzter Zeit, auch einen kleinen mit einer fremden Person.",
        "Vervollständige den Satz: „Wie viele Frauen fühle ich mich manchmal …“",
        "Was sollte eine Frau, die nächstes Jahr in deiner Lage ist, unbedingt wissen?",
        "Wer hat dich über die Jahre leise unterstützt? Schreib ihr oder ihm einen Dankesbrief (du musst ihn nicht abschicken).",
        "Wo könntest du Menschen finden, die dich verstehen – eine Freundin, eine Gruppe, ein Kurs, eine Beratungsstelle?",
        "Schreib über eine schwere Zeit, die du überstanden hast. Wer und was hat dir dabei geholfen?",
        "Schau auf diese fünfzehn Tage zurück. Wie verändert das Wissen, nicht allein zu sein, den Blick auf deine Schwierigkeiten?",
    ]),
    ("Die innere Kritikerin", "Tag 46–60: Lerne die kritische Stimme kennen, verstehe, wovor sie dich schützen will, und antworte ihr.", [
        "Schreib wortwörtlich auf, was deine innere Kritikerin diese Woche am häufigsten gesagt hat.",
        "Wessen Stimme hat deine innere Kritikerin? Wann hast du diese Worte zum ersten Mal gehört?",
        "Wovor will dich deine innere Kritikerin wohl schützen?",
        "Gib deiner inneren Kritikerin einen Namen und beschreib sie wie eine Romanfigur. Wirkt sie jetzt weniger mächtig?",
        "Schreib eine ruhige, klare Antwort auf den härtesten Satz deiner inneren Kritikerin.",
        "Welches „Ich sollte“ hat heute deinen Tag bestimmt? Formuliere es um in „Ich möchte …“ oder „Ich entscheide mich, …“.",
        "Welchen Maßstab legst du an dich an, den du niemals von einer Freundin erwarten würdest?",
        "Denk an einen Fehler der letzten Zeit. Schreib zwei Fassungen: was die Kritikerin sagt, und was eine weise, gütige Mentorin sagen würde.",
        "Worin bist du gut, was deine innere Kritikerin nie erwähnt?",
        "Wann wird die Kritikerin am lautesten: wenn du müde, hungrig, einsam bist oder dich vergleichst? Was hilft dir in diesem Moment?",
        "Schreib über ein Mal, als die Kritikerin sich in dir geirrt hat.",
        "Was würdest du ausprobieren, wenn du keine Angst hättest, es schlecht zu machen?",
        "Beschreib eine „gut genug“-Version einer Aufgabe, die du aufschiebst, weil sie perfekt werden soll.",
        "Schreib dir einen kleinen Erlaubnisschein: „Ich erlaube mir, …“",
        "Schau auf diese fünfzehn Tage zurück. Wie hat sich deine Beziehung zu deiner inneren Kritikerin verändert?",
    ]),
    ("Bedürfnisse und Grenzen", "Tag 61–75: Finde heraus, was du brauchst, sag es klar, und schütze deine Zeit und Kraft.", [
        "Was raubt dir jede Woche Kraft, ohne dass du es je hinterfragt hast? Könnte sich ein Teil davon ändern?",
        "Schreib deine fünf wichtigsten Bedürfnisse gerade auf (zum Beispiel Schlaf, Ruhe, Hilfe, Spaß, Nähe). Welches kommt am kürzesten?",
        "Schreib über ein Mal, als du Ja gesagt hast, obwohl du Nein sagen wolltest. Was hat es dich gekostet?",
        "Formuliere einen freundlichen, klaren Satz, mit dem du nächstes Mal Nein sagen kannst.",
        "Bei wem fühlst du dich am meisten wie du selbst? Bei wem fühlst du dich kleiner?",
        "Welche Aufgabe könntest du diese Woche abgeben, weglassen oder weniger perfekt erledigen?",
        "Wie sieht dein idealer Abend aus? Was steht zwischen dir und diesem Abend?",
        "Schreib über eine Grenze, die jemand dir gegenüber gesetzt hat und die du respektiert hast. Warum war sie in Ordnung?",
        "Welches schlechte Gewissen meldet sich, wenn du für dich sorgst? Antworte ihm schriftlich.",
        "Worum möchtest du einen nahestehenden Menschen bitten? Schreib die Bitte so einfach wie möglich auf.",
        "Wie viel Zeit gehörte diese Woche wirklich dir? Wie viel hättest du gern?",
        "Welches kleine tägliche Ritual könnte deinem Nervensystem sagen, dass du sicher bist (zum Beispiel Tee, ein Spaziergang, Musik)?",
        "Schreib eine Liste von Dingen, zu denen du Nein sagen darfst.",
        "Was hast du diese Woche geschützt: deinen Schlaf, deine Zeit, deinen Frieden? Feiere es.",
        "Schau auf diese fünfzehn Tage zurück. Auf welches Bedürfnis oder welche Grenze bist du am stolzesten?",
    ]),
    ("Hoffnung und Wachstum", "Tag 76–90: Schau, wie weit du gekommen bist, und entscheide, wie du ab jetzt mit dir umgehen willst.", [
        "Lies deinen Eintrag von Tag 1. Was möchtest du der Frau sagen, die ihn geschrieben hat?",
        "Wie bist du während dieses Tagebuchs sanfter mit dir geworden?",
        "Beschreib die Frau, die du gerade wirst. Was tut sie an einem schweren Tag anders?",
        "Welche drei kleinen Dinge helfen dir zuverlässig, dich besser zu fühlen? Bewahre diese Liste dort auf, wo du sie siehst.",
        "Schreib über einen Traum, den du beiseitegelegt hast. Gibt es eine winzige Version davon, mit der du anfangen könntest?",
        "Worauf bist du diesen Monat stolz, das nichts mit Leistung zu tun hat?",
        "Welchen freundlichen Satz aus diesen Seiten möchtest du behalten? Schreib ihn hier ab.",
        "Wofür willst du dich nicht mehr entschuldigen?",
        "Schreib einen Brief an dich für den nächsten schweren Tag. Fang so an: „Liebe Ich, ich weiß, das ist gerade schwer …“",
        "Mit wem möchtest du diese sanftere Art zu leben teilen? Was würdest du ihr sagen?",
        "Wie sieht eine mitfühlende Woche für dich jetzt aus? Plane das Wichtigste.",
        "Nenne eine Angst vor der Zukunft und schreib die liebevollste Antwort darauf, die dir einfällt.",
        "Schreib zehn Dinge auf, die du an dir schätzt. Lass dir Zeit.",
        "Was tust du, wenn die innere Kritikerin zurückkommt (denn das wird sie)? Schreib deinen Plan auf.",
        "Lies diese 90 Tage noch einmal durch. Was ist das Wichtigste, das du über dich gelernt hast?",
    ]),
]

FEEL = "ruhig · müde · ängstlich · traurig · hoffnungsvoll · überfordert · dankbar · einsam · zufrieden"

CSS = """
.dh{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #111;padding-bottom:.06in;margin-bottom:.16in}
.dh b{font-size:22pt;font-weight:800}.dh span{font-size:11pt;color:#444}
.pr{font-size:14.5pt;line-height:1.45;font-weight:600;margin:0 0 .14in}
.lbl{font-size:11pt;font-weight:700;margin:.12in 0 .04in;letter-spacing:.03em;text-transform:uppercase}
.feel{font-size:11pt;color:#333;margin-bottom:.06in}
.ln{border-bottom:1px solid #9a9a9a;height:.34in}
.blk{border:2px solid #111;border-radius:14px;padding:.3in;margin-bottom:.25in}
.q{font-size:12.5pt;font-weight:700;margin:.16in 0 .04in}
.body{font-size:13pt;line-height:1.55}
"""


def lines(n):
    return "".join("<div class='ln'></div>" for _ in range(n))


def day_page(n, theme, prompt):
    return (f"<div class='page'><div class='dh'><b>Tag {n}</b><span>{theme} · Datum: ____________</span></div>"
            f"<div class='lbl'>Heute fühle ich mich</div><div class='feel'>{FEEL} · anders: ________</div>"
            f"<p class='pr' style='margin-top:.14in'>{prompt}</p>{lines(13)}"
            f"<div class='lbl'>Eine freundliche Sache, die ich heute für mich tue</div>{lines(2)}"
            f"<div class='lbl'>Was ich einer Freundin mit meinem Tag sagen würde</div>{lines(2)}{K.foot(str(n))}</div>")


def review_page(i, theme, start):
    qs = ["Was war in diesen fünfzehn Tagen am schwersten?", "Was hat geholfen, auch nur ein bisschen?",
          "Welche freundlichen Worte an mich will ich behalten?", "Das übe ich in den nächsten fünfzehn Tagen:"]
    body = "".join(f"<div class='q'>{q}</div>{lines(4)}" for q in qs)
    return (f"<div class='page'><div class='dh'><b>Rückblick {i} von 6</b><span>{theme} · Tag {start}–{start + 14}</span></div>"
            f"<div class='lbl'>Wie freundlich war ich zu mir? (einkreisen)</div><div class='feel' style='font-size:14pt'>1 &nbsp; 2 &nbsp; 3 &nbsp; 4 &nbsp; 5 &nbsp; 6 &nbsp; 7 &nbsp; 8 &nbsp; 9 &nbsp; 10</div>{body}</div>")


def main():
    assert len(BLOCKS) == 6 and all(len(p) == 15 for _, _, p in BLOCKS)
    allp = [p for _, _, ps in BLOCKS for p in ps]
    assert len(set(allp)) == 90
    K.CSS += CSS
    pages = [
        f"<div class='page center'><h1 style='font-size:36pt'>Selbstmitgefühl-<br>Tagebuch für Frauen</h1>"
        f"<p class='sub' style='font-size:14pt;max-width:5.6in'>{SUB}</p>"
        "<div class='box' style='width:5in;margin-top:.5in;font-size:14pt'><b>Dieses Tagebuch gehört:</b><div class='line'></div>"
        "<b style='display:block;margin-top:.2in'>Begonnen am:</b><div class='line'></div></div></div>",
        "<div class='page'><h2>So nutzt du dieses Tagebuch</h2><div class='body'>"
        "<p>Dieses Tagebuch schenkt dir 90 Tage lang jeden Tag eine sanfte Frage. Meist brauchst du fünf bis zehn Minuten. Wenn du einen Tag verpasst, machst du einfach dort weiter, "
        "wo du aufgehört hast: Hier kannst du nicht in Rückstand geraten.</p>"
        "<p>Die 90 Tage sind in sechs Teile zu je fünfzehn Tagen gegliedert: <b>Wahrnehmen</b>, <b>Freundlichkeit</b>, <b>Du bist nicht allein</b>, <b>Die innere Kritikerin</b>, "
        "<b>Bedürfnisse und Grenzen</b> sowie <b>Hoffnung und Wachstum</b>. Nach jedem Teil folgt eine kurze Rückblick-Seite.</p>"
        "<p>Der Aufbau folgt den drei Bestandteilen von Selbstmitgefühl, wie die Psychologin Kristin Neff sie beschreibt: dir selbst freundlich statt hart zu begegnen, "
        "dich daran zu erinnern, dass Schweres zum Menschsein gehört, und schmerzhafte Gefühle wahrzunehmen, ohne von ihnen fortgerissen zu werden.</p>"
        "<p>Jede Tagesseite fragt, wie du dich fühlst, gibt dir eine Frage und endet mit zwei kleinen Fragen: eine freundliche Sache, die du für dich tust, und was du einer Freundin "
        "mit deinem Tag sagen würdest. Schreib so viel oder so wenig, wie du magst. Niemand gibt dir Noten.</p></div>"
        "<div class='blk' style='margin-top:.2in;font-size:11.5pt;line-height:1.5'><b>Bitte beachte.</b> Dieses Tagebuch ist ein Werkzeug zur Selbstreflexion, keine Therapie und keine ärztliche Beratung. "
        "Wenn du dich nicht sicher, hoffnungslos oder überfordert fühlst, wende dich bitte an deine Ärztin oder deinen Arzt, eine Beratungsstelle oder ein Krisentelefon. "
        "Deutschland: TelefonSeelsorge 0800 111 0 111 oder 0800 111 0 222 (kostenlos, rund um die Uhr). Österreich: 142. Schweiz: 143. Im Notfall: 112.</div>"
        "<div style='margin-top:auto' class='sub'>Copyright © 2026 AureliaVenn. Alle Rechte vorbehalten. Gestaltet von unserem kleinen Shop AureliaVenn mit Unterstützung von KI-Werkzeugen. "
        "Kein Teil dieses Buches darf zum Weiterverkauf vervielfältigt werden.</div></div>",
        "<div class='page'><h2>Wo ich heute stehe</h2><p class='sub' style='font-size:12pt'>Füll diese Seite vor Tag 1 aus. Am Ende liest du sie noch einmal.</p>"
        + "".join(f"<div class='q'>{q}</div>{lines(3)}" for q in [
            "Wie spreche ich normalerweise mit mir, wenn etwas schiefgeht?",
            "Was bin ich am meisten leid zu tragen?",
            "Was möchte ich öfter fühlen?",
            "Warum habe ich gerade jetzt zu diesem Tagebuch gegriffen?",
            "In 90 Tagen hoffe ich, dass …"]) + "</div>",
    ]
    n = 0
    for bi, (theme, intro, prompts) in enumerate(BLOCKS, start=1):
        start = n + 1
        pages.append(f"<div class='page center'><p class='sub' style='font-size:13pt;letter-spacing:.15em'>TEIL {bi} VON 6</p><h1 style='font-size:36pt'>{theme}</h1>"
                     f"<p style='font-size:14pt;line-height:1.55;max-width:5.4in'>{intro}</p></div>")
        for p in prompts:
            n += 1
            pages.append(day_page(n, theme, p))
        pages.append(review_page(bi, theme, start))
    pages.append("<div class='page'><h2>Ein Brief an die Frau, die angefangen hat</h2><p class='sub' style='font-size:12pt'>Lies zuerst deine Seite „Wo ich heute stehe“. Dann schreib ihr.</p>"
                 f"{lines(20)}</div>")
    pages.append("<div class='page'><h2>Mein sanfter Notfallkoffer</h2><p class='sub' style='font-size:12pt'>Diese Seite ist für schwere Tage.</p>"
                 + "".join(f"<div class='q'>{q}</div>{lines(3)}" for q in [
                     "Drei Dinge, die meinen Körper beruhigen:", "Drei Menschen, an die ich mich wenden kann:", "Freundliche Worte, die mir guttun:",
                     "Was ich meiner inneren Kritikerin sage:", "Eine kleine Sache, die ich immer für mich tun kann:"])
                 + "<p class='sub' style='margin-top:auto;font-size:10.5pt'>Wenn du dir mehr Unterstützung wünschst: Die Bücher von Clara Linden "
                   "(zum Beispiel <i>Und wer kümmert sich um Mama?</i> und <i>Die Frau, die neu anfing</i>) bieten praktische, sanfte Hilfe für schwere Zeiten.</p></div>")
    K.paros_vege(pages)
    out = K.KDP / SLUG / "tmp" / "interior.html"; K.html(pages, out)
    np = K.render(out, K.KDP / SLUG / "interior.pdf")
    meta = {"slug": SLUG, "pages": np, "title": TITLE, "sub": SUB, "price": "9,99", "color": "#5E7A6B", "lang": "de",
            "cover_sub": "90 Tage sanfte Fragen · 5 Minuten am Tag"}
    (K.KDP / SLUG / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print("days", n, "pages", np)


if __name__ == "__main__":
    main()
