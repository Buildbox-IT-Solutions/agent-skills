#!/usr/bin/env python3
"""
Buildbox Template Instrumenter v1.0
Adds token placeholders to PPTX templates based on spec v2.

Usage:
    python3 instrumentar_templates.py
"""

import zipfile, shutil, copy, os, json, re
from lxml import etree
from pathlib import Path

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

def ptag(name): return f'{{{P}}}{name}'
def atag(name): return f'{{{A}}}{name}'

# ─── Para helpers ────────────────────────────────────────────

def para_text(p):
    return ''.join((t.text or '') for t in p.iter(atag('t')))

def is_branding(p):
    txt = para_text(p)
    return any(b in txt for b in ['Building ', 'Impact,', 'Driven by', ' Purpose', 'bx'])

def clone_para_with_token(ref_para, token_text):
    """Clone a paragraph's formatting, replace all runs with single token run."""
    new_p = copy.deepcopy(ref_para)
    # Remove all runs and breaks
    for child in list(new_p):
        tag = child.tag
        if tag in (atag('r'), atag('br')):
            new_p.remove(child)
    # Find rPr from first run of ref
    ref_rPr = None
    ref_runs = ref_para.findall(atag('r'))
    if ref_runs:
        ref_rPr = ref_runs[0].find(atag('rPr'))
    # Build new run
    run = etree.SubElement(new_p, atag('r'))
    if ref_rPr is not None:
        new_rPr = copy.deepcopy(ref_rPr)
    else:
        new_rPr = etree.Element(atag('rPr'))
    # Always ensure lang="pt-BR" — PowerPoint uses this to resolve theme fonts.
    # Without it, some templates fall back to a non-Poppins system font.
    if not new_rPr.get('lang'):
        new_rPr.set('lang', 'pt-BR')
    run.insert(0, new_rPr)
    t = etree.SubElement(run, atag('t'))
    t.text = token_text
    return new_p

def make_simple_para(token_text):
    """Create a minimal paragraph with a single token text run."""
    p = etree.Element(atag('p'))
    r = etree.SubElement(p, atag('r'))
    t = etree.SubElement(r, atag('t'))
    t.text = token_text
    return p

# ─── Content shape finder ────────────────────────────────────

def find_content_shape(slide_root):
    """
    Find the main content shape: largest non-branding, non-main-title shape.
    Returns (sp_element, txBody_element, paragraphs_list).
    """
    best_sp = None
    best_txBody = None
    best_paras = []
    best_score = -1

    for sp in slide_root.iter(ptag('sp')):
        # Skip title shapes
        nvSpPr = sp.find(ptag('nvSpPr'))
        if nvSpPr is not None:
            nvPr = nvSpPr.find(ptag('nvPr'))
            if nvPr is not None:
                ph = nvPr.find(ptag('ph'))
                if ph is not None and ph.get('type') == 'title':
                    continue

        txBody = sp.find(ptag('txBody'))
        if txBody is None:
            continue

        paras = txBody.findall(atag('p'))
        # Filter out pure-branding shapes
        all_text = ' '.join(para_text(p) for p in paras)
        if is_branding(paras[0]) if paras else False:
            continue
        if any(b in all_text for b in ['Building Impact', 'Driven by Purpose']):
            continue

        # Score: prefer shapes with more text content
        score = sum(len(para_text(p)) for p in paras)
        if score > best_score:
            best_score = score
            best_sp = sp
            best_txBody = txBody
            best_paras = paras

    return best_sp, best_txBody, best_paras

def find_shape_by_text_fragment(slide_root, fragment):
    """Find shape containing specific text fragment."""
    for sp in slide_root.iter(ptag('sp')):
        txBody = sp.find(ptag('txBody'))
        if txBody is None:
            continue
        all_text = ''.join(para_text(p) for p in txBody.findall(atag('p')))
        if fragment in all_text:
            return sp, txBody
    return None, None

# ─── Modification operations ─────────────────────────────────

