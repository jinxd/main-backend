"""Build the dedicated jinxd.net site or an offline review copy."""
from pathlib import Path
from guides import guides
from pod import pod
from contain import contain, navigation
import json, hashlib, os, re, shutil, sys

base = Path(__file__).resolve().parent
src = base.parent / 'Public'
out = Path(sys.argv[1]).resolve()
web = '--web' in sys.argv[2:]
out.mkdir(parents=True, exist_ok=True)
shutil.copytree(base / 'assets', out / 'assets', dirs_exist_ok=True)
shutil.copy(src/'images/jinxd/logo-nav.svg',out/'assets/logo-nav.svg')

versions = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()[:12]
            for p in (out/'assets').iterdir() if p.is_file()}

dimensions = json.loads((base/'screens.json').read_text())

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
        attr, path = match.groups()[2:]
        if web:
            if path.startswith('assets/'):
                path += '?v=' + versions[Path(path).name]
            return f'{attr}="/{path}"'
        path, sep, fragment = path.partition('#')
        if path.startswith('images/'):
            (out/path).parent.mkdir(parents=True,exist_ok=True)
            shutil.copy(src/path,out/path)
        elif not path.startswith('assets/'):
            path += ('index' if not path or path.endswith('/') else '')+'.html'
        return attr+'="'+os.path.relpath(out/path,file.parent)+sep+fragment+'"'
    def image(match):
        name, alt = match.groups()[:2]
        width,height = dimensions[name+'.webp']
        def url(key):
            filename = key+'.webp'
            return ('/assets/'+filename+'?v='+versions[filename] if web else
                    os.path.relpath(out/'assets'/filename,file.parent))
        sizes = '(max-width: 700px) 60vw, 240px' if wide else '(max-width: 460px) 88vw, 390px'
        lazy = '' if wide else ' loading="lazy"'
        return (f'<img src="{url(name)}" alt="{alt}" width="{width}" height="{height}"'
                f' srcset="{url(name+"-sm")} 440w, {url(name)} 800w" sizes="{sizes}"'
                f'{lazy} decoding="async">')
    # Match the entire screenshot tag before the generic src/href matcher.
    tags = r'<img src="/assets/([a-z0-9-]+)\.webp" alt="([^"]*)">|(src|href)="/([^"]*)"'
    html = re.sub(tags, lambda m: image(m) if m[1] else local(m), html)
    if title == 'Moved':
        target = re.search(r'<main.*?<a href="([^"]+)"',html,re.S)[1]
        html = html.replace('</head>', f'<noscript><meta http-equiv="refresh" content="0;url={target}"></noscript></head>')
    file.write_text(html)

def redirect(old, dest):
    page(old, 'Moved', f"""<h1>Page moved</h1><a href="{dest}">Continue</a>
<script>
const next = new URL(document.querySelector('main a').href);
next.search = location.search;
if (!next.hash) next.hash = location.hash;
location.replace(next.href);
</script>""")

apps = [
 ('containeye','ContainEye','Run SSH commands, check on Docker containers and test your servers from your phone.','tests','The Code tab showing two passing server checks'),
 ('recipes','Recipes','Save a recipe from a photo and turn the ingredients into a shared shopping list.','toast','Toast Hawaii in the Recipes app'),
 ('i-told-you-so','I Told You So','Retired. A record of predictions and friendly bets.','bets','Example predictions and their due dates'),
 ('podcatcher','The Podcatcher','Search a podcast transcript and tap a sentence to hear that part again.','controls','The Podcatcher player with skip and playback controls'),
 ('ghost','Superghost','Take turns adding a letter. If you finish the word, you lose the round.','ghost.webp','')]
gallery = '<div id="apps" class="gallery">'
for i,(slug,name,description,image,alt) in enumerate([apps[0],apps[1],apps[3],apps[4]]):
    if i == 3:
        gallery += '</div><div class="more">'
    media = f'<div class="stage {image}"><img src="/assets/{image}.webp" alt="{alt}"></div>' if i<3 else f'<img width="66" height="66" src="/assets/{image}" alt="">'
    gallery += f'''<article><a class="project" href="/{slug}/">{media}<div><h2>{name}</h2><p>{description}</p></div></a></article>'''
gallery += '</div><p class="archive">Retired apps · <a href="/i-told-you-so/">I Told You So</a> · <a href="/ear2brain/">ear2brain</a></p>'
intro = '''<div class="intro"><h1>Hi, I’m jinxd.</h1>
<p>I make apps for iPhone, iPad and Mac.<br>Lately I’ve been working on <a href="/podcatcher/">The Podcatcher</a>.</p></div>'''
for route in ['index','home','home-mockup','apps']:
    page(route,'Apps', ('<div class="intro"><h1>Apps</h1></div>' if route=='apps' else intro)+gallery,True)

def detail(i,copy,links,extra=''):
    slug,name,desc,image,alt = apps[i]
    actions = ''.join(f'<a href="{url}">{label}</a>' for label,url in links)
    above = navigation('index') if slug=='containeye' else ''
    screenshots = {
        'containeye':('setup','The first server setup screen in ContainEye','Add a server'),
        'recipes':('add','Choose Photo and New Shopping List on the Add New screen','Import a recipe'),
        'podcatcher':('player','Transcript, Player and Chapters above the playback controls','Explore playback'),
    }
    if slug in screenshots:
        key, description, label = screenshots[slug]
        target = '/containeye/servers-management' if slug=='containeye' else '/'+slug+'/guide'
        copy = f'<figure><img src="/assets/{key}.webp" alt="{description}"><figcaption><a href="{target}">{label}</a></figcaption></figure>'+copy
    above = above or '<a href="/apps">All apps</a>'
    page(slug+'/index',name,above+f'<h1>{name}</h1><p class="lead">{desc}</p><div class="actions">{actions}</div>{copy}{extra}')

