"""Build the dedicated jinxd.net site or an offline review copy."""
from pathlib import Path
from guides import guides
import hashlib, os, re, shutil, sys

base = Path(__file__).resolve().parent
src = base.parent / 'Public'
out = Path(sys.argv[1]).resolve()
web = '--web' in sys.argv[2:]
out.mkdir(parents=True, exist_ok=True)
shutil.copytree(base / 'assets', out / 'assets', dirs_exist_ok=True)
for name in ['jinxd/logo-nav.svg','podcatcher_icon.png','superghost']:
    shutil.copy(src/'images'/name, out/'assets'/(Path(name).name.replace('superghost','ghost.png')))

versions = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()[:12]
            for p in (out/'assets').iterdir() if p.is_file()}

def page(route, title, body, wide=False):
    file = out/(route+'.html')
    file.parent.mkdir(parents=True,exist_ok=True)
    top = 'thoughts' if route.startswith('thoughts/') else route if route in ['about','contact'] else 'apps'
    nav = ''
    for key, path in [('apps','/apps'), ('thoughts','/thoughts/'), ('contact','/contact')]:
        current = ' aria-current="true"' if key == top else ''
        nav += f'<a href="{path}"{current}>{key.title()}</a>'
    html = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · jinxd</title>
<meta name="theme-color" content="#fcfbf8">
<meta name="fediverse:creator" content="@jinxd@woof.tech">
<link rel="icon" href="/assets/logo-nav.svg">
<link rel="stylesheet" href="/assets/site.css">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header><a href="/" class="brand"><img src="/assets/logo-nav.svg" width="46" height="48" alt="">jinxd</a>
<nav aria-label="Main">{nav}</nav></header>
<main id="main" class="{'home' if wide else 'text'}">{body}</main>
<footer><a href="/about">About</a><a href="/contact">Contact</a>
<a rel="me" href="https://woof.tech/@jinxd">Mastodon</a><a href="https://github.com/jinxd">GitHub</a></footer>
</body></html>'''
    def local(match):
        attr, path = match.groups()
        if web:
            if path.startswith('assets/'):
                path += '?v=' + versions[Path(path).name]
            return f'{attr}="/{path}"'
        if path.startswith('images/'):
            (out/path).parent.mkdir(parents=True,exist_ok=True)
            shutil.copy(src/path,out/path)
        elif not path.startswith('assets/'):
            path += ('index' if not path or path.endswith('/') else '')+'.html'
        return attr+'="'+os.path.relpath(out/path,file.parent)+'"'
    file.write_text(re.sub(r'(src|href)="/([^"]*)"',local,html))

apps = [
 ('containeye','ContainEye','Run SSH commands, check on Docker containers and test your servers from your phone.','tests','The Code tab showing two passing server checks'),
 ('recipes','Recipes','Save a recipe from a photo and turn the ingredients into a shared shopping list.','toast','Toast Hawaii in the Recipes app'),
 ('i-told-you-so','I Told You So','Write down a prediction and what’s at stake. When you find out who was right, share the receipt.','bets','Example predictions and their due dates'),
 ('podcatcher','The Podcatcher','Search a podcast transcript and tap a sentence to hear that part again. In development.','podcatcher_icon.png',''),
 ('ghost','Superghost','Take turns adding a letter. If you finish the word, you lose the round.','ghost.png','')]
gallery = '<div id="apps" class="gallery">'
for i,(slug,name,description,image,alt) in enumerate(apps):
    if i == 3:
        gallery += '</div><div class="more">'
    media = f'<div class="stage {image}"><img src="/assets/{image}.webp" alt="{alt}"></div>' if i<3 else f'<img width="66" height="66" src="/assets/{image}" alt="">'
    gallery += f'''<article><a class="project" href="/{slug}/">{media}<div><h2>{name}</h2><p>{description}</p></div></a></article>'''
gallery += '</div>'
intro = '''<div class="intro"><h1>Hi, I’m jinxd.</h1>
<p>I make apps for iPhone, iPad and Mac.<br>Right now I’m working on <a href="/podcatcher/">The Podcatcher</a>.</p></div>'''
for route in ['index','home','home-mockup','apps']:
    page(route,'Apps', ('<div class="intro"><h1>Apps</h1></div>' if route=='apps' else intro)+gallery,True)

def detail(i,copy,links,extra=''):
    slug,name,desc,image,alt = apps[i]
    actions = ''.join(f'<a href="{url}">{label}</a>' for label,url in links)
    page(slug+'/index',name,f'<a href="/apps">All apps</a><h1>{name}</h1><p class="lead">{desc}</p><div class="actions">{actions}</div>{copy}{extra}')

def extract(route,start,end):
    html=(src/route).read_text()
    return html[html.index(start):html.index(end,html.index(start))]

guides(page)

detail(0,'''<h2>Checking a server</h2><p>Pick a command or URL and tell ContainEye what the result should look like. You can run that check from a widget or a Shortcut. If something fails, open a terminal and check the logs.</p>
<p><a href="/thoughts/containeye-codex-update">How I rebuilt the terminal</a></p>''',
[('Server guide','/containeye/guide'),('App Store','https://apps.apple.com/us/app/containeye-terminal-docker/id6741063706'),('GitHub','https://github.com/jinxd/ContainEye'),('Privacy','/containeye/privacy')],
extract('containeye/index','<div class="subnav">','</div>')+'</div>')

detail(1,'''<h2>Tomato pasta for two</h2><p>Here’s an example. Check things off as you shop.</p>''' +
''.join(f'<label><input type="checkbox"> {line}</label>' for line in ['250 g spaghetti','2 cans of tomatoes','Garlic','Fresh basil','Parmesan'])+
'''<p>Cook the pasta. Soften the garlic in olive oil, add the tomatoes and simmer. Toss with the pasta and finish with basil and Parmesan.</p>''',
[('Recipes guide','/recipes/guide'),('App Store','https://apps.apple.com/de/app/the-recipes-app/id6745904570'),('Web app','https://recipes.jinxd.net'),('Privacy','/recipes/privacy'),('Terms','/recipes/terms')])

detail(2,'''<p>The original App Store link may be unavailable.</p><h2>A bet, for example</h2>
<p>“We’ll make the last train.”</p><p>One pizza says we won’t.</p>
<details><summary>Settle the bet</summary><p>We made it with a minute to spare. I owe you a pizza.</p></details>''',
[('Prediction guide','/i-told-you-so/guide'),('App Store listing','https://apps.apple.com/app/id6763559466'),('Privacy','/i-told-you-so/privacy'),('Support','/contact')])
detail(3,'''<h2>Listening across devices</h2>
<p>I’m building this for iPhone, iPad, Mac and Apple Watch. Your queue and listening position sync through iCloud. You can also skip particular chapters, like the intro to a show you listen to every week.</p>
<h2>Playback speed</h2><p>How long does a 60-minute episode take?</p>
<div class="actions" id="rates">''' + ''.join(f'<button aria-pressed="false" value="{n}">{n}×</button>' for n in [1,2,3,5])+'''</div>
<output></output><script>
const speeds = document.querySelectorAll('#rates button');
for (const b of speeds) b.onclick = () => {
    for (const other of speeds) other.setAttribute('aria-pressed', other===b);
    document.querySelector('output').value = 60/b.value + ' minutes';
};
speeds[1].click();
</script>''',[('Ask about the app','/contact')])
detail(4,'''<h2>One round</h2><p>I play S. You add T. I add A. You add R and finish STAR. That gives you a G. Five losses spell GHOST.</p>
<p>Tap a letter to mark a loss.</p><div class="tiles">''' + ''.join(f'<button aria-pressed="false" onclick="this.setAttribute(\'aria-pressed\',this.getAttribute(\'aria-pressed\')!==\'true\')">{letter}</button>' for letter in 'GHOST')+
'''</div><p>I wrote the server in Swift with Vapor. The code is public, though I’m no longer maintaining the game.</p>''',
[('Source on GitHub','https://github.com/jinxd/superghost'),('Privacy','/ghost/privacy'),('Terms','/ghost/tos')])

page('about','About','''<h1>About</h1><p class="lead">I’m jinxd. I write Swift for Apple devices and servers.</p>
<p>If you’re curious how that fits together, you can <a href="/thoughts/containeye-codex-update">read about the terminal in ContainEye</a> or <a href="https://github.com/jinxd/superghost">look through the Superghost code</a>.</p><a href="/apps">All apps</a>''')
mail=re.search(r'mailto:[^"]+', (src/'contact').read_text())[0]
page('contact','Contact',f'''<h1>Contact</h1><p class="lead">You can <a href="{mail}">email me</a> or find me on <a href="https://woof.tech/@jinxd">Mastodon</a>.</p><p>If something broke, tell me which app you were using and what happened just before it stopped working.</p>''')

# Pull articles, docs and legal text from the same revision as the host site.
for folder in ['containeye','thoughts','ghost','i-told-you-so','recipes']:
    for path in sorted((src/folder).iterdir()):
        if path.name=='index' and folder!='thoughts': continue
        route=str(path.relative_to(src))
        body=extract(route,'<main','</main>').split('>',1)[1]
        body=re.sub(r' style="[^"]*"','',body)
        # Match the name displayed by the live jinxd.net host branding script.
        if route=='recipes/privacy':
            body=re.sub(r'<span data-provider-name>[^<]+</span>', 'Jinxd', body)
        if route=='thoughts/index':
            body='<h1>Thoughts</h1>'+body[body.index('<div class="post-list">'):].split('</section>')[0]
            body=body.replace('<h3>','<h2>').replace('</h3>','</h2>').replace('<span class="read-more">Read</span>','')
        elif folder=='thoughts':
            body=body.replace('<h3>','<h2>').replace('</h3>','</h2>')
        title=re.sub('<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',body,re.S)[1])
        page(route,title,body)
for alias,target in [('superghost','ghost/index'),('ghost-privacy','ghost/privacy'),('ghost-tos','ghost/tos'),('containeye-privacy','containeye/privacy')]:
    page(alias,'Redirect',f'<h1>Redirecting</h1><a href="/{target}">Continue</a><script>location.replace(document.querySelector("main a").href+location.search+location.hash)</script>')
for route in ['openapp','joinGameInSuperghostApp']:
    page(route,'Apps',extract(route,'<main','</main>').split('>',1)[1])