def make_subtitle_para(token_text, sz='2400'):
    """
    Build a divisor-style subtitle paragraph (no bullet, no highlight, smaller font).
    Matches format of slide 37's subtitle: sz=2400, buNone, no bold, no highlight.
    """
    A_NS = 'http://schemas.openxmlformats.org/drawingml/2006/main'
    def a(name): return f'{{{A_NS}}}{name}'

    p = etree.Element(a('p'))
    pPr = etree.SubElement(p, a('pPr'))
    pPr.set('indent', '0')
    pPr.set('marL', '0')
    pPr.set('marR', '0')
    pPr.set('rtl', '0')
    pPr.set('algn', 'l')
    lnSpc = etree.SubElement(pPr, a('lnSpc'))
    etree.SubElement(lnSpc, a('spcPct')).set('val', '120000')
    spcBef = etree.SubElement(pPr, a('spcBef'))
    etree.SubElement(spcBef, a('spcPts')).set('val', '300')
    spcAft = etree.SubElement(pPr, a('spcAft'))
    etree.SubElement(spcAft, a('spcPts')).set('val', '0')
    etree.SubElement(pPr, a('buNone'))

    r = etree.SubElement(p, a('r'))
    rPr = etree.SubElement(r, a('rPr'))
    rPr.set('lang', 'pt-BR')
    rPr.set('sz', sz)
    fill = etree.SubElement(rPr, a('solidFill'))
    etree.SubElement(fill, a('schemeClr')).set('val', 'lt1')
    etree.SubElement(rPr, a('latin')).set('typeface', 'Poppins')
    etree.SubElement(rPr, a('ea')).set('typeface', 'Poppins')
    etree.SubElement(rPr, a('cs')).set('typeface', 'Poppins')
    t = etree.SubElement(r, a('t'))
    t.text = token_text
    return p


def apply_para_ops(slide_root, ops):
    """
    Apply a list of operations to the content shape of a slide.
    ops:
      ('keep', idx)       — preserve original para at index idx
      ('token', '[TOK]')  — add new bullet-format token paragraph
      ('subtitle', '[T]') — add divisor-style subtitle paragraph (no bullet, smaller)
    """
    sp, txBody, orig_paras = find_content_shape(slide_root)
    if txBody is None:
        print("    WARNING: no content shape found")
        return

    # Find ref para for bullet tokens — skip index 0 (section label, has green highlight).
    # Content paras at index 1+ have the correct bullet style (buChar + no highlight).
    ref_para = None
    for p in orig_paras[1:]:           # skip section label at index 0
        if not is_branding(p):
            ref_para = p
            break
    if ref_para is None:               # fallback: only one para (label)
        ref_para = orig_paras[0] if orig_paras else None

    # Build new paragraph list
    new_paras = []
    for op in ops:
        if op[0] == 'keep':
            idx = op[1]
            if idx < len(orig_paras):
                new_paras.append(copy.deepcopy(orig_paras[idx]))
            else:
                print(f"    WARNING: keep({idx}) out of range (len={len(orig_paras)})")
        elif op[0] == 'token':
            token = op[1]
            if ref_para is not None:
                new_paras.append(clone_para_with_token(ref_para, token))
            else:
                new_paras.append(make_simple_para(token))
        elif op[0] == 'subtitle':
            new_paras.append(make_subtitle_para(op[1]))

    # Remove all existing paragraphs from txBody
    for p in txBody.findall(atag('p')):
        txBody.remove(p)

    # Add new paragraphs + trailing empty
    for p in new_paras:
        txBody.append(p)
    # PPTX convention: end with empty para
    txBody.append(etree.Element(atag('p')))


def rename_text_in_slide(slide_root, old_text, new_text):
    """Replace old_text with new_text in ALL text runs of the slide."""
    for t in slide_root.iter(atag('t')):
        if t.text and old_text in t.text:
            t.text = t.text.replace(old_text, new_text)


