#!/usr/bin/env python3
"""
draw_architecture.py v2 — Diagrama de arquitetura com shapes nativos PowerPoint.

Diferenças da v1 (matplotlib/PNG):
  - Gera <p:sp> DrawingML nativos — 100% editáveis no PowerPoint
  - Remove os bullets de texto do slide 15 após inserção (evita duplicidade)
  - Mantém título e subtítulo intactos
  - Sem dependência de matplotlib

Referência visual: camadas horizontais empilhadas, label bold à esquerda,
detalhe à direita. Paleta Buildbox: verde #00FF9E (camada topo),
roxo #7C3AED (segunda), escuro #1A1A1A com bordas variadas.

Uso standalone:
    python3 engine/draw_architecture.py \\
        --pptx proposta_tecnica_CLIENTE.pptx \\
        --content content_CLIENTE_v4.json

Integração com o workflow (chamada após o engine):
    from draw_architecture import inject_architecture_shapes
    inject_architecture_shapes(pptx_path, content_dict, slide_num=15)
"""

import argparse
import json
import re
import shutil
import tempfile
import zipfile
from pathlib import Path


# ── Buildbox brand color scheme por camada (0-based, cicla se > 5 camadas) ────
# Inspirado na referência visual: Image 2 (camadas empilhadas)
_LAYER_SCHEMES = [
    # Camada 0 — topo: verde Buildbox, texto escuro
    {
        'fill':    '00FF9E',
        'label':   '0A0A0A',
        'detail':  '0A0A0A',
        'border':  None,
        'bw':      0,
    },
    # Camada 1 — roxo Buildbox, texto branco
    {
        'fill':    '7C3AED',
        'label':   'FFFFFF',
        'detail':  'E0D4F7',
        'border':  None,
        'bw':      0,
    },
    # Camada 2 — escuro com borda roxa
    {
        'fill':    '1A1A1A',
        'label':   'FFFFFF',
        'detail':  'AAAAAA',
        'border':  '7C3AED',
        'bw':      19050,   # ~1.5 pt
    },
    # Camada 3 — escuro com borda sutil
    {
        'fill':    '1A1A1A',
        'label':   'FFFFFF',
        'detail':  '888888',
        'border':  '3A3A3A',
        'bw':      12700,   # ~1 pt
    },
    # Camada 4+ — igual à camada 3
    {
        'fill':    '1A1A1A',
        'label':   'FFFFFF',
        'detail':  '888888',
        'border':  '3A3A3A',
        'bw':      12700,
    },
]

# EMU constants — slide 16:9 padrão (Widescreen)
_SLIDE_W = 12192000
_SLIDE_H = 6858000


def _esc(text: str) -> str:
    """Escapa caracteres especiais XML."""
    return (text
            .replace('&', '&amp;')
            .replace('<', '&lt;')
            .replace('>', '&gt;')
            .replace('"', '&quot;'))


def _parse_layer(bullet: str) -> tuple[str, str]:
    """
    Extrai (label, detalhe) de um bullet de camada.

    Formato esperado: "Nome da Camada (tech): descrição breve"
    O que fica antes dos ':' vira o label bold; o restante vira o detalhe.
    """
    bullet = re.sub(r'^\d+\.\s*', '', bullet.strip())
    if ':' in bullet:
        label, detail = bullet.split(':', 1)
        label  = label.strip()[:45]
        detail = detail.strip()[:90]
        return label, detail
    # Sem dois-pontos: primeiras 4 palavras = label
    words  = bullet.split()
    label  = ' '.join(words[:4])
    detail = ' '.join(words[4:])[:90]
    return label, detail


