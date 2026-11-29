#!/usr/bin/env python3
"""Gera os wireframes (baixa fidelidade) do site em docs/wireframes/.

Uso:  python3 docs/wireframes/gerar-wireframes.py
Saída: um HTML por página e viewport (desktop 1280 px, mobile 390 px) + index.html.
PNGs: rodar com `--png` (precisa de Playwright instalado).
Só tons de cinza: caixas, rótulos, posição de títulos, fotos, botões, cards e links.
"""
import os, sys, html

AQUI = os.path.dirname(os.path.abspath(__file__))

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#e5e7eb;font:14px/1.4 system-ui,-apple-system,'Segoe UI',sans-serif;color:#374151}
.nota{max-width:1280px;margin:0 auto;padding:10px 16px;font:12px/1.4 monospace;color:#4b5563}
.page{margin:0 auto;background:#fff;border:1px solid #9ca3af;position:relative}
.d{width:1280px;--pad:82px}
.m{width:390px;--pad:14px}
.in{padding-left:var(--pad);padding-right:var(--pad)}
.band{position:relative;border-top:1.5px dashed #9ca3af}
.tag{position:absolute;top:0;left:0;background:#6b7280;color:#fff;font:10px/1 monospace;padding:3px 6px;letter-spacing:.05em;z-index:2}
.row{display:flex;gap:16px;align-items:flex-start}
.sp{justify-content:space-between;align-items:flex-end}
.c{text-align:center}
.cen{display:flex;flex-direction:column;align-items:center}
.grid{display:grid;gap:16px}
.g1{grid-template-columns:1fr}.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}.g5{grid-template-columns:repeat(5,1fr)}
.box{background:#f3f4f6;border:1.5px solid #9ca3af;border-radius:14px;padding:16px}
.img{background:#e5e7eb;border:1.5px solid #9ca3af;border-radius:12px;display:flex;align-items:center;justify-content:center;text-align:center;font:11px/1.3 monospace;color:#6b7280;position:relative;overflow:hidden;
 background-image:linear-gradient(to top right,transparent calc(50% - 1px),#b6bcc6 50%,transparent calc(50% + 1px)),linear-gradient(to top left,transparent calc(50% - 1px),#b6bcc6 50%,transparent calc(50% + 1px))}
.img span{background:#f3f4f6;padding:2px 6px;border-radius:4px;position:relative}
.r169{aspect-ratio:16/9}.r45{aspect-ratio:4/5}.r43{aspect-ratio:4/3}.r11{aspect-ratio:1/1}.r32{aspect-ratio:3/2}
.h1{font:800 54px/.98 system-ui;color:#374151;letter-spacing:-.02em;margin:0}
.m .h1{font-size:38px}
.h2{font:800 36px/1 system-ui;color:#374151;margin:0;letter-spacing:-.02em}
.m .h2{font-size:26px}
.h3{font:800 20px/1.1 system-ui;color:#374151;margin:0 0 8px}
.mono{font:700 12px/1.5 monospace;color:#4b5563}
.lines i{display:block;height:8px;background:#d1d5db;border-radius:4px;margin:7px 0}
.lines i:nth-child(2){width:92%}.lines i:nth-child(3){width:78%}.lines i:nth-child(4){width:60%}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:46px;padding:0 22px;border-radius:999px;background:#6b7280;color:#fff;font-weight:700;font-size:14px;white-space:nowrap}
.btn.s{background:#d1d5db;color:#374151}
.m .btn{width:100%}
.lnk{text-decoration:underline;font-weight:700;color:#4b5563;font-size:14px}
.pill{display:inline-block;background:#d1d5db;border-radius:18px;padding:7px 14px;font-weight:700;font-size:13px;color:#374151}
.dark .pill{background:#9ca3af;color:#fff}
.info{font-size:12px;color:#6b7280}
.nav{display:flex;align-items:center;gap:6px;font-weight:700}
.nav a{padding:6px 12px;border-radius:999px;background:#f3f4f6}
.logo{width:44px;height:44px;border-radius:50%;background:#9ca3af;display:inline-block;flex:none}
.hdr{display:flex;justify-content:space-between;align-items:center;padding:12px var(--pad);border-bottom:1.5px solid #9ca3af;position:relative}
.foot{background:#6b7280;color:#fff;padding:36px var(--pad) 24px;position:relative}
.foot .h3{color:#fff}
.foot .info{color:#e5e7eb}
.foot hr{border:0;border-top:1px solid #d1d5db;margin:22px 0}
.sec{padding-top:46px;padding-bottom:6px}
.m .sec{padding-top:30px}
.k{margin-top:14px}
.ul{margin:0 0 14px;padding:0;list-style:none}
.ul li{height:8px;background:#d1d5db;border-radius:4px;margin:8px 0;width:70%}
.ul li:nth-child(2n){width:55%}
.badge{position:absolute;right:-14px;bottom:-14px;width:64px;height:64px;border-radius:50%;background:#6b7280;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font:800 12px/1 monospace;transform:rotate(14deg)}
.selo{position:relative;width:220px;min-height:190px;border-radius:30px;background:#e5e7eb;border:1.5px solid #9ca3af;padding:20px;display:flex;flex-direction:column;gap:10px}
.m .selo{width:170px;min-height:160px}
.tilt1{transform:rotate(-8deg)}.tilt2{transform:rotate(8deg)}
"""

def esc(t): return html.escape(t)

def lines(n=3): return '<div class="lines">'+'<i></i>'*n+'</div>'
def img(label, ratio='r11', extra=''):
    return f'<div class="img {ratio}" {extra}><span>{esc(label)}</span></div>'
def btn(t, s=False): return f'<span class="btn{" s" if s else ""}">{esc(t)}</span>'
def lnk(t): return f'<span class="lnk">{esc(t)}</span>'
def pill(t): return f'<span class="pill">{esc(t)}</span>'
def band(tag, inner, cls='', style=''):
    return f'<section class="band {cls}" style="{style}"><span class="tag">{esc(tag)}</span>{inner}</section>'

def header(m):
    if m:
        right='<div class="img" style="width:44px;height:44px;border-radius:10px"><span>☰</span></div>'
    else:
        right='<div class="nav">'+''.join(f'<a>{t}</a>' for t in ['Início','Produtos','Soluções','Sobre nós','Contato'])+'<span class="btn" style="min-height:40px;margin-left:8px">Fale conosco</span></div>'
    inner=f'<div class="row" style="align-items:center"><span class="logo"></span><b style="font-size:18px">Barreiras Informática</b></div>{right}'
    return f'<header class="hdr"><span class="tag">HEADER (componente)</span>{inner}</header>'

def footer(m):
    cols=[
      ('Produtos',''.join(f'<div class="k">{pill(t)}</div>' for t in ['Informática','Papelaria','Móveis de Escritório','Volta às aulas','Nobreaks e estabilizadores','Cadeiras ergonômicas'])),
      ('Quem somos','<div class="info" style="margin:0 0 8px">Revendedora especializada em produtos de tecnologia, papelaria e móveis desde 1990. (texto solto)</div>'+''.join(f'<div class="k">{pill(t)}</div>' for t in ['Nossa história','Soluções corporativas','Como chegar'])),
      ('Fale conosco',''.join(f'<div class="k">{pill(t)}</div>' for t in ['Av. Ruy Barbosa, 136 – Centro, Barreiras - BA','(77) 3612-5050','televendas@grupobi.com.br'])+'<div class="info k">Seg-Sex, 8h às 18:30h (texto solto)</div>'),
    ]
    g='<div class="grid %s dark">'%('g1' if m else 'g3')+''.join(f'<div><div class="h3">{t}</div>{c}</div>' for t,c in cols)+'</div>'
    top='<div class="row" style="align-items:center;margin-bottom:24px"><span class="logo"></span><b style="font-size:22px">Barreiras Informática</b></div>'
    return f'<footer class="foot"><span class="tag" style="background:#374151">FOOTER (componente)</span>{top}{g}<hr><div class="info">Aviso legal (texto solto): empresa independente, sem vínculo com fabricantes. Suporte técnico oficial: procure o fabricante.</div><div class="info k">© 2026 Barreiras Informática. Todos os direitos reservados.</div></footer>'

def topo_sec(titulo, link):
    return f'<div class="row sp" style="margin-bottom:18px"><h2 class="h2">{esc(titulo)}</h2>{lnk(link)}</div>'

def voltar(): return f'<div class="k">{btn("← Voltar para a home", True)}</div>'

def interna_topo(m, h1a, h1b):
    return band('TOPO DA PÁGINA', f'<div class="in c cen" style="padding-top:30px;padding-bottom:44px">{voltar()}<h1 class="h1" style="margin-top:28px">{esc(h1a)}<br>{esc(h1b)}</h1><div class="mono" style="max-width:640px;margin-top:20px">Texto de apoio em fonte mono (1–2 linhas)</div></div>')

def fim(m): return band('VOLTAR', f'<div class="in c cen" style="padding:34px 0 10px">{btn("← Voltar para a home", True)}</div>')

def faixa(txt, b):
    return f'<div class="box c cen" style="margin-top:36px;padding:30px"><div class="h3" style="font-size:22px;margin-bottom:16px">{esc(txt)}</div>{btn(b)}</div>'

def card_prod(nome):
    return f'<div class="box" style="padding:12px">{img("foto do produto (1:1)","r11")}<div class="h3" style="font-size:15px;margin:10px 0 4px">{esc(nome)}</div><b style="color:#4b5563">R$ xx,xx</b><div class="info">(card inteiro é clicável → WhatsApp)</div></div>'

# ---------------- páginas ----------------
def home(m):
    cols='g1' if m else 'g3'
    selos=f'''<div class="row" style="justify-content:center;gap:{'20px' if m else '56px'};flex-wrap:wrap;padding-bottom:26px">
      <div class="selo tilt1"><div class="logo" style="width:34px;height:34px"></div><b>· Desde 1990</b><span class="info">Garantia e Qualidade.</span><span class="badge">Desde<br>1990</span></div>
      <div class="selo tilt2"><div class="logo" style="width:34px;height:34px"></div><span class="info">Horário de atendimento</span><b>Seg-Sex<br>8h-18:30h</b></div></div>'''
    hero=band('HERO (fundo branco)',f'''<div class="in c cen" style="padding-top:{'40px' if m else '56px'};padding-bottom:50px">{selos}
      <h1 class="h1">Barreiras<br>Informática.</h1><div class="mono" style="margin:22px 0;max-width:640px">Descrição em mono (2 linhas): equipamentos, peças e suprimentos…</div>
      <div class="row" style="gap:14px;flex-wrap:wrap;justify-content:center;width:{'100%' if m else 'auto'}">{btn('Conheça nossos produtos →')}{btn('Conheça nossa loja',True)}</div></div>''')
    def cap(t): return f'<div class="info" style="padding:10px 4px 2px"><b style="color:#374151;font-size:15px">{t}</b><br>Foto da loja</div>'
    fotos=f'''<div class="grid g1" style="gap:16px"><div class="box" style="padding:10px">{img('FOTO LARGA – fachada','r169')}{cap('Fachada')}</div></div>
      <div class="grid {cols}" style="margin-top:16px">{''.join(f'<div class="box" style="padding:10px">{img(l,"r45" if not m else "r43")}{cap(c)}</div>' for l,c in [('FOTO – corredor informática','Corredor de informática'),('FOTO – corredor papelaria','Corredor de papelaria'),('FOTO – interior papelaria','Interior da papelaria')])}</div>'''
    loja=band('FOTOS DA LOJA (fundo cinza)',f'<div class="in sec">{topo_sec("Fotos da nossa loja","Como chegar →")}<div class="lines" style="max-width:520px;margin-bottom:22px">{"<i></i>"*2}</div>{fotos}</div>')
    return header(m)+hero+loja+'<div style="height:50px"></div>'+footer(m)

def produtos(m):
    cat=lambda t:f'<div class="box" style="padding:0;overflow:hidden">{img("foto da categoria (4:3)","r43").replace("border-radius:12px","")}<div style="padding:18px"><div class="h3">{t}</div>{lines(3)}<ul class="ul"><li></li><li></li><li></li><li></li></ul>{btn("Ver produtos no WhatsApp")}</div></div>'
    cats=band('CATEGORIAS',f'<div class="in sec">{topo_sec("Categorias","Ver destaques →")}<div class="lines" style="max-width:520px;margin-bottom:22px"><i></i><i></i></div><div class="grid {"g1" if m else "g3"}">{cat("Informática")}{cat("Papelaria")}{cat("Móveis de escritório")}</div></div>')
    def grupo(t,n): return f'<div class="h3" style="font-size:22px;margin:30px 0 14px">{t}</div><div class="grid {"g2" if m else "g4"}">{"".join(card_prod("Nome do produto") for _ in range(n))}</div>'
    dest=band('PRODUTOS EM DESTAQUE',f'<div class="in sec">{topo_sec("Produtos em destaque","Ver todos no WhatsApp →")}{grupo("Informática",12)}{grupo("Papelaria",7)}{grupo("Móveis de escritório",1)}{faixa("Não encontrou o que procura? Fale com a gente.","Ver todos os produtos no WhatsApp")}</div>')
    return header(m)+interna_topo(m,'Venda de equipamentos','e suprimentos')+cats+dest+fim(m)+'<div style="height:40px"></div>'+footer(m)

def solucoes(m):
    c=lambda t:f'<div class="box"><div class="h3">{t}</div>{lines(3)}<ul class="ul"><li></li><li></li><li></li><li></li></ul></div>'
    cards=band('COMO PODEMOS AJUDAR',f'<div class="in sec">{topo_sec("Como podemos ajudar","Falar com a equipe →")}<div class="grid {"g1" if m else "g2"}">{c("Infraestrutura de rede")}{c("Equipamentos e hardware")}{c("Montagem personalizada")}{c("Atendimento exclusivo B2B")}</div>{faixa("Quer modernizar a tecnologia da sua empresa?","Solicitar consultoria corporativa")}</div>')
    return header(m)+interna_topo(m,'Soluções de TI','para empresas')+cards+fim(m)+'<div style="height:40px"></div>'+footer(m)

def sobre(m):
    hist=f'''<div class="row" style="flex-direction:{'column' if m else 'row'};align-items:stretch"><div style="flex:7">{lines(3)}{lines(4)}</div><div class="box" style="flex:5"><div class="h3">Missão</div>{lines(3)}</div></div>
    <div class="grid g3" style="margin-top:18px;gap:{'8px' if m else '16px'}">{"".join(f'<div class="box c" style="padding:{"10px" if m else "18px"}"><b style="font-size:{"18px" if m else "30px"}">{a}</b><div class="info">{b}</div></div>' for a,b in [("1990","Fundação"),("3","Categorias"),("Oeste","da Bahia")])}</div>'''
    s1=band('NOSSA HISTÓRIA',f'<div class="in sec">{topo_sec("Nossa história","Ver soluções corporativas →")}{hist}</div>')
    fotos=f'<div class="grid {"g1" if m else "g2"}" style="grid-template-columns:{"1fr" if m else "2fr 1fr 1fr"}">{img("FOTO – fachada","r32")}{img("FOTO – corredor","r45" if not m else "r43")}{img("FOTO – corredor","r45" if not m else "r43")}</div>'
    s2=band('FOTOS DA LOJA',f'<div class="in sec">{topo_sec("Conheça nossa loja","Como chegar →")}{fotos}</div>')
    dif=f'<div class="grid {"g1" if m else "g5"}">{"".join(f"<div class=\"box\"><b>{t}</b></div>" for t in ["Qualidade garantida","Atendimento especializado","Grande variedade","Localização estratégica","Fundada em 1990"])}</div>'
    s3=band('DIFERENCIAIS',f'<div class="in sec">{topo_sec("Nossos diferenciais","Fale conosco →")}{dif}</div>')
    return header(m)+interna_topo(m,'Desde 1990','servindo o Oeste da Bahia')+s1+s2+s3+fim(m)+'<div style="height:40px"></div>'+footer(m)

def contato(m):
    item=lambda t,x='':f'<div style="padding:10px 0;border-bottom:1px solid #d1d5db"><b>{t}</b><div class="lines" style="margin:4px 0"><i style="width:70%"></i></div>{x}</div>'
    canais=f'<div class="box"><div class="h3">Canais de atendimento</div>{item("Endereço",lnk("Abrir no Maps"))}{item("Horário")}{item("Telefone fixo (link tel:)")}{item("WhatsApp (link)")}{item("E-mail (link mailto:)")}{item("Redes sociais",lnk("Instagram")+" · "+lnk("Facebook"))}</div>'
    fale=f'<div class="box"><div class="h3">Fale com a gente</div>{lines(3)}<div class="k">{btn("Chamar no WhatsApp")}</div><div class="k">{img("FOTO – fachada (3:2)","r32")}</div><div class="info k">Nota: não há formulário (contato por WhatsApp, telefone ou e-mail)</div></div>'
    s=band('CANAIS DE CONTATO',f'<div class="in sec"><div class="grid {"g1" if m else "g2"}">{canais}{fale}</div></div>')
    return header(m)+interna_topo(m,'Estamos esperando','por você')+s+fim(m)+'<div style="height:40px"></div>'+footer(m)

PAGINAS=[('home','Home (index.html)',home),('produtos','Produtos',produtos),('solucoes','Soluções',solucoes),('sobre','Sobre nós',sobre),('contato','Contato',contato)]

def documento(titulo, corpo, m, arq):
    cls='m' if m else 'd'
    vp='mobile 390 px' if m else 'desktop 1280 px'
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Wireframe – {esc(titulo)} ({vp})</title><style>{CSS}</style></head>
<body><div class="nota">WIREFRAME · {esc(titulo)} · {vp} · legenda: caixa cinza = card · caixa com X = foto · barras = texto · botão escuro = botão · sublinhado = link · pílula = link do footer</div>
<div class="page {cls}">{corpo}</div></body></html>'''

def main():
    png='--png' in sys.argv
    arquivos=[]
    for slug,nome,fn in PAGINAS:
        for m,sufixo in [(False,'desktop'),(True,'mobile')]:
            arq=f'{slug}-{sufixo}.html'
            open(os.path.join(AQUI,arq),'w',encoding='utf-8').write(documento(nome,fn(m),m,arq))
            arquivos.append((slug,nome,sufixo,arq))
    # índice
    cards=''
    for slug,nome,_ in PAGINAS:
        a=[x for x in arquivos if x[0]==slug]
        links=' · '.join(f'<a href="{x[3]}">{x[2]} (HTML)</a> · <a href="{x[3][:-5]}.png">PNG</a>' for x in a)
        thumbs=''.join(f'<a href="{x[3]}"><img src="{x[3][:-5]}.png" alt="Wireframe {nome} {x[2]}" loading="lazy"></a>' for x in a)
        cards+=f'<section><h2>{nome}</h2><p>{links}</p><div class="th">{thumbs}</div></section>'
    idx=f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Wireframes – Barreiras Informática (redesign)</title>
<style>body{{font:16px/1.5 system-ui,sans-serif;background:#f3f4f6;color:#374151;margin:0;padding:24px}}h1{{margin:0 0 4px}}section{{background:#fff;border:1.5px solid #9ca3af;border-radius:14px;padding:16px 20px;margin:18px 0}}h2{{margin:0}}a{{color:#374151}}.th{{display:flex;gap:18px;align-items:flex-start;overflow:auto}}.th img{{border:1px solid #9ca3af;height:380px;width:auto;display:block;background:#fff}}</style></head>
<body><h1>Wireframes do redesign</h1><p>Baixa fidelidade, só cinza. Header e footer incluídos. Abra qualquer arquivo no navegador (duplo clique); não precisa de servidor.</p>{cards}</body></html>'''
    open(os.path.join(AQUI,'index.html'),'w',encoding='utf-8').write(idx)
    if png:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b=p.chromium.launch()
            for slug,nome,sufixo,arq in arquivos:
                w=390 if sufixo=='mobile' else 1280
                pg=b.new_page(viewport={'width':w,'height':900})
                pg.goto('file://'+os.path.join(AQUI,arq))
                pg.screenshot(path=os.path.join(AQUI,arq[:-5]+'.png'),full_page=True)
                pg.close()
            b.close()

if __name__=='__main__': main()
