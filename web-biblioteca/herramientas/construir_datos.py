#!/usr/bin/env python3
"""Convierte las páginas descargadas de bibliotecas.uai.cl en datos para el prototipo.

Uso:
    python3 construir_datos.py CARPETA_CON_HTML salida.json

Cada archivo .html de la carpeta es una página del sitio real (descargada tal cual).
El resultado es un JSON con el contenido de cada página, que index.html muestra
con el diseño nuevo. No se inventa contenido: solo se limpia y reorganiza.
"""
import glob
import html
import json
import os
import re
import sys
from html.parser import HTMLParser

BASE = "https://bibliotecas.uai.cl"
ALLOWED = {"h2", "h3", "h4", "h5", "h6", "p", "ul", "ol", "li", "a", "strong", "b", "em", "i",
           "img", "table", "thead", "tbody", "tr", "th", "td", "br", "blockquote", "figure",
           "figcaption", "iframe", "hr"}
VOID = {"img", "br", "hr", "input"}
SKIP_CONTENT = {"script", "style", "noscript", "svg", "button", "nav"}


def clean_text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def strip_noise(s):
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    return re.sub(r"<(script|style|noscript)\b.*?</\1>", "", s, flags=re.S | re.I)


class Sanitizer(HTMLParser):
    """Deja solo etiquetas de contenido y convierte formularios CF7 en formularios de prototipo."""

    def __init__(self, known_paths):
        super().__init__(convert_charrefs=True)
        self.known = known_paths
        self.out = []
        self.stack = []
        self.skip = 0
        self.form = None  # dict mientras se lee un formulario
        self.label = None
        self.select = None
        self.option = None

    # ---- enlaces ----
    def link(self, href):
        if not href or href.startswith("javascript:"):
            return None, False
        if href.startswith("#"):
            return None, False
        h = href.replace("http://bibliotecas.uai.cl", BASE)
        if h.startswith(BASE):
            p = h[len(BASE):].split("#")[0].split("?")[0] or "/"
            if not p.endswith("/") and "." not in p.rsplit("/", 1)[-1]:
                p += "/"
            if p in self.known:
                return "#" + p, False
        return h, True

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.skip:
            if tag in SKIP_CONTENT:
                self.skip += 1
            return
        if tag in SKIP_CONTENT:
            self.skip = 1
            return
        if tag == "form" and "wpcf7" in (a.get("class") or ""):
            self.form = {"fields": []}
            return
        if self.form is not None:
            self.form_tag(tag, a)
            return
        if tag not in ALLOWED:
            return
        if tag == "b":
            tag = "strong"
        if tag == "i":
            tag = "em"
        if tag == "a":
            href, ext = self.link(a.get("href"))
            if not href:
                self.stack.append("a-skip")
                return
            extra = ' target="_blank" rel="noopener"' if ext else ""
            self.out.append('<a href="%s"%s>' % (html.escape(href, quote=True), extra))
            self.stack.append("a")
            return
        if tag == "img":
            src = a.get("src") or ""
            if not src.startswith("http"):
                return
            self.out.append('<img src="%s" alt="%s" loading="lazy">' % (
                html.escape(src, quote=True), html.escape(a.get("alt") or "", quote=True)))
            return
        if tag == "iframe":
            src = a.get("src") or ""
            if "youtube.com" in src or "youtube-nocookie.com" in src or "vimeo.com" in src:
                self.out.append('<div class="video"><iframe src="%s" loading="lazy" allowfullscreen title="Video"></iframe></div>'
                                % html.escape(src, quote=True))
            self.skip = 1  # ignorar contenido del iframe
            return
        if tag in ("td", "th"):
            span = ""
            if a.get("colspan"):
                span += ' colspan="%s"' % html.escape(a["colspan"])
            if a.get("rowspan"):
                span += ' rowspan="%s"' % html.escape(a["rowspan"])
            self.out.append("<%s%s>" % (tag, span))
            self.stack.append(tag)
            return
        if tag in VOID:
            self.out.append("<%s>" % tag)
            return
        self.out.append("<%s>" % tag)
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if self.skip:
            if tag in SKIP_CONTENT or tag == "iframe":
                self.skip -= 1
            return
        if self.form is not None:
            if tag == "form":
                self.flush_form()
            else:
                self.form_end(tag)
            return
        if tag == "b":
            tag = "strong"
        if tag == "i":
            tag = "em"
        if tag == "a" and self.stack and self.stack[-1] == "a-skip":
            self.stack.pop()
            return
        if tag not in ALLOWED or tag in VOID:
            return
        if tag in self.stack:
            while self.stack:
                t = self.stack.pop()
                if t == "a-skip":
                    continue
                self.out.append("</%s>" % t)
                if t == tag:
                    break

    def handle_data(self, data):
        if self.skip:
            return
        if self.form is not None:
            if self.option is not None:
                self.option += data
            elif self.label is not None:
                self.label += data
            else:
                t = data.strip()
                if t and len(t) > 1:
                    self.form["fields"].append({"type": "text-note", "label": t})
            return
        self.out.append(html.escape(data, quote=False))

    # ---- formularios ----
    def form_tag(self, tag, a):
        if tag == "label":
            self.label = ""
        elif tag == "input":
            t = a.get("type", "text")
            if t in ("hidden", "submit"):
                if t == "submit":
                    self.form["submit"] = a.get("value") or "Enviar"
                return
            self.form["fields"].append({"type": t, "name": a.get("name", ""), "label": (self.label or "").strip(),
                                        "placeholder": a.get("placeholder", ""), "value": a.get("value", "")})
        elif tag == "textarea":
            self.form["fields"].append({"type": "textarea", "name": a.get("name", ""), "label": (self.label or "").strip(),
                                        "placeholder": a.get("placeholder", "")})
        elif tag == "select":
            self.select = {"type": "select", "name": a.get("name", ""), "label": (self.label or "").strip(), "options": []}
        elif tag == "option" and self.select is not None:
            self.option = ""

    def form_end(self, tag):
        if tag == "option" and self.select is not None and self.option is not None:
            o = self.option.strip()
            if o:
                self.select["options"].append(o)
            self.option = None
        elif tag == "select" and self.select is not None:
            self.form["fields"].append(self.select)
            self.select = None
        elif tag == "label":
            lab = (self.label or "").strip()
            # si la etiqueta no quedó asociada a un campo, se asocia al último campo sin etiqueta
            for f in reversed(self.form["fields"]):
                if not f.get("label") and f["type"] != "text-note":
                    f["label"] = lab
                    break
            self.label = None

    def flush_form(self):
        f = self.form
        self.form = None
        fields = []
        seen_radio = {}
        for x in f["fields"]:
            lab = re.sub(r"\s+", " ", x.get("label", "")).strip(" *:")
            if x["type"] in ("radio", "checkbox"):
                key = x["name"]
                if key in seen_radio:
                    seen_radio[key]["options"].append(x.get("value") or lab)
                    continue
                y = {"type": x["type"], "name": key, "label": "", "options": [x.get("value") or lab]}
                seen_radio[key] = y
                fields.append(y)
                continue
            if x["type"] == "text-note":
                if fields and fields[-1]["type"] == "text-note":
                    continue
                fields.append({"type": "text-note", "label": lab})
                continue
            x["label"] = lab
            fields.append(x)
        # una nota justo antes de un campo sin etiqueta se usa como etiqueta
        res = []
        for x in fields:
            if res and res[-1]["type"] == "text-note" and x["type"] != "text-note" and not x.get("label"):
                x["label"] = res.pop()["label"]
            res.append(x)
        self.out.append(render_form(res, f.get("submit", "Enviar")))

    def result(self):
        while self.stack:
            t = self.stack.pop()
            if t != "a-skip":
                self.out.append("</%s>" % t)
        s = "".join(self.out)
        s = re.sub(r"<p>(\s|&nbsp;|\xa0|<br>)*</p>", "", s)
        s = re.sub(r"<(strong|em|li|h\d)>\s*</\1>", "", s)
        s = re.sub(r"(<br>\s*){2,}", "<br>", s)
        s = re.sub(r"\s+", " ", s)
        return s.strip()


