# Gera os dois PDFs de public/cv/. Uso: python3 cv-src/gerar.py
import subprocess, glob, tempfile, pathlib, concurrent.futures as cf
TMP=tempfile.mkdtemp()
OUT=pathlib.Path(__file__).resolve().parent.parent/'public/cv'
CSS='''@page{size:A4;margin:0}*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Carlito,"Segoe UI",Arial,"Liberation Sans",sans-serif;color:#1a1a1a;font-size:9.6pt;line-height:1.34;width:210mm;padding:12mm 14mm}
h1{font-size:20pt;line-height:1.1}.role{font-size:11.5pt;color:#24509c;margin:1mm 0}.ct{font-size:8.3pt;color:#444;padding-bottom:2mm;border-bottom:2px solid #24386b;margin-bottom:2.5mm}
a{color:#24509c;text-decoration:none}h2{font-size:10pt;letter-spacing:.07em;text-transform:uppercase;color:#24509c;border-bottom:1px solid #bbb;margin:3.4mm 0 1.6mm;padding-bottom:.6mm}
h3{font-size:9.9pt;display:flex;justify-content:space-between;margin-top:1.6mm}h3 span{font-weight:400;color:#555;font-size:9pt}
ul{padding-left:4.5mm}li{margin:.5mm 0}p{margin:.7mm 0}'''
D={'pt':dict(
role='Engenheiro de Software · Backend e Full-Stack',
loc='São Carlos, SP · remoto ou híbrido',
h=['Resumo','Experiência','Competências','Projetos pessoais','Formação e idiomas'],
res='Mais de 6 anos com sistemas em produção. No último trabalho, na Unifique, fiquei dois anos e meio em uma plataforma de telecom móvel com cerca de 40 microsserviços em NestJS e TypeScript, orientada a eventos, em Kubernetes na GCP com Kafka e gRPC. Antes disso, quase quatro anos com sistemas web em C# e ASP.NET.',
exp=[('Engenheiro de Software · Unifique Telecomunicações (remoto)','mar 2024 - set 2026',[
'Desenvolvimento de ponta a ponta no time móvel (MVNO), plataforma BSS/OSS com cerca de 40 microsserviços em NestJS e TypeScript, seguindo Clean Architecture e DDD.',
'Escrevi do zero, em TypeScript, um decodificador de arquivos binários de bilhetagem (CDR, ASN.1/BER, 3GPP TS 32.298 e 32.260) para dados, voz e SMS, com gravação em ClickHouse e publicação via gRPC e Kafka.',
'Cuidei dos serviços regulatórios da ANATEL: geração e envio dos arquivos SIGA por SFTP, com escrita atômica e novas tentativas, e o bloqueio de IMEIs do Celular Legal, que processa milhões de registros em streaming.',
'Construí um serviço gRPC sobre o BigQuery que identifica o assinante por IP em cenário de CGNAT, para responder a ofícios judiciais.',
'Testes com Vitest e TestContainers (PostgreSQL e Kafka reais), CI/CD no GitLab, monitoramento no Datadog.']),
('Desenvolvedor Full-Stack · Triplos Tecnologia e Sistemas (São Carlos)','dez 2021 - nov 2023',[
'Sistemas web corporativos em ASP.NET (C#) e SQL Server, da tela ao banco.',
'Módulo de controle de estoque (inventário, cálculos e relatórios) usado todo dia por uma empresa cliente.']),
('Desenvolvedor Full-Stack Júnior · NetDente (São Carlos)','fev 2020 - dez 2021',[
'Comecei como estagiário e fui efetivado em agosto de 2020. Sistema web em ASP.NET (C#) em produção, com MySQL e AWS S3.',
'Módulos entregues: documentos e imagens com assinatura digital, integração com WhatsApp, cobrança recorrente e sincronização entre bancos de dados.'])],
sk=[('Backend','Node.js, TypeScript, NestJS, C#, ASP.NET, gRPC, APIs REST, Kafka, microsserviços, arquitetura orientada a eventos, DDD'),
('Dados','PostgreSQL, SQL Server, MySQL, ClickHouse, BigQuery'),
('Infra','Kubernetes, Docker, GCP, GitLab CI/CD, Linux, Datadog'),
('Em projetos pessoais','Go, SvelteKit, Next.js, Vue, Flutter')],
pr=[('Tona','carteira de investimentos e automação de ordens na Binance. SvelteKit, Go, PostgreSQL.','tona.bobagi.space'),
('Warframe Farm Helper','buscador com mais de 4.400 páginas renderizadas no servidor e 107 testes automatizados. Node.js, Express, SQLite.','warframe.bobagi.space'),
('Cartomania','jogo de cartas multiplayer com partidas validadas no servidor. SvelteKit, NestJS, PostgreSQL.','cartomania.bobagi.space'),
('Tic Tac Verse','jogo Android publicado na Google Play em 6 idiomas. Flutter.','bobagi.space/p/tictacverse')],
ed=['<b>Bacharelado em Sistemas de Informação</b>, Universidade de São Paulo (USP), 2018 - 2023','<b>Técnico em Mecatrônica</b>, ETEC Paulino Botelho, 2015 - 2016','<b>Idiomas:</b> português nativo, inglês avançado']),
'en':dict(
role='Software Engineer · Backend and Full-Stack',
loc='São Carlos, SP, Brazil · remote or hybrid',
h=['Summary','Experience','Skills','Personal projects','Education and languages'],
res='Over 6 years working on production systems. In my last job, at Unifique, I spent two and a half years on a mobile telecom platform with around 40 event-driven microservices in NestJS and TypeScript, running on Kubernetes (GCP) with Kafka and gRPC. Before that, almost four years building web systems in C# and ASP.NET.',
exp=[('Software Engineer · Unifique Telecomunicações (remote)','Mar 2024 - Sep 2026',[
'End-to-end development on the mobile team (MVNO), on a BSS/OSS platform of around 40 NestJS and TypeScript microservices, following Clean Architecture and DDD.',
'Wrote from scratch, in TypeScript, a decoder for binary charging files (CDR, ASN.1/BER, 3GPP TS 32.298 and 32.260) covering data, voice and SMS, storing to ClickHouse and publishing over gRPC and Kafka.',
'Looked after the services for ANATEL, the Brazilian telecom regulator: SIGA file generation and delivery over SFTP, with atomic writes and retries, and the IMEI blocking service, which streams millions of records.',
'Built a gRPC service on top of BigQuery that identifies a subscriber by IP under CGNAT, to answer court orders.',
'Tests with Vitest and TestContainers (real PostgreSQL and Kafka), GitLab CI/CD, monitoring with Datadog.']),
('Full-Stack Developer · Triplos Tecnologia e Sistemas (São Carlos)','Dec 2021 - Nov 2023',[
'Business web systems in ASP.NET (C#) and SQL Server, from the screen to the database.',
'Inventory control module (stock, calculations and reports) used every day by a client company.']),
('Junior Full-Stack Developer · NetDente (São Carlos)','Feb 2020 - Dec 2021',[
'Started as an intern and was hired full-time in August 2020. Production ASP.NET (C#) web system with MySQL and AWS S3.',
'Modules delivered: documents and images with digital signature, WhatsApp integration, recurring billing and database synchronization.'])],
sk=[('Backend','Node.js, TypeScript, NestJS, C#, ASP.NET, gRPC, REST APIs, Kafka, microservices, event-driven architecture, DDD'),
('Data','PostgreSQL, SQL Server, MySQL, ClickHouse, BigQuery'),
('Infrastructure','Kubernetes, Docker, GCP, GitLab CI/CD, Linux, Datadog'),
('In personal projects','Go, SvelteKit, Next.js, Vue, Flutter')],
pr=[('Tona','investment portfolio tracking and automated Binance orders. SvelteKit, Go, PostgreSQL.','tona.bobagi.space'),
('Warframe Farm Helper','search engine with over 4,400 server-rendered pages and 107 automated tests. Node.js, Express, SQLite.','warframe.bobagi.space'),
('Cartomania','multiplayer card game with matches validated on the server. SvelteKit, NestJS, PostgreSQL.','cartomania.bobagi.space'),
('Tic Tac Verse','Android game on Google Play in 6 languages. Flutter.','bobagi.space/p/tictacverse')],
ed=['<b>BSc in Information Systems</b>, University of São Paulo (USP), 2018 - 2023','<b>Technical degree in Mechatronics</b>, ETEC Paulino Botelho, 2015 - 2016','<b>Languages:</b> Portuguese (native), English (advanced)'])}
B=(glob.glob('/root/.cache/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell') or [''])[0]
def go(l):
    d=D[l];h=d['h']
    b=f"<h1>Gustavo Antonio Perin</h1><div class=role>{d['role']}</div><div class=ct>{d['loc']} · <a href='mailto:gustavoperin067@gmail.com'>gustavoperin067@gmail.com</a> · <a href='https://www.linkedin.com/in/gustavoaperin/'>linkedin.com/in/gustavoaperin</a> · <a href='https://github.com/Bobagi'>github.com/Bobagi</a> · <a href='https://bobagi.space'>bobagi.space</a></div>"
    b+=f"<h2>{h[0]}</h2><p>{d['res']}</p><h2>{h[1]}</h2>"
    for t,w,ls in d['exp']: b+=f"<h3>{t}<span>{w}</span></h3><ul>"+''.join(f'<li>{x}</li>' for x in ls)+'</ul>'
    b+=f"<h2>{h[2]}</h2>"+''.join(f'<p><b>{a}:</b> {x}</p>' for a,x in d['sk'])
    b+=f"<h2>{h[3]}</h2>"+''.join(f"<p><b>{n}</b>: {x} <a href='https://{u}'>{u}</a></p>" for n,x,u in d['pr'])
    b+=f"<h2>{h[4]}</h2>"+''.join(f'<p>{x}</p>' for x in d['ed'])
    f=f'gustavo-antonio-perin-cv-{l}'
    open(f'{TMP}/{f}.html','w').write(f"<!DOCTYPE html><html lang={'pt-BR' if l=='pt' else 'en'}><head><meta charset=utf-8><title>Gustavo Antonio Perin · CV</title><style>{CSS}</style></head><body>{b}</body></html>")
    subprocess.run([B,'--no-sandbox',f'--user-data-dir={TMP}/prof_{l}','--no-pdf-header-footer',f'--print-to-pdf={OUT}/{f}.pdf',f'file://{TMP}/{f}.html'],timeout=40,capture_output=True)
    p=open(OUT/(f+'.pdf'),'rb').read()
    return l,len(p),'pages',p.count(b'/Type /Page')-p.count(b'/Type /Pages')
with cf.ThreadPoolExecutor() as e: print(*e.map(go,D))