def fix_split_token(slide_root, parts, new_token):
    """
    Fix a token split across multiple runs.
    Example: ['[PLANO', ']'] → '[SQUAD_PLANO]'
    """
    for para in slide_root.iter(atag('p')):
        runs = para.findall(atag('r'))
        run_texts = [(r, (r.find(atag('t')).text or '') if r.find(atag('t')) is not None else '') for r in runs]
        combined = ''.join(rt for _, rt in run_texts)

        # Check if all parts exist in combined
        if not all(p in combined for p in parts):
            continue

        # Reconstruct: replace occurrence of parts[0] with new_token, remove rest
        found_first = False
        for r, txt in run_texts:
            if not found_first and parts[0] in txt:
                t_elem = r.find(atag('t'))
                if t_elem is not None:
                    t_elem.text = txt.replace(parts[0], new_token, 1)
                found_first = True
            elif found_first:
                # Remove run if it only contains part of the old token
                t_elem = r.find(atag('t'))
                if t_elem is not None and t_elem.text:
                    for part in parts[1:]:
                        t_elem.text = t_elem.text.replace(part, '', 1)
                    if not t_elem.text.strip():
                        para.remove(r)


def apply_sprint_ops(slide_root):
    """
    Modify slide 34 (Sprint template):
    - Para 0: 'Sprint 1 | [NOME DA SPRINT]' → '[SPRINT_TITULO]'
    - Para 1: 'Objetivo: ' → 'Objetivo: [SPRINT_OBJETIVO]'
    - Para 2: 'Entregas:' → 'Entregas: [SPRINT_ENTREGAS]'
    - Para 4: 'Épicos cobertos:' → 'Épicos cobertos: [SPRINT_EPICOS]'
    """
    # Find the sprint content shape (has 'Sprint 1 | [NOME DA SPRINT]')
    sp, txBody = find_shape_by_text_fragment(slide_root, '[NOME DA SPRINT]')
    if txBody is None:
        sp, txBody = find_shape_by_text_fragment(slide_root, 'Objetivo:')
    if txBody is None:
        print("    WARNING: sprint content shape not found")
        return

    paras = txBody.findall(atag('p'))

    for p in paras:
        txt = para_text(p)
        for t in p.iter(atag('t')):
            if t.text is None:
                continue
            # Para 0: entire title → [SPRINT_TITULO]
            if 'Sprint 1' in t.text and '[NOME DA SPRINT]' in t.text:
                t.text = '[SPRINT_TITULO]'
            elif '[NOME DA SPRINT]' in t.text:
                t.text = '[SPRINT_TITULO]'
            # Para 1: Objetivo
            elif 'Objetivo:' in t.text:
                t.text = 'Objetivo: [SPRINT_OBJETIVO]'
            # Para 2: Entregas
            elif 'Entregas:' in t.text:
                t.text = 'Entregas: [SPRINT_ENTREGAS]'
            # Para 4: Épicos cobertos
            elif 'Épicos cobertos:' in t.text:
                t.text = 'Épicos cobertos: [SPRINT_EPICOS]'


def apply_squad_tecnica_ops(slide_root):
    """
    Modify squad slides (48/49):
    - Shape with '[Descrição do Squad]' → '[SQUAD_DESCRICAO]'
    - Shape with '[Justificativa...]' → '[SQUAD_JUSTIFICATIVA]'
    - Shape with split '[PLANO' + ']' → consolidate to '[SQUAD_PLANO]'
    """
    rename_text_in_slide(slide_root, '[Descrição do Squad]', '[SQUAD_DESCRICAO]')
    rename_text_in_slide(slide_root,
        '[Justificativa explicando o por que foi recomendado o plano de squad]',
        '[SQUAD_JUSTIFICATIVA]')
    # Fix split [PLANO token
    fix_split_token(slide_root, ['[PLANO', ']'], '[SQUAD_PLANO]')
    # Also handle [PLANO ] (with space) variant
    rename_text_in_slide(slide_root, '[PLANO ]', '[SQUAD_PLANO]')
    rename_text_in_slide(slide_root, '[PLANO]', '[SQUAD_PLANO]')


# ─── Per-slide modification map ───────────────────────────────

# ops = list of ('keep', idx) | ('token', '[TOKEN]') | ('sprint',) | ('squad',) | ('rename', old, new)

