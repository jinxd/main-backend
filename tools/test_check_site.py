"""Tests for check_site; fixtures are temporary directories, nothing is fetched."""
import io, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_site
NAV = '<nav><a href="/">Home</a><a href="/about">About</a><a href="/guide/">Guide</a></nav>'
B, M, N = "index.html: broken ", "index.html: missing fragment ", ": not linked from any <nav>"
class SiteTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.site = Path(self._tmp.name)
        for rel, body in {"index.html": "<h1 id='main'>Home</h1>", "about.html": "<h1 id='team'>About</h1>",
                          "guide/index.html": "<h1 id='start'>Guide</h1>"}.items():
            self.write(rel, f"<html><body>{NAV}{body}</body></html>")
        for rel in ("styles.css", "assets/logo.png", "assets/photo.webp"):
            self.write(rel, "")
    def tearDown(self):
        self._tmp.cleanup()
    def write(self, rel, text):
        p = self.site / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    def errors(self):
        return check_site.validate(self.site, strict_nav=True)
    def page(self, body):
        self.write("index.html", f"<html><body>{NAV}<h1 id='main'>Home</h1>{body}</body></html>")
    def test_valid_site(self):
        self.page('<a href="/">home</a><a href="/about.html#team">team</a><a href="guide/">guide</a>'
                  '<a href="about?x=1#team">q</a><a href="#main">self</a><a href="#cta">same</a><a id="cta"></a>'
                  '<a href="#top">top</a><a href="mailto:a@b.c">mail</a><a href="https://x.y/no#x">ext</a>'
                  '<a href="//cdn.example/x.js">cdn</a><link rel="stylesheet" href="/styles.css">'
                  '<img src="/assets/logo.png" alt="Logo"><img src="assets/photo.webp" alt="" width="640" height="480">'
                  '<img srcset="assets/photo.webp 2x, https://cdn.example/p.webp 3x" alt="P">')
        self.assertEqual(self.errors(), [])
    def test_broken_links(self):
        self.page('<a href="/missing">m</a><a href="nope.html">n</a><img src="assets/none.png" alt="x">'
                  '<a href="/guide/manual#s">d</a><img srcset="assets/a.png 1x, assets/b.png 2x" alt="s"><a href="styles.css">c</a>')
        self.assertEqual(self.errors(), [B + "href '/missing'", B + "href 'nope.html'", B + "src 'assets/none.png'",
                                         B + "href '/guide/manual#s'", B + "srcset 'assets/a.png'", B + "srcset 'assets/b.png'"])
    def test_routes(self):
        self.page('<a href="/guide">g</a><a href="guide/index.html">i</a><a href="/guide/index.html?x=1">q</a>')
        self.assertEqual(self.errors(), [])
        self.write("empty/.keep", "")
        self.page('<a href="/empty/">e</a><a href="/empty">e2</a>')
        self.assertEqual(self.errors(), [B + "href '/empty/'", B + "href '/empty'"])
    def test_fragments(self):
        self.page('<a href="#missing">a</a><a href="#main">b</a><a href="/about.html#nope">c</a>'
                  '<a href="/about#team">d</a><a href="guide/#nope">e</a><a href="/styles.css#x">f</a>')
        self.assertEqual(self.errors(), [M + "'#missing' in href '#missing'", M + "'#nope' in href '/about.html#nope'",
                                         M + "'#nope' in href 'guide/#nope'"])
    def test_ids_and_images(self):
        self.page('<p id="dup"></p><p id="dup"></p><p id="uniq"></p><p id="uniq"></p><img src="assets/logo.png">'
                  '<img src="assets/logo.png" alt=""><img src="assets/photo.webp" alt="P">'
                  '<img src="assets/photo.webp" alt="P" width="10"><img src="assets/photo.webp" alt="P" height="10">'
                  '<img src="assets/photo.webp?x=1" alt="P" width="1" height="1">')
        w = "index.html: WebP image missing width/height: 'assets/photo.webp'"
        self.assertEqual(self.errors(), ["index.html: duplicate id 'dup'", "index.html: duplicate id 'uniq'",
                                         "index.html: image missing alt: 'assets/logo.png'", w, w, w])
    def test_srcset_descriptors(self):
        self.page('<picture><source srcset="/assets/photo.webp 1x, /assets/photo.webp 2x"><img src="assets/logo.png" alt="p"></picture>')
        self.assertEqual(self.errors(), [])
    def test_query_nav(self):
        self.write("secret/index.html", "<html><body><p>s</p></body></html>")
        for rel in ("about.html", "guide/index.html"):
            self.write(rel, "<html><body><p>no nav</p></body></html>")
        self.write("index.html", '<html><body><nav><a href="/secret/?from=home">s</a></nav></body></html>')
        self.assertEqual(self.errors(), ["about.html" + N, "guide/index.html" + N, "index.html" + N])
    def test_orphan(self):
        self.write("orphan.html", "<html><body><a href='/nowhere'>x</a></body></html>")
        self.assertEqual(self.errors(), ["orphan.html: broken href '/nowhere'", "orphan.html" + N])
    def test_nav_and_body_links(self):
        self.write("index.html", "<html><body><nav><a href='/'>H</a><a href='/about'>A</a>"
                   "<a href='/guide/'>G</a><a href='./'>here</a></nav></body></html>")
        self.assertEqual(self.errors(), [])
        for rel in ("index.html", "about.html", "guide/index.html"):
            self.write(rel, '<a href="/">h</a><a href="/guide/">g</a><a href="/about.html">a</a>')
        self.assertEqual(self.errors(), ["about.html" + N, "guide/index.html" + N, "index.html" + N])
    def test_template_and_nested(self):
        self.page('<template><a href="/nope">x</a><img src="x.png"><p id="main"></p></template>'
                  '<template/><a href="/nope2">y</a>')
        self.assertEqual(self.errors(), [B + "href '/nope2'"])
        self.write("guide/index.html", f"<html><body>{NAV}<h1 id='start'>Guide</h1>"
                   "<a href='../about.html#team'>a</a><a href='../assets/logo.png'>l</a>"
                   "<a href='../styles.css'>c</a><a href='#start'>s</a><a href='../../about'>up</a></body></html>")
        self.assertEqual(self.errors(), [B + "href '/nope2'"])
    def test_cli(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(check_site.main([str(self.site)]), 0)
        self.assertTrue(out.getvalue().startswith("OK: "))
        self.page('<a href="/missing">m</a>')
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(check_site.main([str(self.site)]), 1)
        self.assertIn(B + "href '/missing'", out.getvalue())
        with self.assertRaises(SystemExit), redirect_stdout(io.StringIO()):
            check_site.main([str(self.site / "nope")])
if __name__ == "__main__":
    unittest.main()
