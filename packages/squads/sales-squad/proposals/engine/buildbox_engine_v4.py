#!/usr/bin/env python3
"""
buildbox_engine_v4.py — Motor XML-Based de Geração de Propostas Buildbox v4
============================================================================
Diferenças em relação ao v3:
  - Usa templates instrumentados _v2 (tokens já embutidos no XML)
  - Usa specs _v2 (token = chave JSON — não há separação chave/token)
  - process_slide_content: token=key, substituição direta sem "bullets" array
  - Sprint: content JSON usa {"sprints": [{"[SPRINT_TITULO]": "...", ...}]}
  - Nenhuma conversão de lista para [BULLET_N] — o JSON já usa os tokens certos

Uso:
    python3 buildbox_engine_v4.py --tipo tecnica  --content content_cliente.json --output proposta_tecnica_cliente.pptx
    python3 buildbox_engine_v4.py --tipo comercial --content content_cliente.json --output proposta_comercial_cliente.pptx
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from datetime import datetime


# ─────────────────────────────────────────────
# Paths — resolvidos relativos ao plugin dir (engine/ → plugin root)
# ─────────────────────────────────────────────
_ENGINE_DIR  = Path(__file__).parent.resolve()
_PLUGIN_DIR  = _ENGINE_DIR.parent  # raiz do plugin

BASE_DIR     = _PLUGIN_DIR  # compatibilidade

def _templates_dir() -> Path:
    d = _PLUGIN_DIR / "templates"
    return d if d.exists() else _ENGINE_DIR

def _specs_dir() -> Path:
    d = _PLUGIN_DIR / "specs"
    return d if d.exists() else _ENGINE_DIR

SKILLS_SCRIPTS = Path("/sessions/charming-modest-heisenberg/mnt/.skills/skills/pptx/scripts")
UNPACK_PY      = SKILLS_SCRIPTS / "office" / "unpack.py"
PACK_PY        = SKILLS_SCRIPTS / "office" / "pack.py"
ADD_SLIDE_PY   = SKILLS_SCRIPTS / "add_slide.py"
CLEAN_PY       = SKILLS_SCRIPTS / "clean.py"


# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────

def load_json(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def run_script(script: Path, *args, check=True):
    result = subprocess.run(
        [sys.executable, str(script)] + list(args),
        capture_output=True, text=True
    )
    if check and result.returncode != 0:
        print(f"ERROR running {script.name}:", file=sys.stderr)
        print(result.stderr[:2000], file=sys.stderr)
        sys.exit(1)
    return result


def xml_escape(text: str) -> str:
    return (text
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;"))


def replace_in_xml(xml_content: str, replacements: dict) -> str:
    """
    Replace token strings in XML content.
    Handles tokens that may be XML-escaped or split across XML tags.
    Tokens must appear contiguously within a single <a:t> element.
    """
    for token, value in replacements.items():
        if not isinstance(value, str):
            value = str(value)
        escaped_value = xml_escape(value)
        # 1. Direct replacement (token as-is)
        xml_content = xml_content.replace(token, escaped_value)
        # 2. XML-escaped token variant (e.g. &#91; for [)
        escaped_token = xml_escape(token)
        if escaped_token != token:
            xml_content = xml_content.replace(escaped_token, escaped_value)
    return xml_content


def build_briefing_tokens(briefing: dict) -> dict:
    """
    Build global replacement map from briefing values.
    These are applied to EVERY non-FIXO slide.
    """
    now = datetime.now()
    meses_pt = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
                 "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
    data_extenso = f"{now.day} de {meses_pt[now.month-1]} de {now.year}"

    cliente  = briefing.get("CLIENTE", "")
    projeto  = briefing.get("PROJETO", "")
    ano      = briefing.get("ANO", str(now.year))
    data_prop = briefing.get("DATA_PROPOSTA", data_extenso)

    return {
        "[CLIENTE]":              cliente,
        "[PROJETO]":              projeto,
        "[ANO]":                  ano,
        "[DATA_PROPOSTA]":        data_prop,
        "[Data atual por extenso]": data_prop,
    }


def process_slide_content(slide_xml: str, slide_data: dict) -> str:
    """
    v4: slide_data keys ARE the tokens → direct substitution.
    Reserved keys (non-token): 'sprints' (handled separately).
    """
    if not slide_data:
        return slide_xml

    replacements = {}
    for key, value in slide_data.items():
        if key == "sprints":
            continue  # handled by duplicavel logic
        if isinstance(value, (str, int, float)):
            replacements[key] = str(value)
        # (lists are not expected in v4 format; skip silently)

    return replace_in_xml(slide_xml, replacements)


# ─────────────────────────────────────────────
# Conditional evaluation (same logic as v3)
# ─────────────────────────────────────────────

def eval_conditional(cond: dict, briefing: dict, titulo: str = "") -> bool:
    """Evaluate whether a CONDICIONAL slide should be included."""
    campo  = cond.get("campo_briefing", "")
    regra  = cond.get("regra", "").lower()
    titulo_lower = titulo.lower()

    if "mesmo critério" in regra or "mesmo criterio" in regra:
        if "sustain" in titulo_lower:
            squads_val = briefing.get("SQUADS", briefing.get("SQUAD(S) SUGERIDO(S)", "")).lower()
            return any(p in squads_val for p in ["sustain", "essential", "tuning", "growth"])
        if "experiência" in titulo_lower or "experiencia" in titulo_lower:
            exp_flag = briefing.get("INCLUIR_EXPERIENCIA_PREVIA",
                                    briefing.get("INCLUIR SLIDE EXPERIÊNCIA PRÉVIA", "")).lower()
            if exp_flag in ("sim", "não", "nao", "true", "false"):
                return exp_flag in ("sim", "true")
        if "compromisso" in titulo_lower:
            return briefing.get("INCLUIR_COMPROMISSO", "").lower() == "sim"

    # Key-based lookup with fuzzy fallback
    valor = ""
    if campo in briefing:
        valor = briefing[campo].lower()
    else:
        campo_norm = campo.lower().replace("(s)", "s").replace(" ", "_").strip("_")
        for k, v in briefing.items():
            k_norm = k.lower().replace("(s)", "s").replace(" ", "_").strip("_")
            if k_norm in campo_norm or campo_norm in k_norm:
                valor = v.lower()
                break
        if not valor:
            valor = " ".join(str(v).lower() for v in briefing.values())

    if "sim" in regra:
        if "compromisso" in campo.lower():
            return briefing.get("INCLUIR_COMPROMISSO", "").lower() == "sim"
        return "sim" in valor or valor == "true"

    if "sustain" in regra:
        squads_val = briefing.get("SQUADS", briefing.get("SQUAD(S) SUGERIDO(S)", "")).lower()
        return any(p in squads_val for p in ["sustain", "essential", "tuning", "growth"])

    if ("experiência" in regra or "experiencia" in regra
            or "relacionamento anterior" in regra
            or "relacionamento" in campo.lower()):
        exp_flag = briefing.get("INCLUIR_EXPERIENCIA_PREVIA",
                                 briefing.get("INCLUIR SLIDE EXPERIÊNCIA PRÉVIA", "")).lower()
        if exp_flag in ("sim", "não", "nao", "true", "false"):
            return exp_flag in ("sim", "true")
        rel = briefing.get("RELACIONAMENTO_ANTERIOR", "").lower()
        return "sim" in rel or len(rel) > 3

    if "compromisso" in regra:
        return briefing.get("INCLUIR_COMPROMISSO", "").lower() == "sim"

    return bool(valor and valor not in ("não", "nao", "false", ""))


# ─────────────────────────────────────────────
# Content key lookup
# ─────────────────────────────────────────────

def get_slide_content(num: int, tipo: str, content: dict) -> dict:
    """
    Look up slide content. In v4 content JSON:
      - Técnica slides: key = str(num)           e.g. "4"
      - Comercial slides: key = str(num) + "_comercial"  e.g. "29_comercial"
    Falls back to plain str(num) if tipo-specific key not found.
    """
    slides = content.get("slides", {})
    tipo_key = f"{num}_{tipo}"
    if tipo_key in slides:
        return slides[tipo_key]
    str_num = str(num)
    if str_num in slides:
        return slides[str_num]
    return {}


# ─────────────────────────────────────────────
# Main engine
# ─────────────────────────────────────────────

def run_engine(tipo: str, content_path: Path, output_path: Path):
    print(f"\n{'='*60}")
    print(f"Buildbox Engine v4 — tipo={tipo}")
    print(f"Content: {content_path}")
    print(f"Output:  {output_path}")
    print(f"{'='*60}\n")

    # ── Load inputs ─────────────────────────────────────────────
    template_path = _templates_dir() / f"template_proposta_{tipo}_v2.pptx"
    spec_path     = _specs_dir()     / f"spec_proposta_{tipo}_v2.json"

    if not template_path.exists():
        print(f"ERROR: Template v2 not found: {template_path}", file=sys.stderr)
        sys.exit(1)
    if not spec_path.exists():
        print(f"ERROR: Spec v2 not found: {spec_path}", file=sys.stderr)
        sys.exit(1)

    content     = load_json(content_path)
    spec        = load_json(spec_path)
    slides_spec = spec["slides"]

    briefing        = content.get("briefing", {})
    briefing_tokens = build_briefing_tokens(briefing)

    print(f"Template: {template_path.name}")
    print(f"Spec:     {spec_path.name}  ({len(slides_spec)} slides)")
    print(f"Briefing: CLIENTE={briefing.get('CLIENTE','?')}  "
          f"PROJETO={briefing.get('PROJETO','?')}")

    # ── Step 1: Unpack template ──────────────────────────────────
    work_dir     = Path(tempfile.mkdtemp(prefix=f"bx_v4_{tipo}_"))
    unpacked_dir = work_dir / "unpacked"

    print(f"\n[1/5] Unpacking template → {unpacked_dir.name}/")
    run_script(UNPACK_PY, str(template_path), str(unpacked_dir))
    print(f"  Done — {len(list(unpacked_dir.rglob('*')))} files extracted")

    # ── Step 2: Map presentation slide order ─────────────────────
    prs_path    = unpacked_dir / "ppt" / "presentation.xml"
    prs_content = prs_path.read_text(encoding="utf-8")

    P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
    R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

    sld_id_pattern  = re.compile(r'<p:sldId\s+id="(\d+)"\s+r:id="(rId\w+)"\s*/>')
    orig_sld_ids    = sld_id_pattern.findall(prs_content)

    slides_dir           = unpacked_dir / "ppt" / "slides"
    template_slide_files = sorted(
        [f for f in slides_dir.glob("slide*.xml") if re.match(r"slide\d+\.xml", f.name)],
        key=lambda f: int(re.search(r"(\d+)", f.name).group(1))
    )

    print(f"\n[2/5] Slide mapping — "
          f"spec={len(slides_spec)}  template={len(template_slide_files)}  "
          f"sldIdLst={len(orig_sld_ids)}")

    if len(orig_sld_ids) != len(template_slide_files):
        print("  WARNING: sldIdLst count ≠ slide files count")

    # ── Step 3: Build slide plan ─────────────────────────────────
    print(f"\n[3/5] Building slide plan...")

    slide_plan          = []   # list of (spec_slide, slide_file_path, content_data)
    new_sld_id_elements = []   # sldId elements for sprint-duplicated slides

    for spec_slide in slides_spec:
        num      = spec_slide.get("num", spec_slide.get("numero", 0))
        status   = spec_slide["status"]
        titulo   = spec_slide.get("titulo", "")
        tmpl_idx = num - 1  # 0-based

        if tmpl_idx >= len(template_slide_files):
            print(f"  WARNING: Slide {num} out of template range — skipping")
            continue

        if status == "CONDICIONAL":
            cond    = spec_slide.get("condicao", {})
            include = eval_conditional(cond, briefing, titulo=titulo)
            verb    = "INCLUDE" if include else "SKIP   "
            print(f"  [{num:02d}] CONDICIONAL {verb} — {titulo}")
            if not include:
                continue
            slide_data = get_slide_content(num, tipo, content)
            slide_plan.append((spec_slide, template_slide_files[tmpl_idx], slide_data))

        elif status == "DUPLICAVEL":
            slide_data = get_slide_content(num, tipo, content)
            sprints    = slide_data.get("sprints", []) if isinstance(slide_data, dict) else []

            if not sprints:
                print(f"  [{num:02d}] DUPLICAVEL — no sprints found, keeping template slide")
                slide_plan.append((spec_slide, template_slide_files[tmpl_idx], {}))
            else:
                print(f"  [{num:02d}] DUPLICAVEL — {len(sprints)} sprints → {len(sprints)} slides")
                for i, sprint in enumerate(sprints):
                    if i == 0:
                        slide_plan.append((spec_slide, template_slide_files[tmpl_idx], sprint))
                    else:
                        src_name = template_slide_files[tmpl_idx].name
                        result   = run_script(ADD_SLIDE_PY, str(unpacked_dir), src_name)
                        sld_match = re.search(r'<p:sldId\s+id="(\d+)"\s+r:id="(rId\w+)"\s*/>',
                                              result.stdout)
                        if sld_match:
                            new_sld_id_elements.append((sld_match.group(1), sld_match.group(2)))
                        # Newest slide file = last in sorted list
                        all_slides = sorted(
                            [f for f in slides_dir.glob("slide*.xml")
                             if re.match(r"slide\d+\.xml", f.name)],
                            key=lambda f: int(re.search(r"(\d+)", f.name).group(1))
                        )
                        slide_plan.append((spec_slide, all_slides[-1], sprint))

        else:
            # FIXO, MODIFICAR, GERAR
            slide_data = {} if status == "FIXO" else get_slide_content(num, tipo, content)
            flag = "FIXO  " if status == "FIXO" else status
            print(f"  [{num:02d}] {flag} — {titulo}")
            slide_plan.append((spec_slide, template_slide_files[tmpl_idx], slide_data))

    print(f"\n  Slide plan: {len(slide_plan)} output slides")

    # ── Step 4a: Apply briefing tokens globally (ALL slides, incl. FIXO)
    # FIXO slides may still reference [CLIENTE] in diagrams / escalation flows.
    print(f"\n[4/5] Applying global briefing tokens to ALL slides...")
    all_unique_slide_files = set()
    for _, sf, _ in slide_plan:
        all_unique_slide_files.add(sf)
    for sf in all_unique_slide_files:
        xml_text = sf.read_text(encoding="utf-8")
        xml_text = replace_in_xml(xml_text, briefing_tokens)
        sf.write_text(xml_text, encoding="utf-8")
    print(f"  Applied to {len(all_unique_slide_files)} unique slide files")

    # ── Step 4b: Apply slide-specific content to non-FIXO slides ──
    print(f"       Applying slide-specific content substitutions...")
    applied_count = 0

    for spec_slide, slide_file, slide_data in slide_plan:
        num    = spec_slide.get("num", spec_slide.get("numero", 0))
        status = spec_slide["status"]

        if status == "FIXO":
            continue  # briefing tokens already applied above

        if slide_data:
            xml_text = slide_file.read_text(encoding="utf-8")
            xml_text = process_slide_content(xml_text, slide_data)
            slide_file.write_text(xml_text, encoding="utf-8")
            applied_count += 1

    print(f"       Slide-specific content applied to {applied_count} slides")

    # ── Step 5a: Rebuild sldIdLst ────────────────────────────────
    print(f"\n[5a/5] Rebuilding sldIdLst...")

    # Map template file → original (id, rid)
    slide_file_to_orig = {}
    for i, sf in enumerate(template_slide_files):
        if i < len(orig_sld_ids):
            slide_file_to_orig[sf] = orig_sld_ids[i]

    new_sld_id_list    = []
    new_slide_counter  = 0

    for spec_slide, slide_file, _ in slide_plan:
        if slide_file in slide_file_to_orig:
            oid, orid = slide_file_to_orig[slide_file]
            new_sld_id_list.append(f'<p:sldId id="{oid}" r:id="{orid}"/>')
        else:
            if new_slide_counter < len(new_sld_id_elements):
                nid, nrid = new_sld_id_elements[new_slide_counter]
                new_sld_id_list.append(f'<p:sldId id="{nid}" r:id="{nrid}"/>')
                new_slide_counter += 1
            else:
                print(f"  WARNING: No sldId for new slide {slide_file.name}")

    new_block = "\n    ".join(new_sld_id_list)
    prs_new   = re.sub(
        r'<p:sldIdLst>.*?</p:sldIdLst>',
        f'<p:sldIdLst>\n    {new_block}\n  </p:sldIdLst>',
        prs_content,
        flags=re.DOTALL
    )
    prs_path.write_text(prs_new, encoding="utf-8")
    print(f"  sldIdLst rebuilt — {len(new_sld_id_list)} slides")

    # ── Step 5b: Clean ───────────────────────────────────────────
    print(f"\n[5b/5] Running clean.py...")
    result = run_script(CLEAN_PY, str(unpacked_dir), check=False)
    clean_out = result.stdout.strip()
    print(f"  {clean_out}")

    # ── Step 5c: Pack ────────────────────────────────────────────
    print(f"\n[5c/5] Packing → {output_path.name}")
    run_script(PACK_PY, str(unpacked_dir), str(output_path))

    shutil.rmtree(work_dir, ignore_errors=True)

    if output_path.exists():
        size_mb = output_path.stat().st_size / 1_048_576
        print(f"\n✅  {output_path.name}  ({size_mb:.1f} MB)")
        print(f"    Slides: {len(new_sld_id_list)}")
    else:
        print(f"\n❌ Output not found: {output_path}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Buildbox Engine v4 — XML PPTX generator (token=key architecture)"
    )
    parser.add_argument("--tipo",    choices=["tecnica", "comercial"], required=True)
    parser.add_argument("--content", type=Path, required=True,
                        help="Path to content JSON (absolute or relative to BASE_DIR)")
    parser.add_argument("--output",  type=Path, required=True,
                        help="Output PPTX path")
    args = parser.parse_args()

    content_path = args.content if args.content.is_absolute() else BASE_DIR / args.content
    output_path  = args.output  if args.output.is_absolute()  else BASE_DIR / args.output

    run_engine(args.tipo, content_path, output_path)


if __name__ == "__main__":
    main()