def render_form(fields, submit):
    parts = ['<form class="proto-form" data-proto-form>']
    n = 0
    for f in fields:
        n += 1
        fid = "f%d" % n
        lab = html.escape(f.get("label") or "")
        t = f["type"]
        if t == "text-note":
            if lab:
                parts.append('<p class="form-note">%s</p>' % lab)
            continue
        if t in ("radio", "checkbox"):
            opts = "".join('<label class="opt"><input type="%s" name="%s"> <span>%s</span></label>'
                           % (t, fid, html.escape(o)) for o in f["options"] if o)
            parts.append('<fieldset><legend>%s</legend>%s</fieldset>' % (lab or "Opciones", opts))
            continue
        if t == "select":
            opts = "".join("<option>%s</option>" % html.escape(o) for o in f["options"])
            parts.append('<label class="field"><span>%s</span><select>%s</select></label>' % (lab or "Selecciona", opts))
            continue
        if t == "textarea":
            parts.append('<label class="field"><span>%s</span><textarea rows="4" placeholder="%s"></textarea></label>'
                         % (lab or "Mensaje", html.escape(f.get("placeholder", ""))))
            continue
        if t == "file":
            parts.append('<label class="field"><span>%s</span><input type="file"></label>' % (lab or "Archivo"))
            continue
        itype = t if t in ("email", "tel", "date", "number", "url") else "text"
        parts.append('<label class="field"><span>%s</span><input type="%s" placeholder="%s"></label>'
                     % (lab or "Campo", itype, html.escape(f.get("placeholder", ""))))
    parts.append('<button class="btn" type="submit">%s</button></form>' % html.escape(submit or "Enviar"))
    return "".join(parts)