TECNICA_MODS = {
    4:  [('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]'), ('token', '[BULLET_5]')],
    5:  [('keep', 0), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]'), ('token', '[BULLET_5]')],
    6:  [('keep', 0), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]')],
    7:  [('keep', 0), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]'), ('token', '[BULLET_5]')],
    8:  [('keep', 0), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]'), ('token', '[BULLET_5]')],
    9:  [('keep', 0), ('token', '[COMPROMISSO_CORPO]')],
    11: [('keep', 0), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]'), ('token', '[BULLET_5]')],
    12: [('keep', 0), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]'), ('token', '[BULLET_5]')],
    13: [('keep', 0), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]'), ('token', '[BULLET_5]')],
    15: [('keep', 0), ('keep', 1), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]'), ('token', '[BULLET_5]')],
    16: [('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]'), ('token', '[BULLET_5]'), ('token', '[BULLET_6]'), ('token', '[BULLET_7]'), ('token', '[BULLET_8]')],
    19: [('rename', '[trazer riscos operacionais do projeto]', '[RISCOS_OPERACIONAIS]')],
    # Cap 7 divisor: add subtitle line with sprint/month info
    32: [('keep', 0), ('subtitle', '[CAP7_SUBTITULO]')],
    33: [('keep', 0), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('keep', 4), ('token', '[BULLET_4]'), ('token', '[BULLET_5]')],
    34: [('sprint',)],
    35: [('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]')],
    36: [('keep', 0), ('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]')],
    48: [('squad',)],
    49: [('squad',)],
    55: [('token', '[BULLET_1]'), ('token', '[BULLET_2]'), ('token', '[BULLET_3]'), ('token', '[BULLET_4]')],
    57: [('rename', '[ANO]', '[EXP_ANO]'), ('rename', '[PROJETO ANTERIOR]', '[EXP_PROJETO_ANTERIOR]')],
    59: [('keep', 0), ('keep', 1), ('keep', 2), ('keep', 3),
         ('keep', 4), ('keep', 5), ('keep', 6), ('keep', 7),
         ('keep', 8),
         ('token', '[CONTEXTO_RFP_1]'), ('token', '[CONTEXTO_RFP_2]'), ('token', '[CONTEXTO_RFP_3]')],
    62: [('keep', 0), ('token', '[BULLET_1]'), ('keep', 2), ('token', '[BULLET_2]')],
    63: [('keep', 0), ('token', '[BULLET_1]'), ('keep', 2), ('token', '[BULLET_2]')],
}

COMERCIAL_MODS = {
    # ── Content / GERAR slides ───────────────────────────────────────
    # Slide 29: Contexto — shape has label + empty content → add bullets
    29: [('keep', 0),
         ('token', '[BULLET_1]'), ('token', '[BULLET_2]'),
         ('token', '[BULLET_3]'), ('token', '[BULLET_4]')],

    # Slide 30: Objetivos centrais — same pattern
    30: [('keep', 0),
         ('token', '[BULLET_1]'), ('token', '[BULLET_2]'),
         ('token', '[BULLET_3]'), ('token', '[BULLET_4]')],

    # Slide 31: Potencial de Impacto no Negócio — same pattern
    31: [('keep', 0),
         ('token', '[BULLET_1]'), ('token', '[BULLET_2]'),
         ('token', '[BULLET_3]'), ('token', '[BULLET_4]')],

    # ── Squad cards ─────────────────────────────────────────────────
    # Slide 34: Squad card Value Stream
    34: [('squad',)],

    # Slide 36: Squad card Sustain (conditional)
    36: [('squad',)],

    # ── Investment slides ────────────────────────────────────────────
    # Slide 38: Investimento Value Stream
    # Rename: [PLANO]→[SQUAD_PLANO], [VALOR MENSAL]→[INVESTIMENTO_MENSAL],
    #         [VALOR TOTAL]→[INVESTIMENTO_TOTAL], [X]→[INVESTIMENTO_MESES]
    38: [
        ('rename', '[PLANO]',       '[SQUAD_PLANO]'),
        ('rename', '[VALOR MENSAL]','[INVESTIMENTO_MENSAL]'),
        ('rename', '[VALOR TOTAL]', '[INVESTIMENTO_TOTAL]'),
        ('rename', '[X]',           '[INVESTIMENTO_MESES]'),
    ],

    # Slide 39: Investimento Sustain (conditional) — separate token namespace
    39: [
        ('rename', '[PLANO]',       '[SUSTAIN_PLANO]'),
        ('rename', '[VALOR MENSAL]','[SUSTAIN_MENSAL]'),
        ('rename', '[VALOR TOTAL]', '[SUSTAIN_TOTAL]'),
        ('rename', '[X]',           '[SUSTAIN_MESES]'),
    ],

    # ── Considerações Finais ─────────────────────────────────────────
    # Slide 41: keep "Visão de Parceria" label + generate content + keep
    #           "Próximos Passos" label + generate 3 steps
    41: [
        ('keep', 0),                  # "Visão de Parceria Estratégica"
        ('token', '[BULLET_1]'),      # Vision body (client-specific)
        ('keep', 2),                  # "Próximos Passos"
        ('token', '[BULLET_2]'),      # Step 1
        ('token', '[BULLET_3]'),      # Step 2
        ('token', '[BULLET_4]'),      # Step 3
    ],

    # ── Premissas ────────────────────────────────────────────────────
    # Slide 42: Replace boilerplate with project-specific premises
    42: [
        ('token', '[BULLET_1]'),
        ('token', '[BULLET_2]'),
        ('token', '[BULLET_3]'),
    ],
}