def extract(route,start,end):
    html=(src/route).read_text()
    return html[html.index(start):html.index(end,html.index(start))]

mail=re.search(r'mailto:[^"]+', (src/'contact').read_text())[0]
contain(page,redirect,mail)
guides(page)

detail(0,'''<h2>Where to start</h2>
<p><a href="/containeye/servers-management">Connect your first server</a> and check CPU, memory and containers. Open a <a href="/containeye/ssh-terminal">terminal</a> to investigate or <a href="/containeye/files">edit a file over SFTP</a>.</p>
<p>If you keep checking the same thing, <a href="/containeye/automated-tests">save it as a test</a> and run it from a Shortcut or widget.</p>''',
[('App Store','https://apps.apple.com/us/app/containeye-terminal-docker/id6741063706'),('GitHub','https://github.com/jinxd/ContainEye'),('Privacy','/containeye/privacy')])

detail(1,'''<h2>Tomato pasta for two</h2><p>Here’s an example. Check things off as you shop.</p>''' +
''.join(f'<label><input type="checkbox"> {line}</label>' for line in ['250 g spaghetti','2 cans of tomatoes','Garlic','Fresh basil','Parmesan'])+
'''<p>Cook the pasta. Soften the garlic in olive oil, add the tomatoes and simmer. Toss with the pasta and finish with basil and Parmesan.</p>''',
[('Recipes guide','/recipes/guide'),('App Store','https://apps.apple.com/de/app/the-recipes-app/id6745904570'),('Web app','https://recipes.jinxd.net'),('Privacy','/recipes/privacy'),('Terms','/recipes/terms')])

detail(2,'<p>The app is no longer available. The guide is here for anyone who still has it installed.</p>', [('Archived guide','/i-told-you-so/guide'),('Privacy','/i-told-you-so/privacy')])
page('ear2brain/index','ear2brain','<a href="/apps">All apps</a><h1>ear2brain</h1><p class="lead">Retired. This app is no longer available.</p>')
pod(page)
detail(3,'''<h2>Listen in your browser</h2>
<p>Find a show in <a href="https://podcasts.jinxd.net/search">Search</a> or browse <a href="https://podcasts.jinxd.net/shows">Shows</a>. You don’t need an iPhone to try the player.</p>
<h2>On iPhone</h2>
<p><a href="/podcatcher/guide#chapters">Skip intros and inserted ads</a>, <a href="/podcatcher/guide#transcript">search a transcript</a> or <a href="/podcatcher/guide#clips">share a short video clip</a>. You can also <a href="/podcatcher/guide#files">play your own audio files</a>.</p>''',
[('Web player','https://podcasts.jinxd.net/'),('iPhone guide','/podcatcher/guide'),('Test builds','/podcatcher/guide#install')])
detail(4,'''<h2>One round</h2><p>I play S. You add T. I add A. You add R and finish STAR. That gives you a G. Five losses spell GHOST.</p>
<p>Tap a letter to mark a loss.</p><div class="tiles">''' + ''.join(f'<button aria-pressed="false" onclick="this.setAttribute(\'aria-pressed\',this.getAttribute(\'aria-pressed\')!==\'true\')">{letter}</button>' for letter in 'GHOST')+
'''</div><p>I wrote the server in Swift with Vapor. The code is public, though I’m no longer maintaining the game.</p>''',
[('Source on GitHub','https://github.com/jinxd/superghost'),('Privacy','/ghost/privacy'),('Terms','/ghost/tos')])

page('about','About','''<h1>About</h1><p class="lead">I’m jinxd. I write Swift for Apple devices and servers.</p>
<p>If you’re curious how that fits together, you can <a href="/thoughts/containeye-codex-update">read about the terminal in ContainEye</a> or <a href="https://github.com/jinxd/superghost">look through the Superghost code</a>.</p><a href="/apps">All apps</a>''')
page('contact','Contact',f'''<h1>Contact</h1><p class="lead">You can <a href="{mail}">email me</a> or find me on <a href="https://woof.tech/@jinxd">Mastodon</a>.</p><p>If something broke, tell me which app you were using and what happened just before it stopped working.</p>''')

# Pull articles, docs and legal text from the same revision as the host site.
for folder in ['containeye','thoughts','ghost','i-told-you-so','recipes']:
    for path in sorted((src/folder).iterdir()):
        if path.name=='index' and folder!='thoughts': continue
        if folder=='containeye' and path.name!='privacy': continue
        route=str(path.relative_to(src))
        body=extract(route,'<main','</main>').split('>',1)[1]
        body=re.sub(r' style="[^"]*"','',body)
        if route=='containeye/privacy':
            body=navigation('privacy') + re.sub(r'<div class="subnav">.*?</div>', '', body, flags=re.S)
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
    redirect(alias, '/'+target)
for route in ['openapp','joinGameInSuperghostApp']:
    page(route,'Apps',extract(route,'<main','</main>').split('>',1)[1])
