# UI consistency sweep for the decision console: icon plan, gaps, shared edges, grouping, contrast.
"""sweep_ui.py - measure a live page against the console's style rules.

The pre-ask sweep (references/uiux-tree.md) says: before a round is shown, and
again after feedback is applied, the page the user will see is checked for the
four design principles (contrast, repetition, alignment, proximity) and for
icon consistency. This script does the measurable part on the rendered page,
so a missing icon, a stray gap or a low-contrast label is found by a
measurement instead of by hope.

Interface:
    python sweep_ui.py --url <http://host:port/path> [--cards]
                       [--eval <js>]... [--viewport WxH]

    --url       page to open (the console started with serve_decision.py).
    --cards     sweep every card of the console stepper, twice: as shown and
                with its first option picked (the picked state changes
                styles). Never presses Submit.
    --eval      JavaScript run before a sweep (repeatable; each one starts a
                new view). Without --cards or --eval the page is swept as is.
    --viewport  default 1280x900.

Rules checked (finding "rule" values):
    icon_size       16px on headings, buttons and links, 12px inside tags.
    icon_gap        8px after a 16px icon, 6px after a 12px icon.
    icon_side       the icon sits left of its text, never after it.
    icon_missing    a kind that must carry an icon has none (headings, status
                    tags, actions).
    icon_unexpected a kind that must stay icon-free carries one (numbers, ids,
                    option titles).
    text_glyph      an arrow, tick, cross or bullet character stands in for an
                    icon (svg only).
    same_kind_style two items of one kind differ in size, weight, radius,
                    padding or spacing.
    edge_align      items stacked in one list or card body do not share a left
                    edge and width (or, in a row, a top edge and height).
    proximity       a heading sits nearer the group before it than the group
                    it heads, or list rows sit wider apart than the groups.
    contrast        text below 4.5:1 (3:1 for large text) on its background.
    block_overlap   two top-level blocks of a card overlap.
    markup_leak     markdown markers (** or a backtick) show as literal text.
    annotation_overlap  a number badge or remark label covers another mark, or
                    another box's frame, or hangs outside its capture.
    h_overflow      the page scrolls sideways.

stdout on success (exit 0 = no findings, 1 = findings), one JSON object:
    {"url": str, "views": N, "stats": {...}, "findings": [{"view": str,
     "rule": str, "selector": str, "detail": str}, ...], "ok": true|false}

Exit codes: 0 = clean; 1 = findings; 2 = argument, dependency or page error
(stderr [ERR] marker line + JSON error object). Needs Playwright with a
Chromium build; stdlib otherwise.
"""

import json
import sys

PLAN = {
    # sizes and gaps of the icon rule
    'sizeMain': 16, 'sizeTag': 12, 'gapMain': 8, 'gapTag': 6,
    'tags': '.chip, .rec, .restag, .savebadge, .protochip, .pastex',
    'exempt': '.qmark',
    # kinds that must carry an icon / must stay icon-free
    'kinds': [
        {'sel': '.exphead, .opshead, .reshead, .aligntitle, .ctype', 'icon': True},
        {'sel': '.kpi', 'icon': True},
        {'sel': '.rec, .restag, .chip, .evbadge, .savebadge, .protochip', 'icon': True},
        {'sel': '.nextbtn, .openlink, .pastezone, .cnav', 'icon': True},
        {'sel': '.qid, .pcount, .prob, .otitle > b', 'icon': False},
    ],
    'controls': ('button, a, .chip, .rec, .restag, .openlink, .nextbtn, .cnav, '
                 '.pastezone, .pastex, .exphead, .opshead, .reshead, .aligntitle, '
                 '.kpi, .oradio, .bl, .savebadge, .protochip, .evbadge'),
    'glyphExempt': '.k, kbd',
    # user-written bullet text may hold any character; only the bullet marker itself is chrome
    'contentHosts': '.bl',
    'glyphCodes': [0x2197, 0x2713, 0x2714, 0x2039, 0x203A, 0xD7, 0x2022, 0x2192, 0xBB, 0xAB],
    # repetition: kinds whose members must share one structural style
    'sameKind': [
        {'sel': '.exphead, .opshead, .reshead', 'extra': ['marginBottom']},
        {'sel': '.optcard'}, {'sel': '.res'}, {'sel': '.cnav'}, {'sel': '.kpi'},
        {'sel': '.rec'}, {'sel': '.restag'}, {'sel': '.openlink'},
        {'sel': '.nextbtn'}, {'sel': '.chip'},
    ],
    # alignment: containers whose children must share edges
    'stacks': ['.olist', '.reslist', '.kpirow', '.cbar', '.cbody'],
    # proximity: headings and the lists they head
    'headings': '.exphead, .opshead, .reshead',
    'lists': '.olist, .reslist',
    'container': '.cbody',
    'overlapBlocks': '.qcard.active > .chead, .qcard.active > .cbody > *',
}

