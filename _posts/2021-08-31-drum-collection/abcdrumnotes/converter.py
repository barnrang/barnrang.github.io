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
    try:
        with open(f'txt/{filename}.swing', 'r') as f:
            swing, swing_tempo = f.read().split(' ')
    except:
        swing, swing_tempo = 0.5, 1/16

    all_context = html.escape(all_context)
    all_context = all_context.replace('\n', '\\n')
    all_context = all_context.replace('&quot;', '\\"')
    substituted_html = html_template.substitute(
        note=all_context, name=filename, swing=swing, swing_tempo=swing_tempo)
    with open(f'html/{filename}.html', 'w') as ff:
        ff.write(substituted_html)