# ─── Get slide order ──────────────────────────────────────────

def get_ordered_slides(pptx_path):
    """Return list of (logical_num, slide_filename) tuples."""
    with zipfile.ZipFile(pptx_path) as z:
        prs_xml = z.read("ppt/presentation.xml")
        prs_root = etree.fromstring(prs_xml)
        rels_xml = z.read("ppt/_rels/presentation.xml.rels")
        rels_root = etree.fromstring(rels_xml)

        rid_map = {}
        for rel in rels_root:
            target = rel.get('Target', '')
            if re.match(r'slides/slide\d+\.xml$', target):
                rid_map[rel.get('Id')] = target

        sldIdLst = prs_root.find(f'.//{{{P}}}sldIdLst')
        ordered = []
        for i, sldId in enumerate(sldIdLst, 1):
            rid = sldId.get(f'{{{R}}}id')
            if rid in rid_map:
                ordered.append((i, 'ppt/' + rid_map[rid]))
    return ordered


# ─── Main instrumentation ─────────────────────────────────────

def instrument_template(src_path, mods, output_path, label):
    print(f"\n{'='*60}")
    print(f"  Instrumenting: {label}")
    print(f"  Source: {src_path}")
    print(f"  Output: {output_path}")
    print(f"{'='*60}")

    ordered = get_ordered_slides(src_path)
    print(f"  Total slides: {len(ordered)}")

    # Work in temp dir
    import tempfile
    tmpdir = Path(tempfile.mkdtemp())
    try:
        # Unpack
        with zipfile.ZipFile(src_path) as z:
            z.extractall(tmpdir)

        modified_count = 0
        for logical_num, slide_path in ordered:
            if logical_num not in mods:
                continue

            ops = mods[logical_num]
            full_path = tmpdir / slide_path
            xml = full_path.read_bytes()
            slide_root = etree.fromstring(xml)

            print(f"\n  Slide {logical_num:02d} ({slide_path}):")

            # Dispatch operations
            para_ops = []
            for op in ops:
                if op[0] == 'sprint':
                    print(f"    → sprint ops")
                    apply_sprint_ops(slide_root)
                elif op[0] == 'squad':
                    print(f"    → squad ops")
                    apply_squad_tecnica_ops(slide_root)
                elif op[0] == 'rename':
                    old, new = op[1], op[2]
                    print(f"    → rename '{old[:40]}' → '{new}'")
                    rename_text_in_slide(slide_root, old, new)
                elif op[0] in ('keep', 'token', 'subtitle'):
                    para_ops.append(op)

            if para_ops:
                print(f"    → para ops: {[(o[0], o[1] if o[0]=='keep' else o[1]) for o in para_ops]}")
                apply_para_ops(slide_root, para_ops)

            # Write back
            full_path.write_bytes(etree.tostring(slide_root, xml_declaration=True, encoding='UTF-8', standalone=True))
            modified_count += 1

        print(f"\n  Modified {modified_count} slides")

        # Repack — write to /tmp first, then copy to final destination
        output_path = Path(output_path)
        import tempfile as _tf
        tmp_out = Path(_tf.mktemp(suffix='.pptx'))
        with zipfile.ZipFile(tmp_out, 'w', zipfile.ZIP_DEFLATED) as zout:
            for fpath in sorted(tmpdir.rglob('*')):
                if fpath.is_file():
                    arcname = fpath.relative_to(tmpdir)
                    zout.write(fpath, arcname)
        # Copy to final destination (handles read-only FUSE mounts)
        shutil.copy2(tmp_out, output_path)
        tmp_out.unlink(missing_ok=True)
        print(f"  ✅ Written: {output_path} ({output_path.stat().st_size // 1024}KB)")

    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