def _sp_xml(shape_id: int,
            x: int, y: int, cx: int, cy: int,
            scheme: dict,
            label: str, detail: str) -> str:
    """
    Gera string XML de um <p:sp> (shape retângulo arredondado) com texto.

    NÃO inclui declarações de namespace — herdadas do slide raiz.
    """
    fill   = scheme['fill']
    border = scheme['border']
    bw     = scheme['bw']
    lc     = scheme['label']
    dc     = scheme['detail']

    fill_xml = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>'

    if border:
        line_xml = (
            f'<a:ln w="{bw}">'
            f'<a:solidFill><a:srgbClr val="{border}"/></a:solidFill>'
            f'</a:ln>'
        )
    else:
        line_xml = '<a:ln><a:noFill/></a:ln>'

    # Separador entre label e detalhe
    sep_detail = f'    ·    {_esc(detail)}' if detail else ''

    # Font size: label 1400 (14pt), detalhe 1100 (11pt)
    return (
        f'<p:sp>'
        f'<p:nvSpPr>'
        f'<p:cNvPr id="{shape_id}" name="arch_layer_{shape_id-299}"/>'
        f'<p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
        f'<p:nvPr/>'
        f'</p:nvSpPr>'
        f'<p:spPr>'
        f'<a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        f'<a:prstGeom prst="roundRect">'
        f'<a:avLst><a:gd name="adj" fmla="val 6000"/></a:avLst>'
        f'</a:prstGeom>'
        f'{fill_xml}'
        f'{line_xml}'
        f'</p:spPr>'
        f'<p:txBody>'
        f'<a:bodyPr anchor="ctr" lIns="457200" rIns="457200" tIns="91440" bIns="91440"/>'
        f'<a:lstStyle/>'
        f'<a:p>'
        f'<a:pPr algn="l" indent="0" marL="0"/>'
        f'<a:r>'
        f'<a:rPr lang="pt-BR" b="1" sz="1400" spc="-100" dirty="0">'
        f'<a:solidFill><a:srgbClr val="{lc}"/></a:solidFill>'
        f'</a:rPr>'
        f'<a:t>{_esc(label)}</a:t>'
        f'</a:r>'
        f'<a:r>'
        f'<a:rPr lang="pt-BR" b="0" sz="1100" dirty="0">'
        f'<a:solidFill><a:srgbClr val="{dc}"/></a:solidFill>'
        f'</a:rPr>'
        f'<a:t>{sep_detail}</a:t>'
        f'</a:r>'
        f'</a:p>'
        f'</p:txBody>'
        f'</p:sp>'
    )


def _build_shapes(layers: list[str]) -> list[str]:
    """
    Calcula posicionamento e gera lista de XML de shapes para N camadas.

    Layout: camadas empilhadas verticalmente, largura quase total do slide,
    abaixo da área de título+subtítulo.
    """
    n = len(layers)
    if n == 0:
        return []

    # Margens e área de conteúdo
    margin_x    = int(_SLIDE_W * 0.038)   # 4% da largura
    shape_w     = int(_SLIDE_W * 0.924)   # 92% da largura
    content_top = int(_SLIDE_H * 0.255)   # começa após título+subtítulo
    content_bot = int(_SLIDE_H * 0.965)   # margem inferior

    available_h = content_bot - content_top
    gap         = int(_SLIDE_H * 0.013)   # ~1.3% de espaçamento entre camadas
    shape_h     = (available_h - gap * (n - 1)) // n

    shapes = []
    for i, bullet in enumerate(layers):
        label, detail = _parse_layer(bullet)
        scheme = _LAYER_SCHEMES[min(i, len(_LAYER_SCHEMES) - 1)]
        x = margin_x
        y = content_top + i * (shape_h + gap)
        shape_id = 300 + i  # IDs altos para evitar conflito com shapes do template

        shapes.append(_sp_xml(shape_id, x, y, shape_w, shape_h, scheme, label, detail))

    return shapes