def sanitize(fragment, known):
    p = Sanitizer(known)
    p.feed(fragment)
    p.close()
    return p.result()


def main_fragment(s):
    i = s.find('id="main-content"')
    if i < 0:
        return ""
    i = s.find(">", i) + 1
    j = s.find('id="footer"')
    j = s.rfind("<", 0, j) if j > 0 else len(s)
    return s[i:j]


def bg(s):
    m = re.search(r"background-image:\s*url\(['\"]?([^'\")]+)", s or "")
    return m.group(1) if m else ""


def parse_page(raw, known):
    s = strip_noise(raw)
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    url = canon.group(1) if canon else ""
    path = url[len(BASE):] if url.startswith(BASE) else ""
    intro = re.search(r'<div id="intro"[^>]*>(.*?)</ul>', s, flags=re.S)
    title = ""
    cover = ""
    crumbs = []
    if intro:
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", intro.group(1), flags=re.S)
        title = clean_text(h1.group(1)) if h1 else ""
        head = re.search(r'<div id="intro"[^>]*>', s)
        cover = bg(head.group(0)) if head else ""
        for href, t in re.findall(r'<a class="bread-(?:parent|link)[^"]*" href="([^"]+)"[^>]*>(.*?)</a>', intro.group(1), flags=re.S):
            p = href[len(BASE):] if href.startswith(BASE) else href
            if not p.endswith("/"):
                p += "/"
            if p != "/":
                crumbs.append([clean_text(t), p])
    if not title:
        t = re.search(r"<title>(.*?)</title>", s, flags=re.S)
        title = clean_text(t.group(1)).split(" - ")[0].split(" | ")[0] if t else path
    main = main_fragment(s)
    page = {"t": title, "cover": cover, "crumbs": crumbs}

    if 'id="sidebar"' in main:
        page["type"] = "tabs"
        secs = []
        for m in re.finditer(r'<div id="([^"]+)" class="default-content[^"]*">', main):
            start = m.end()
            nxt = re.search(r'<div id="[^"]+" class="default-content', main[start:])
            chunk = main[start:start + nxt.start()] if nxt else main[start:]
            h2 = re.search(r"<h2[^>]*>(.*?)</h2>", chunk, flags=re.S)
            name = clean_text(h2.group(1)) if h2 else clean_text(m.group(1).replace("_", " "))
            body = chunk[h2.end():] if h2 else chunk
            secs.append({"name": name, "html": sanitize(body, known)})
        page["sections"] = [x for x in secs if x["html"] or x["name"]]
        if not page["sections"]:
            body = re.sub(r'<ul id="sidebar".*?</ul>', "", main, flags=re.S)
            page = {"t": title, "cover": cover, "crumbs": crumbs, "type": "prose", "html": sanitize(body, known)}
    elif "grid-item" in main:
        page["type"] = "index"
        cards = []
        for li in re.findall(r'<li class="grid-item[^"]*">(.*?)</li>', main, flags=re.S):
            a = re.search(r'<a href="([^"]+)"', li)
            h4 = re.search(r"<h4[^>]*>(.*?)</h4>", li, flags=re.S)
            p = re.search(r'<div class="paragraph[^"]*">(.*?)</div>', li, flags=re.S)
            photo = re.search(r'<div class="photo[^"]*"[^>]*>', li)
            href = a.group(1) if a else ""
            link, ext = Sanitizer(known).link(href)
            cards.append({"t": clean_text(h4.group(1)) if h4 else "", "d": clean_text(p.group(1)) if p else "",
                          "href": link or href, "ext": ext, "img": bg(photo.group(0)) if photo else ""})
        page["cards"] = cards
    elif "book-cover" in main:
        page["type"] = "books"
        books = []
        for m in re.finditer(r'<a href="([^"]+)" class="book-cover[^"]*"([^>]*)>(.*?)</a>', main, flags=re.S):
            h6 = re.search(r"<h6[^>]*>(.*?)</h6>", m.group(3), flags=re.S)
            sp = re.search(r"<span[^>]*>(.*?)</span>", m.group(3), flags=re.S)
            books.append({"t": clean_text(h6.group(1)) if h6 else "", "a": clean_text(sp.group(1)) if sp else "",
                          "href": html.unescape(m.group(1)), "img": bg(m.group(2))})
        page["books"] = books
    else:
        page["type"] = "prose"
        page["html"] = sanitize(main, known)
    return path, page, s