# ─── Commercial template mods ─────────────────────────────────

def build_comercial_mods(pptx_path):
    """
    Inspect commercial template and build mods dict.
    Commercial template has different slide ordering.
    """
    import zipfile
    from lxml import etree

    ordered = get_ordered_slides(pptx_path)
    mods = {}

    with zipfile.ZipFile(pptx_path) as z:
        for logical_num, slide_path in ordered:
            xml = z.read(slide_path)
            root = etree.fromstring(xml)
            _, _, paras = find_content_shape(root)
            texts = [para_text(p) for p in paras]

            # Identify slides by their content
            all_text = ' '.join(texts)

            # Slide with [CLIENTE][PROJETO] = slide 33 (Contexto divisor)
            if '[CLIENTE]' in all_text and '[PROJETO]' in all_text and logical_num < 10:
                pass  # contracapa - handled by engine

            # Squad slides
            if '[Descrição do Squad]' in all_text or '[PLANO' in all_text:
                mods[logical_num] = [('squad',)]

            # Investment slides
            if '[VALOR MENSAL]' in all_text or '[VALOR TOTAL]' in all_text:
                # Rename investment tokens to new standard
                mods[logical_num] = [
                    ('rename', '[VALOR MENSAL]', '[INVESTIMENTO_MENSAL]'),
                    ('rename', '[VALOR TOTAL]', '[INVESTIMENTO_TOTAL]'),
                    ('rename', '[X] meses', '[INVESTIMENTO_MESES]'),
                ]

    return mods


def inspect_comercial_slides(pptx_path):
    """Print all non-trivial slide content to understand structure."""
    ordered = get_ordered_slides(pptx_path)
    print("\n=== COMMERCIAL TEMPLATE INSPECTION ===")
    with zipfile.ZipFile(pptx_path) as z:
        for logical_num, slide_path in ordered:
            xml = z.read(slide_path)
            root = etree.fromstring(xml)
            sp, txBody, paras = find_content_shape(root)
            if not paras:
                continue
            texts = [para_text(p) for p in paras]
            meaningful = [t for t in texts if t.strip() and not is_branding(etree.Element('p'))]
            if any('[' in t for t in meaningful) or any(len(t) > 20 for t in meaningful):
                print(f"  Slide {logical_num:02d} ({slide_path}):")
                for t in texts[:6]:
                    if t.strip():
                        print(f"    '{t[:80]}'")


# ─── Run ──────────────────────────────────────────────────────

if __name__ == '__main__':
    BASE = Path('/sessions/charming-modest-heisenberg/mnt/propostas')

    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'

    if mode in ('tecnica', 'all'):
        # 1. Instrument Técnica
        instrument_template(
            src_path   = BASE / 'template_proposta_tecnica.pptx',
            mods       = TECNICA_MODS,
            output_path= BASE / 'template_proposta_tecnica_v2.pptx',
            label      = 'Proposta Técnica'
        )

    if mode in ('comercial', 'all'):
        # 2. Instrument Comercial
        instrument_template(
            src_path   = BASE / 'template_proposta_comercial.pptx',
            mods       = COMERCIAL_MODS,
            output_path= BASE / 'template_proposta_comercial_v2.pptx',
            label      = 'Proposta Comercial'
        )

    if mode == 'inspect':
        inspect_comercial_slides(BASE / 'template_proposta_comercial.pptx')
