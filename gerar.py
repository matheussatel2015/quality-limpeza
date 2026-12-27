import json,sys
from pathlib import Path
base=(sys.argv[1] if len(sys.argv)>1 else 'https://www.qualitylimpeza.com.br').rstrip('/')+'/'
services=[
('sofas','Sofás e estofados','Higienização de sofás','Informe o número de lugares e se o sofá é retrátil, reclinável ou em L. Inclua poltronas e cadeiras no pedido se também precisarem de limpeza.','Quanto tempo leva para secar?','A secagem varia com o tecido e a ventilação. Consulte a equipe antes de planejar o uso do sofá e aguarde a secagem completa.','M5 12V8Q5 5 8 5H16Q19 5 19 8V12 M6 15H18V12A2 2 0 0 1 22 12V17Q22 19 20 19H4Q2 19 2 17V12A2 2 0 0 1 6 12Z M5 19V21M19 19V21M12 5V12'),
('tapetes','Tapetes','Lavagem de tapetes','Meça a largura e o comprimento de cada tapete. Uma foto da etiqueta ajuda a identificar a composição das fibras e os cuidados recomendados.','Como informar o tamanho de um tapete redondo?','Meça de uma borda à outra passando pelo centro e envie o diâmetro em metros.','M5 4H19V20H5Z M8 7H16V17H8Z M12 10L14 12L12 14L10 12Z M6 2V4M10 2V4M14 2V4M18 2V4M6 20V22M10 20V22M14 20V22M18 20V22'),
('cortinas','Cortinas','Limpeza de cortinas','Conte os painéis e informe altura e largura aproximadas. Avise se há forro, blackout ou tecido delicado para orientar a avaliação.','Preciso retirar a cortina antes da limpeza?','Antes de desmontar, envie uma foto do trilho ou varão e combine com a equipe como será feita a retirada.','M2 3H22M4 4V21H9L7 14Q11 10 11 4M20 4V21H15L17 14Q13 10 13 4M4 14H8M16 14H20'),
('persianas','Persianas','Limpeza de persianas','Indique se a persiana é horizontal, vertical ou de rolo. Envie as medidas da janela e uma foto das lâminas ou do tecido.','O que fazer se o mecanismo estiver travado?','Evite forçar o acionamento. Avise a equipe sobre a dificuldade antes de combinar a limpeza.','M3 3H21V6H3Z M5 6L3 10H17L16 6M5 10L3 14H17L16 10M5 14L3 18H17L16 14M20 6V18M20 18L19 21H21Z'),
('carpetes','Carpetes','Higienização de carpetes','Informe a área aproximada em metros quadrados, o número de ambientes e se há escadas ou móveis que dificultem o acesso.','Como calcular a área do carpete?','Multiplique o comprimento pela largura de cada ambiente em metros. Some os resultados e informe separadamente os degraus.','M5 5A3 3 0 1 0 8 8V17A3 3 0 1 1 5 14H16V8A3 3 0 1 1 19 11H16M5 5H19M5 20H21L16 14M5 17H6')]
instagram='https://www.instagram.com/oficial.quality_limpeza/'
wa='https://wa.me/5541996151372'
home='Limpeza de estofados em Curitiba e região'
pages=['']+[s[0]+'.html' for s in services]
def svg(d):
 return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
chat=svg('M4 17L2 22L8 20A9.5 9.5 0 1 0 4 17Z M8 7Q7 13 16 16L17 14L14 13L13 14Q10 12 10 11L11 10L9 7Z')
cards=''.join(f'<a href="{s[0]}.html"><img src="imagens/{s[0]}.webp" width="504" height="504" alt="" loading="lazy">{s[1]}<span>→</span></a>' for s in services)
examples=[
 ('Sofá','','meu sofá','Sofá bege com manchas nos assentos e no encosto','Sofá com tecido limpo'),
 ('Tapete','tapete-','meu tapete','Tapete escurecido pelo uso, com manchas de líquidos, marcas de patas e urina de pet','Tapete claro com desenho geométrico'),
 ('Cortina','cortina-','minha cortina','Cortina encardida por poeira e poluição, com pontos de mofo na barra','Cortina clara com a barra limpa'),
 ('Carpete','carpete-','meu carpete','Carpete de corredor com uma faixa encardida na área de passagem','Carpete do corredor com tom bege uniforme')]