def parse_staff(s, known):
    main = main_fragment(s)
    groups = []
    cur = None
    for m in re.finditer(r"<h2[^>]*>(.*?)</h2>|<h4[^>]*>(.*?)</h4>\s*<h6[^>]*>(.*?)</h6>(.*?)</div>", main, flags=re.S):
        if m.group(1) is not None:
            name = clean_text(m.group(1))
            if name.lower().startswith("horario"):
                break
            cur = {"name": name, "people": []}
            groups.append(cur)
        elif cur is not None:
            ps = [clean_text(x) for x in re.findall(r"<p[^>]*>(.*?)</p>", m.group(4), flags=re.S)]
            email = next((x for x in ps if "@" in x), "")
            phone = next((x for x in ps if re.search(r"\+?\d[\d\s]{6,}", x) and "@" not in x), "")
            cur["people"].append({"n": clean_text(m.group(2)), "r": clean_text(m.group(3)), "e": email, "p": phone})
    groups = [g for g in groups if g["people"]]
    k = main.find("Horario")
    hours_html = ""
    if k > 0:
        k = main.rfind("<", 0, k)
        end = main.find("Encuentra tu", k)
        end = main.rfind("<", 0, end) if end > 0 else len(main)
        hours_html = sanitize(main[k:end], known)
    return groups, hours_html


def parse_reco(s):
    main = main_fragment(s)
    cards = []
    for m in re.finditer(r"<h6[^>]*>(.*?)</h6>\s*<span[^>]*>(.*?)</span>.*?Recomendado por</span>(.*?)</p>", main, flags=re.S):
        cards.append({"t": clean_text(m.group(1)), "a": clean_text(m.group(2)), "by": clean_text(m.group(3))})
    details = {}
    for m in re.finditer(r"background-image:url\(([^)]+)\).*?<h2[^>]*>(.*?)</h2>\s*<div[^>]*>(.*?)</div>", main, flags=re.S):
        details.setdefault(clean_text(m.group(2)), {"img": m.group(1), "d": clean_text(m.group(3))})
    out, seen = [], set()
    for c in cards:
        if c["t"] in seen:
            continue
        seen.add(c["t"])
        c.update(details.get(c["t"], {}))
        out.append(c)
    return out


def main():
    src, dst = sys.argv[1], sys.argv[2]
    raws = {}
    for f in sorted(glob.glob(os.path.join(src, "*.html"))):
        raw = open(f, encoding="utf-8", errors="replace").read()
        m = re.search(r'<link rel="canonical" href="([^"]+)"', raw)
        if m and m.group(1).startswith(BASE):
            p = m.group(1)[len(BASE):] or "/"
            if "/page/" in p:
                continue
            raws[p] = raw
    known = set(raws) | {"/"}
    pages = {}
    for p, raw in raws.items():
        if p == "/":
            continue
        path, page, s = parse_page(raw, known)
        if p == "/staff-y-horarios/":
            page["type"] = "staff"
            page["groups"], page["hours"] = parse_staff(s, known)
            page.pop("html", None)
        elif p == "/libros-recomendados/":
            page["type"] = "reco"
            page["items"] = parse_reco(s)
            page.pop("html", None)
        elif p in ("/nuevos-libros/", "/recursos-de-la-biblioteca/libros-por-tematica/"):
            page["type"] = "hub"
            page.pop("html", None)
            page.pop("books", None)
        elif p == "/biblioteca-invita/":
            page["type"] = "events"
            page.pop("html", None)
        pages[p] = page
    json.dump({"pages": pages}, open(dst, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("páginas:", len(pages), "bytes:", os.path.getsize(dst))


if __name__ == "__main__":
    main()