SWEEP_JS = r"""
(plan) => {
  const findings = [];
  const stats = {icons: 0, controls: 0, kinds: 0, kindsBySel: {}, sameKind: 0, stacks: 0,
                 headings: 0, text: 0, textSkipped: 0, blocks: 0, marks: 0, leaks: 0};
  const px = v => parseFloat(v) || 0;
  const near = (a, b, t) => Math.abs(a - b) <= t;
  const vis = el => {
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none';
  };
  const q = sel => Array.from(document.querySelectorAll(sel)).filter(vis);
  const desc = el => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    const c = Array.from(el.classList).slice(0, 3);
    if (c.length) s += '.' + c.join('.');
    const t = (el.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 24);
    return t ? s + ' "' + t + '"' : s;
  };
  const add = (rule, el, detail) => findings.push({rule: rule, selector: desc(el), detail: detail});

  // ---- icons: size, gap, side
  for (const s of q('svg.ic')) {
    if (s.closest(plan.exempt)) continue;
    stats.icons++;
    const r = s.getBoundingClientRect(), host = s.parentElement;
    const tag = !!s.closest(plan.tags);
    const want = tag ? plan.sizeTag : plan.sizeMain, wantGap = tag ? plan.gapTag : plan.gapMain;
    if (!near(r.width, want, 0.6) || !near(r.height, want, 0.6)) {
      add('icon_size', s, 'icon is ' + r.width.toFixed(1) + 'x' + r.height.toFixed(1) + 'px; the rule wants ' + want + 'px here');
    }
    const rects = [];
    for (const n of host.childNodes) {
      if (n === s) continue;
      if (n.nodeType === 3) {
        if (!n.textContent.trim()) continue;
        const rg = document.createRange(); rg.selectNodeContents(n);
        const rr = rg.getBoundingClientRect();
        if (rr.width > 0) rects.push(rr);
      } else if (n.nodeType === 1 && vis(n)) rects.push(n.getBoundingClientRect());
    }
    const cy = r.top + r.height / 2;
    const row = rects.filter(k => k.top - 1 <= cy && k.bottom + 1 >= cy);
    if (!row.length) continue;
    const right = row.filter(k => k.left >= r.right - 0.5).sort((a, b) => a.left - b.left)[0];
    if (!right) { add('icon_side', s, 'the icon comes after its text; icons lead'); continue; }
    const gap = right.left - r.right;
    if (!near(gap, wantGap, 0.6)) add('icon_gap', s, 'gap to the text is ' + gap.toFixed(1) + 'px; the rule wants ' + wantGap + 'px');
  }

  // ---- text glyphs standing in for icons
  const G = new Set(plan.glyphCodes);
  const hasGlyph = t => { for (const ch of t) if (G.has(ch.codePointAt(0))) return true; return false; };
  for (const el of q(plan.controls)) {
    if (el.closest(plan.glyphExempt)) continue;
    stats.controls++;
    if (!el.matches(plan.contentHosts) && hasGlyph(el.textContent || '')) add('text_glyph', el, 'a text character stands in for an icon; use an svg icon');
    for (const ps of ['::before', '::after']) {
      const c = getComputedStyle(el, ps).content;
      if (c && c !== 'none' && c !== 'normal' && c !== '""' && c !== "''") add('text_glyph', el, ps + ' carries text content ' + c + '; use an svg icon');
    }
  }

  // ---- icon presence by kind
  for (const k of plan.kinds) {
    for (const el of q(k.sel)) {
      stats.kinds++;
      stats.kindsBySel[k.sel] = (stats.kindsBySel[k.sel] || 0) + 1;
      const has = !!el.querySelector('svg');
      if (k.icon && !has) add('icon_missing', el, 'this kind carries an icon and this one has none');
      if (!k.icon && has) add('icon_unexpected', el, 'this kind stays icon-free and this one carries an icon');
    }
  }

  // ---- repetition: one structural style per kind
  const sigOf = (el, extra) => {
    const cs = getComputedStyle(el);
    const base = [cs.fontSize, cs.fontWeight, cs.borderTopLeftRadius, cs.paddingTop, cs.paddingRight,
                  cs.paddingBottom, cs.paddingLeft, cs.borderTopWidth, cs.columnGap];
    for (const e of (extra || [])) base.push(cs[e]);
    return base.join(' | ');
  };
  for (const k of plan.sameKind) {
    const els = q(k.sel);
    if (els.length < 2) continue;
    stats.sameKind++;
    const m = new Map();
    for (const el of els) { const s = sigOf(el, k.extra); if (!m.has(s)) m.set(s, []); m.get(s).push(el); }
    if (m.size > 1) {
      const groups = Array.from(m.values()).sort((a, b) => a.length - b.length);
      add('same_kind_style', groups[0][0], k.sel + ': ' + m.size + ' different styles among ' + els.length + ' items (e.g. ' + Array.from(m.keys())[0] + '  vs  ' + Array.from(m.keys())[1] + ')');
    }
  }

  // ---- alignment: shared edges in stacks and rows
  for (const sel of plan.stacks) {
    for (const parent of q(sel)) {
      let kids = Array.from(parent.children).filter(vis);
      if (sel === plan.container) kids = kids.filter(k => /^(block|flex|grid)$/.test(getComputedStyle(k).display));
      if (kids.length < 2) continue;
      stats.stacks++;
      const rs = kids.map(k => k.getBoundingClientRect());
      const vertical = rs.every((r, i) => i === 0 || r.top >= rs[i - 1].bottom - 1);
      if (vertical) {
        rs.forEach((r, i) => {
          if (!near(r.left, rs[0].left, 1)) add('edge_align', kids[i], 'left edge ' + r.left.toFixed(1) + ' vs ' + rs[0].left.toFixed(1) + ' in ' + sel);
          if (!near(r.width, rs[0].width, 1)) add('edge_align', kids[i], 'width ' + r.width.toFixed(1) + ' vs ' + rs[0].width.toFixed(1) + ' in ' + sel);
        });
      } else {
        rs.forEach((r, i) => {
          if (!near(r.top, rs[0].top, 1)) add('edge_align', kids[i], 'top edge ' + r.top.toFixed(1) + ' vs ' + rs[0].top.toFixed(1) + ' in ' + sel);
          if (!near(r.height, rs[0].height, 1)) add('edge_align', kids[i], 'height ' + r.height.toFixed(1) + ' vs ' + rs[0].height.toFixed(1) + ' in ' + sel);
        });
      }
    }
  }

  // ---- proximity: a heading belongs to what follows it
  for (const head of q(plan.headings)) {
    stats.headings++;
    const hr = head.getBoundingClientRect();
    let next = head.nextElementSibling;
    while (next && !vis(next)) next = next.nextElementSibling;
    let node = head;
    while (!node.previousElementSibling && node.parentElement && !node.parentElement.matches(plan.container)) node = node.parentElement;
    let prev = node.previousElementSibling;
    while (prev && !vis(prev)) prev = prev.previousElementSibling;
    if (!next || !prev) continue;
    const after = next.getBoundingClientRect().top - hr.bottom;
    const before = hr.top - prev.getBoundingClientRect().bottom;
    if (!(after + 1 < before)) add('proximity', head, 'gap to its own content is ' + after.toFixed(1) + 'px but ' + before.toFixed(1) + 'px to the group before: the heading must sit nearer what it heads');
    if (next.matches(plan.lists)) {
      const rows = Array.from(next.children).filter(vis);
      if (rows.length > 1) {
        const itemGap = rows[1].getBoundingClientRect().top - rows[0].getBoundingClientRect().bottom;
        if (!(itemGap < before)) add('proximity', next, 'rows sit ' + itemGap.toFixed(1) + 'px apart but groups only ' + before.toFixed(1) + 'px: rows in a group must sit nearer each other than groups do');
      }
    }
  }

  // ---- contrast
  const parse = c => {
    const m = /^(?:rgba?)\(([^)]+)\)/.exec(c);
    if (!m) return null;
    const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat);
    if (p.length < 3 || p.some(isNaN)) return null;
    return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1};
  };
  const lum = c => {
    const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
  };
  // Every colour the text may sit on: gradients contribute each of their stops (worst case wins).
  const bgOf = el => {
    const chain = [];
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) chain.push(n);
    let cands = [{r: 255, g: 255, b: 255}];
    const over = (top, base) => ({r: top.r * top.a + base.r * (1 - top.a), g: top.g * top.a + base.g * (1 - top.a), b: top.b * top.a + base.b * (1 - top.a)});
    for (let i = chain.length - 1; i >= 0; i--) {
      const cs = getComputedStyle(chain[i]);
      const layers = [];
      const solid = parse(cs.backgroundColor);
      if (solid && solid.a > 0) layers.push([solid]);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') {
        const stops = (cs.backgroundImage.match(/rgba?\([^)]*\)/g) || []).map(parse).filter(Boolean);
        if (!stops.length) return null;
        layers.push(stops);
      }
      for (const layer of layers) {
        const next = [];
        for (const base of cands) for (const top of layer) next.push(over(top, base));
        cands = next;
      }
    }
    return cands;
  };
  const faded = el => { for (let n = el; n && n.nodeType === 1; n = n.parentElement) { if (parseFloat(getComputedStyle(n).opacity) < 0.99) return true; } return false; };
  for (const el of q('body *')) {
    if (!Array.from(el.childNodes).some(n => n.nodeType === 3 && n.textContent.trim())) continue;
    if (el.closest('svg, script, style, [disabled], .shotbox, .shotwrap, .k, kbd') || el.matches(':disabled')) continue;
    if (faded(el)) { stats.textSkipped++; continue; }
    const cs = getComputedStyle(el), fg = parse(cs.color), bgs = bgOf(el);
    if (!fg || !bgs) { stats.textSkipped++; continue; }
    stats.text++;
    let worst = null;
    for (const bg of bgs) {
      const a = fg.a, mix = {r: fg.r * a + bg.r * (1 - a), g: fg.g * a + bg.g * (1 - a), b: fg.b * a + bg.b * (1 - a)};
      const l1 = lum(mix), l2 = lum(bg), ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
      if (!worst || ratio < worst.ratio) worst = {ratio: ratio, bg: bg};
    }
    const size = px(cs.fontSize), bold = parseInt(cs.fontWeight, 10) >= 700;
    const need = (size >= 24 || (size >= 18.66 && bold)) ? 3 : 4.5;
    if (worst.ratio < need) add('contrast', el, 'contrast ' + worst.ratio.toFixed(2) + ':1 is below ' + need + ':1 (' + cs.color + ' on rgb(' + Math.round(worst.bg.r) + ',' + Math.round(worst.bg.g) + ',' + Math.round(worst.bg.b) + '))');
  }

  // ---- top-level blocks of the card must not overlap; the page must not scroll sideways
  const blocks = q(plan.overlapBlocks);
  stats.blocks = blocks.length;
  for (let i = 0; i < blocks.length; i++) {
    for (let j = i + 1; j < blocks.length; j++) {
      const a = blocks[i].getBoundingClientRect(), b = blocks[j].getBoundingClientRect();
      const w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (w > 2 && h > 2) add('block_overlap', blocks[j], 'overlaps ' + desc(blocks[i]) + ' by ' + w.toFixed(0) + 'x' + h.toFixed(0) + 'px');
    }
  }
  // ---- markup leak: markdown markers must never show as literal text
  for (const el of q('body *')) {
    if (el.closest('textarea, input, code, pre, script, style, svg, .k, kbd')) continue;
    for (const n of el.childNodes) {
      if (n.nodeType !== 3) continue;
      stats.leaks++;
      const m = /\*\*|`[^`]+`/.exec(n.textContent);
      if (m) add('markup_leak', el, 'literal markdown marker ' + JSON.stringify(m[0]) + ' is visible in the text: ' + JSON.stringify(n.textContent.trim().slice(0, 40)));
    }
  }

  // ---- annotation marks (number badges, remark labels) must not cover each other or hang off the capture
  for (const wrap of q('.shotwrap')) {
    const img = wrap.querySelector('img');
    if (!img || !vis(img)) continue;
    const ir = img.getBoundingClientRect();
    const boxes = Array.from(wrap.querySelectorAll('.shotbox')).filter(vis);
    const pieces = [];
    for (const box of boxes) {
      for (const part of box.querySelectorAll('.shotnum, .shotlabel')) {
        if (vis(part)) pieces.push({el: part, r: part.getBoundingClientRect(), box: box});
      }
    }
    stats.marks += pieces.length;
    const hit = (a, b) => Math.min(a.right, b.right) - Math.max(a.left, b.left) > 1.5 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 1.5;
    for (const a of pieces) {
      if (a.r.left < ir.left - 1 || a.r.right > ir.right + 1 || a.r.top < ir.top - 1 || a.r.bottom > ir.bottom + 1) {
        add('annotation_overlap', a.el, 'the mark hangs outside its capture');
      }
      for (const other of boxes) {
        if (other !== a.box && hit(a.r, other.getBoundingClientRect())) add('annotation_overlap', a.el, 'the mark covers another box on the same capture');
      }
    }
    for (let i = 0; i < pieces.length; i++) {
      for (let j = i + 1; j < pieces.length; j++) {
        if (pieces[i].box !== pieces[j].box && hit(pieces[i].r, pieces[j].r)) add('annotation_overlap', pieces[j].el, 'covers the mark ' + desc(pieces[i].el));
      }
    }
  }
  if (document.documentElement.scrollWidth > window.innerWidth + 1) {
    findings.push({rule: 'h_overflow', selector: 'html', detail: 'page is ' + document.documentElement.scrollWidth + 'px wide in a ' + window.innerWidth + 'px window'});
  }
  return {findings: findings, stats: stats};
}
"""