def compare(i):
 indices=[pages.index(page)-1 for page in ('sofas.html','tapetes.html','cortinas.html','carpetes.html')]
 if i and i-1 not in indices: return ''
 buttons=''
 if not i:
  buttons='<div class="escolha" role="group" aria-label="Escolha a comparação">'+''.join(f'<button type="button" aria-pressed="{str(j==0).lower()}">{item[0]}</button>' for j,item in enumerate(examples))+'</div>'
 panels=[]
 for j,(name,prefix,item,before,after) in enumerate(examples):
  if i and i!=indices[j]+1: continue
  panels.append(Path('comparacao.html.inc').read_text().format(idx=indices[j],prefix=prefix,item=item,before=before,after=after,name=name,hidden='hidden' if not i and j else ''))
 return f"""<section id="comparar"><strong>Antes e depois</strong>
<h2>Veja a diferença</h2>{buttons}
<p id="instrucao">Arraste a régua para a direita para ver a peça limpa ou para a esquerda para ver a sujeira.</p>
{''.join(panels)}</section><script src="comparacao.js?v=2" defer></script>"""
for i,url in enumerate(pages):
 slug,name,title,intro,q,a,d=services[i-1] if i else ('','','Higienização de estofados','Desde 1997, a Quality cuida de sofás, tapetes, cortinas, persianas e carpetes em Curitiba e região.','Como funciona o agendamento?','Escolha o serviço e sugira uma data. Envie o pedido pelo WhatsApp e aguarde a equipe confirmar o valor e o horário.','')
 label=title+' em Curitiba | Quality Limpeza'
 link=base+url
 photo=f'imagens/{slug}.webp' if i else 'sala.jpg'
 alt=['','Extração de sujeira do assento de um sofá bege','Escovação de um tapete estampado','Aplicação de vapor em uma cortina de tecido','Limpeza das lâminas de uma persiana com pano de microfibra','Extratora sobre um carpete bege'][i]
 visual=f'<img src="{photo}" width="504" height="504" alt="{alt}" fetchpriority="high">' if i else ''
 data={'@context':'https://schema.org','@type':'Service','name':title,'url':link,'areaServed':'Curitiba e região','provider':{'@type':'Organization','name':'Quality Limpeza','foundingDate':'1997','logo':base+'logo.png','sameAs':[instagram],'contactPoint':{'@type':'ContactPoint','contactType':'Orçamentos e agendamentos','telephone':'+5541996151372','url':wa,'availableLanguage':'pt-BR'},'telephone':'+5541996151372','url':base,'image':base+photo}}
 options=''.join(f'<option {"selected" if j==i else ""}>{s[1]}</option>' for j,s in enumerate(services,1))
 Path(url or 'index.html').write_text(f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{label}</title><meta name="description" content="{intro} Peça um orçamento grátis."><link rel="canonical" href="{link}">
<meta property="og:title" content="{label}"><meta property="og:image" content="{base}{photo}"><meta property="og:url" content="{link}"><meta property="og:description" content="{intro}"><meta property="og:type" content="website">
<link rel="stylesheet" href="site.css?v=8"><script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script></head>
<body><header><div><a class="logo" href="./"><img src="logo.png" width="537" height="204" alt="Quality Limpeza"></a><nav><a href="./">Início</a><a href="#servicos">Serviços</a><a href="#sobre">Sobre nós</a><a href="#duvidas">Dúvidas</a><a href="#contato">Contato</a></nav><a class="btn" href="{wa}">{chat} WhatsApp</a></div></header>
<main><section class="hero{' service' if i else ''}"><div><strong>{svg('M12 22Q-4 6 12 2Q28 6 12 22M15 10A3 3 0 1 1 9 10A3 3 0 1 1 15 10')} Curitiba e região</strong>
<h1>{title} <em>em Curitiba</em></h1><p>{intro}</p>
<article><a class="btn" href="#pedido">Orçamento grátis →</a><a class="outline btn" href="#pedido" id="book">{svg('M3 5H21V21H3ZM3 10H21M8 3V7M16 3V7M9 15L11 17L15 13')} Agendar limpeza</a></article>{'<a class="ver-video" href="#video-sofa">▶︎ Ver a limpeza de um sofá · 16 s</a>' if i in (0,1) else ''}</div>{visual}</section>
<section id="servicos"><strong>Nossos serviços</strong><h2>O que você quer limpar?</h2><div class="cards">{cards}</div></section>
{Path('atendimento.html.inc').read_text() if i in (0,1) else ''}
{compare(i)}
<section id="pedido"><div class="grid"><div><strong>Atendimento pelo WhatsApp</strong><h2>Peça seu orçamento grátis</h2><p>Para agendar, sugira uma data. A equipe confirma o valor e o horário na conversa. Você também pode enviar fotos por lá.</p></div>
<form><label>Serviço<select required>{options}</select></label><label>Bairro e cidade<input required maxlength="90" placeholder="Ex. Batel, Curitiba"></label><label>Data desejada (opcional)<input type="date"></label><button class="btn">{chat} Continuar no WhatsApp</button><small>Ao continuar, os dados serão compartilhados com o WhatsApp para preparar a mensagem. Envie para concluir o pedido.</small></form></div></section>
<section class="grid"><div id="sobre"><strong>Sobre nós</strong><h2>Em Curitiba desde 1997</h2><p>César e Célia fundaram a Quality Limpeza depois de quase cinco anos de experiência com higienização de carpetes, tapetes, estofados e cortinas. Hoje atendemos Curitiba e região.</p></div>
<div id="duvidas"><strong>Dúvidas frequentes</strong><details open><summary>{q}</summary><p>{a}</p></details><details><summary>Quanto custa a limpeza?</summary><p>O orçamento depende das medidas, da quantidade de peças e do material. Envie fotos e informe se há manchas para receber uma avaliação.</p></details></div></section></main>
<footer id="contato">
<div><b>Quality Limpeza</b><br>Curitiba e região · PR<br><a href="privacidade.html">Privacidade</a></div>
<div><b>Orçamentos e agendamentos</b><br><a href="{wa}">WhatsApp (41) 99615-1372</a></div>
<div><b>Instagram</b><br><a href="{instagram}">@oficial.quality_limpeza</a></div></footer>
<script src="pedido.js"></script></body></html>''')
Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+u+'</loc></url>' for u in pages)+'</urlset>')
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
