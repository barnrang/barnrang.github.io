import html
import glob
from string import Template

all_txt = glob.glob("txt/*.txt")
with open('template.html', 'r') as f:
    html_template = Template(f.read())

for txt in all_txt:
    filename = txt.split('/')[-1][:-4]
    with open(txt, mode='r') as f:
        all_context = f.read()
        all_context = html.escape(all_context)
        all_context = all_context.replace('\n', '\\n')
        substituted_html = html_template.substitute(note=all_context, name=filename)
        with open(f'html/{filename}.html', 'w') as ff:
            ff.write(substituted_html)
