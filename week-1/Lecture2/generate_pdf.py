import markdown
import xhtml2pdf.pisa as pisa

md_path = r'C:\Users\Joys9\RiderProjects\DigiBusiLearning\week-1\Lecture2\lecture-02-learning-guide.md'
pdf_path = r'C:\Users\Joys9\RiderProjects\DigiBusiLearning\week-1\Lecture2\lecture-02-learning-guide.pdf'

with open(md_path, encoding='utf-8') as f:
    md_content = f.read()

html_body = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])

css = """
body { font-family: Arial, sans-serif; font-size: 11px; margin: 20px; line-height: 1.5; }
h1 { font-size: 18px; color: #1a237e; border-bottom: 2px solid #1a237e; padding-bottom: 5px; }
h2 { font-size: 15px; color: #283593; margin-top: 20px; border-bottom: 1px solid #c5cae9; }
h3 { font-size: 13px; color: #3949ab; margin-top: 15px; }
h4 { font-size: 12px; color: #3949ab; margin-top: 10px; }
blockquote { background: #e8eaf6; border-left: 4px solid #3949ab; padding: 10px 15px; margin: 10px 0; font-size: 10px; }
table { border-collapse: collapse; width: 100%; margin: 10px 0; }
th { background: #283593; color: white; padding: 6px; text-align: left; font-size: 10px; }
td { border: 1px solid #c5cae9; padding: 5px; font-size: 10px; }
tr:nth-child(even) { background: #e8eaf6; }
code { background: #f5f5f5; padding: 2px 4px; font-family: monospace; font-size: 10px; }
pre { background: #263238; color: #eceff1; padding: 12px; font-size: 9px; font-family: monospace; white-space: pre-wrap; }
hr { border: 1px solid #c5cae9; margin: 15px 0; }
"""

html_full = (
    '<!DOCTYPE html><html><head><meta charset="utf-8"><style>'
    + css
    + '</style></head><body>'
    + html_body
    + '</body></html>'
)

with open(pdf_path, 'wb') as out:
    result = pisa.CreatePDF(html_full, dest=out, encoding='utf-8')

if result.err:
    print('PDF Fehler:', result.err)
else:
    print('PDF erfolgreich erstellt:', pdf_path)