def _remove_body_placeholder(slide_xml: str) -> str:
    """
    Remove o placeholder de corpo (bullets) do XML do slide.

    Identifica <p:sp> que contém <p:ph idx="1">, <p:ph type="body">,
    ou <p:ph> sem atributo type (= corpo por padrão).
    Preserva: título, subtítulo, data, número de slide, rodapé.
    """

    def _is_body_ph(sp_block: str) -> bool:
        ph_match = re.search(r'<p:ph([^>]*/?>)', sp_block)
        if not ph_match:
            return False
        ph_attrs = ph_match.group(1)
        # Manter estes tipos
        if re.search(r'type="(title|ctrTitle|subTitle|dt|sldNum|ftr)"', ph_attrs):
            return False
        # Remover idx="1" (body) ou type="body"
        if re.search(r'idx="1"|type="body"', ph_attrs):
            return True
        # <p:ph/> ou <p:ph > sem type = corpo implícito
        if 'type=' not in ph_attrs:
            return True
        return False

    cleaned = re.sub(
        r'<p:sp\b.*?</p:sp>',
        lambda m: '' if _is_body_ph(m.group(0)) else m.group(0),
        slide_xml,
        flags=re.DOTALL,
    )
    return cleaned


def inject_architecture_shapes(pptx_path: Path,
                                content: dict,
                                slide_num: int = 15) -> None:
    """
    Lê os bullets do slide N no content JSON, gera shapes DrawingML nativos
    e injeta no PPTX, removendo os bullets de texto da proposta.

    Modifica o arquivo in-place.
    """
    slides_data = content.get('slides', {})
    slide_data  = slides_data.get(str(slide_num), {})

    # Coleta bullets [BULLET_1] … [BULLET_7]
    layers = [
        slide_data[f'[BULLET_{i}]']
        for i in range(1, 8)
        if f'[BULLET_{i}]' in slide_data
    ]

    if not layers:
        print(f'  draw_architecture: nenhum bullet encontrado para slide {slide_num} — pulando')
        return

    shape_xmls = _build_shapes(layers)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)

        # Desempacotar PPTX
        with zipfile.ZipFile(pptx_path) as z:
            z.extractall(tmp)

        slide_file = tmp / 'ppt' / 'slides' / f'slide{slide_num}.xml'
        if not slide_file.exists():
            print(f'  WARNING: slide{slide_num}.xml não encontrado no PPTX')
            return

        xml = slide_file.read_text(encoding='utf-8')

        # 1 — Remove placeholder de bullets (texto se torna redundante)
        xml = _remove_body_placeholder(xml)

        # 2 — Injeta shapes antes do fechamento de </p:spTree>
        xml = xml.replace(
            '</p:spTree>',
            '\n'.join(shape_xmls) + '\n</p:spTree>',
        )

        slide_file.write_text(xml, encoding='utf-8')

        # Reempacotar PPTX
        tmp_out = Path(tempfile.mktemp(suffix='.pptx'))
        with zipfile.ZipFile(tmp_out, 'w', zipfile.ZIP_DEFLATED) as zout:
            for fpath in sorted(tmp.rglob('*')):
                if fpath.is_file():
                    zout.write(fpath, fpath.relative_to(tmp))

        shutil.copy2(tmp_out, pptx_path)
        tmp_out.unlink(missing_ok=True)

    print(f'  ✅ Diagrama de arquitetura ({len(layers)} camadas) injetado no slide {slide_num}')
    print(f'     Shapes nativos — editáveis diretamente no PowerPoint')


# ── CLI ────────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description='Injeta diagrama de arquitetura nativo (DrawingML) no PPTX'
    )
    parser.add_argument('--pptx',    required=True, help='Caminho do PPTX gerado pelo engine')
    parser.add_argument('--content', required=True, help='Caminho do content JSON')
    parser.add_argument('--output',  default=None,  help='Saída (padrão: sobrescreve --pptx)')
    parser.add_argument('--slide',   default=15,    type=int, help='Número do slide (padrão: 15)')
    args = parser.parse_args()

    pptx_path = Path(args.pptx)
    if args.output:
        out_path = Path(args.output)
        if out_path != pptx_path:
            shutil.copy2(pptx_path, out_path)
            pptx_path = out_path

    with open(args.content, encoding='utf-8') as f:
        content = json.load(f)

    inject_architecture_shapes(pptx_path, content, slide_num=args.slide)
    print(f'Salvo em: {pptx_path}')
