"""Builds upwork/index.html from index.html: videos only, no contact details, no links out."""
import re, pathlib
root = pathlib.Path(__file__).parent
s = (root / 'index.html').read_text(encoding='utf-8')

def cut(pattern, new=''):
    global s
    s, n = re.subn(pattern, lambda m: new, s, flags=re.S)
    assert n >= 1, pattern

for sec in ('cv', 'web', 'tools'):
    cut(rf'\s*<section class="block" id="{sec}">.*?</section>')
cut(r'\s*<section class="contact" id="contact">.*?</section>')
for sec in ('cv', 'web', 'tools', 'contact'):
    cut(rf'\s*<a class="l" href="#{sec}">.*?</a>')
cut(r'  // --- copy ---.*?(?=  setLang\(start\);)')
cut(r'I make animated ads entirely in code, from the script and voice-over to the final MP4\. I also build small AI tools that remove routine work\.',
    'I make short video ads, from the script and voice-over to the final MP4: motion graphics drawn in code, AI footage and edited phone footage.')
cut(r'Animasiyalı reklamları tam kodla hazırlayıram.*?qururam\.',
    'Qısa video reklamlar hazırlayıram, ssenaridən və səsləndirmədən son MP4-ə qədər: kodla motion qrafika, AI kadrlar və telefon çəkilişinin montajı.')
cut(r'AI content &amp; automation · Baku', 'AI video ads &amp; motion graphics')
cut(r'AI kontent və avtomatlaşdırma · Bakı', 'AI video reklam və motion qrafika')
cut(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Short video ads: motion graphics, AI footage and edited reels.">\n<meta name="robots" content="noindex">')
cut(r'(?<=og:description" content=")[^"]*', 'Short video ads: motion graphics, AI footage and edited reels.')
s = s.replace('Hamid<br><span class="ln2">Hasanli</span>', 'Hamid<br><span class="ln2">H.</span>').replace('Hamid Hasanli', 'Hamid H.')
s = s.replace('"media/', '"../media/').replace("'media/", "'../media/")

for bad in ('mailto', '@gmail', '+994', 'tel:', 'github', 'Hasanli', 'id="contact"', 'wa.me', 'linkedin'):
    assert bad.lower() not in s.lower(), bad
(root / 'upwork').mkdir(exist_ok=True)
(root / 'upwork' / 'index.html').write_text(s, encoding='utf-8', newline='\n')
print('upwork/index.html', len(s))
