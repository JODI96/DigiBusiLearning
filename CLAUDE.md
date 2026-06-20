# DigiBusiLearning — Exam Sprint Instructions

Ich mache einen Exam Sprint für das Modul [MODUL NAME]
([PROFS]).

Ich bin bei Lecture [X] — [Thema].

Schritt 1: Erstelle zuerst die Datei
C:\Users\Joys9\RiderProjects\DigiBusiLearning\week-[W]\Lecture[X]\lecture-0[X]-learning-guide.md

Orientiere dich dabei exakt am Format von:
C:\Users\Joys9\RiderProjects\SePractice2\week-2\Lecture5\lecture-05-learning-guide.md

Das Format enthält:
- Prüfungsrelevanz-Box ganz oben (HOCH / MITTEL / NICHT PRÜFUNGSRELEVANT)
- Kapitel mit vollständigem, detailliertem Inhalt + Prüfungshinweis am Ende jedes Kapitels
- Prose-Erklärungen (nicht nur Bullet Points) — jedes Konzept so erklärt,
  dass man es beim Durchlesen direkt versteht
- Tabellen für alle Vergleiche
- Konkrete Beispiele für abstrakte Konzepte
- Kapitel "Schnellreferenz" (alles kompakt in einem Code-Block)
- Kapitel "Übungsfragen" (10–12 Fragen, kalt lösbar ohne nachschauen)
- Quellen-Abschnitt

PDFs befinden sich in:
C:\Users\Joys9\RiderProjects\DigiBusiLearning\week-[W]\Lecture[X]\

PDFs können nicht direkt gelesen werden — extrahiere den Text mit Python/fitz:
python -c "import fitz; doc = fitz.open(r'PFAD\DATEI.pdf'); text = ''.join(f'\n\n=== PAGE {i+1} ===\n' + p.get_text() for i,p in enumerate(doc)); open(r'PFAD\output.txt', 'w', encoding='utf-8').write(text)"

Nach dem Learning Guide: Erstelle ausserdem ein PDF im gleichen Ordner.
Verwende dafür Python mit markdown + xhtml2pdf (beide sind installiert).

Schritt 2: Starte danach eine interaktive Lernsession, Kapitel für Kapitel.

Lernworkflow (strikt einhalten):
1. Erst ALLES eines Kapitels vollständig erklären — dann Fragen stellen.
   NIE Fragen vor vollständiger Erklärung.
2. Unbekannte Begriffe immer zuerst erklären, dann abfragen.
3. Ich antworte, du korrigierst ohne Musterantwort zu geben.
4. Dann weiter zum nächsten Kapitel.
5. Am Ende: Gap-Analyse — kann ich alle Übungsfragen mit dem Stoff lösen?

Sprache: Deutsch. Terminologie des Dozenten verwenden.

Starte mit Schritt 1 (Learning Guide + PDF erstellen),
dann direkt mit Kapitel 1 der Lernsession.