def _setup_streams():
    """Force UTF-8 on stdout/stderr (Windows consoles default to GBK)."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding='utf-8', errors='replace')
        except (AttributeError, ValueError):
            pass


def _emit_error(error_type, title, detail, suggested_fix):
    """Write an [ERR] marker line + JSON error object to stderr; exit code 2."""
    payload = {
        'ok': False,
        'error': {
            'type': error_type,
            'title': title,
            'detail': detail,
            'suggested_fix': suggested_fix,
        },
    }
    sys.stderr.write('[ERR] %s\n' % title)
    sys.stderr.write(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    return 2


def _parse_args(argv):
    """Return (options, None) or (None, message)."""
    opts = {'url': None, 'cards': False, 'evals': [], 'viewport': (1280, 900)}
    i = 0
    while i < len(argv):
        arg = argv[i]
        name, eq, val = arg.partition('=')
        if name == '--cards' and not eq:
            opts['cards'] = True
            i += 1
            continue
        if name in ('--url', '--eval', '--viewport'):
            if not eq:
                if i + 1 >= len(argv):
                    return None, 'missing value for %s' % name
                val = argv[i + 1]
                i += 1
            if name == '--url':
                opts['url'] = val
            elif name == '--eval':
                opts['evals'].append(val)
            else:
                try:
                    w, h = val.lower().split('x')
                    wi, hi = int(w), int(h)
                    if wi <= 0 or hi <= 0:
                        raise ValueError('viewport must be positive')
                    opts['viewport'] = (wi, hi)
                except ValueError:
                    return None, '--viewport must look like 1280x900'
            i += 1
            continue
        return None, 'unknown argument: %s' % arg
    if not opts['url']:
        return None, 'missing required argument --url <http://host:port/path>'
    from urllib.parse import urlparse
    parsed_url = urlparse(opts['url'])
    if parsed_url.scheme not in ('http', 'https') or not parsed_url.netloc:
        return None, '--url must be a valid http(s) address with a host'
    return opts, None


def _sweep(page, label, findings, totals):
    result = page.evaluate(SWEEP_JS, PLAN)
    for f in result['findings']:
        f['view'] = label
        findings.append(f)
    for key, value in result['stats'].items():
        if isinstance(value, dict):
            bucket = totals.setdefault(key, {})
            for sub, n in value.items():
                bucket[sub] = bucket.get(sub, 0) + n
        else:
            totals[key] = totals.get(key, 0) + value


def main(argv):
    _setup_streams()
    opts, message = _parse_args(argv)
    if message:
        return _emit_error('args', 'bad arguments', message,
                           'run: python sweep_ui.py --url <http://host:port/path> [--cards]')
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return _emit_error('dependency', 'Playwright is not installed',
                           'sweep_ui.py drives a headless Chromium through Playwright',
                           'install Playwright and its Chromium build, then run again')
    findings, totals = [], {}
    views = 0
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            page = browser.new_context(
                viewport={'width': opts['viewport'][0], 'height': opts['viewport'][1]}).new_page()
            page_errors = []
            page.on('pageerror', lambda exc: page_errors.append(str(exc)))
            page.goto(opts['url'])
            page.wait_for_load_state('networkidle')
            page.wait_for_timeout(500)
            if opts['cards']:
                count = page.evaluate("document.querySelectorAll('.qcard').length")
                for idx in range(count):
                    page.evaluate('show(%d)' % idx)
                    page.wait_for_timeout(500)
                    _sweep(page, 'card %d' % idx, findings, totals)
                    views += 1
                    # the picked state restyles the option (never Submit)
                    page.evaluate('suppressAdvanceOnce = true')
                    page.click('.qcard.active .opt .oradio >> nth=0')
                    page.wait_for_timeout(600)
                    _sweep(page, 'card %d, first option picked' % idx, findings, totals)
                    views += 1
            for n, js in enumerate(opts['evals']):
                page.evaluate(js)
                page.wait_for_timeout(500)
                _sweep(page, 'eval %d' % n, findings, totals)
                views += 1
            if not opts['cards'] and not opts['evals']:
                _sweep(page, 'page', findings, totals)
                views += 1
            browser.close()
    except Exception as exc:  # page unreachable, browser missing, script error
        return _emit_error('page', 'sweep could not run', str(exc)[:600],
                           'check the url answers and the Chromium build is installed')
    for err in page_errors:
        findings.append({'view': 'page', 'rule': 'page_error', 'selector': 'window', 'detail': err[:300]})
    report = {'url': opts['url'], 'views': views, 'stats': totals,
              'findings': findings, 'ok': not findings}
    sys.stdout.write(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    return 0 if not findings else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
