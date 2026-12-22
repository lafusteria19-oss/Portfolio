from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from html import escape
BASE=Path(__file__).parent
for n,f in [('I','inter-regular.ttf'),('B','inter-bold.ttf'),('M','manrope-bold.ttf')]:pdfmetrics.registerFont(TTFont(n,str(BASE/'assets'/f)))
W,H=A4;navy='#142D36';green='#10785F';muted='#526773'
for en in (0,1):
 tr=lambda es,eng:(es,eng)[en]
 out=BASE/'assets'/('CV_EN.pdf' if en else 'CV_ES.pdf');c=canvas.Canvas(str(out),pagesize=A4,pageCompression=1)
 c.setTitle(tr('Currículum profesional','Professional CV')+' | Joaquín Arredondo Pérez');c.setAuthor('Joaquín Arredondo Pérez')
 def txt(x,y,text,size=10,font='I',col=navy):
  c.setFillColor(HexColor(col));c.setFont(font,size);c.drawString(x,H-y-size,text)
 def p(x,y,text,w=515,size=10.4,font='I',col=navy,leading=14):
  st=ParagraphStyle('p',fontName=font,fontSize=size,leading=leading,textColor=HexColor(col));o=Paragraph(escape(text),st);_,height=o.wrap(w,H);o.drawOn(c,x,H-y-height);return y+height
 def sec(y,s):
  txt(40,y,s,10,'B',green);c.setStrokeColor(HexColor('#D6E0DF'));c.line(40,H-y-19,W-40,H-y-19);return y+24
 def job(y,name,date,body):
  txt(40,y,name,11,'B');y+=16;txt(40,y,date,9,'I',green);y+=14;return p(40,y,body,size=10,leading=13)+9
 c.setFillColor(HexColor(navy));c.rect(0,H-140,W,140,fill=1,stroke=0)
 txt(40,27,'Joaquín Arredondo Pérez',23,'M','#FFFFFF')
 txt(40,61,tr('Perfil comercial y digital | IA aplicada','Commercial & digital profile | Applied AI'),12,'B','#A5E0C3')
 txt(40,85,tr('La Nucía, Alicante, España','La Nucía, Alicante, Spain')+' · '+tr('Disponibilidad inmediata','Available immediately'),9,'I','#FFFFFF')
 txt(40,104,'joa.arredondo.09@gmail.com  ·  LinkedIn',9,'I','#FFFFFF')
 c.linkURL('mailto:joa.arredondo.09@gmail.com',(40,H-120,201,H-103),relative=0)
 c.linkURL('https://www.linkedin.com/in/joaqu%C3%ADn-a-19b937457/',(201,H-120,270,H-103),relative=0)
 y=154;y=sec(y,tr('PERFIL PROFESIONAL','PROFESSIONAL PROFILE'))
 y=p(40,y,tr('Estudiante de Actividades Comerciales con experiencia en ventas de entradas, promoción de eventos y atención al cliente. Desarrollo proyectos de comercio electrónico, asistentes de IA y una aplicación de gestión que utilizo en mi propia actividad comercial. Busco oportunidades junior compatibles con mis estudios, con preferencia por teletrabajo.','Commercial Activities student with hands-on ticket sales, event promotion and customer service experience. I develop e-commerce projects, AI assistants and a management app that I use in my own commercial work. Seeking junior opportunities compatible with my studies, preferably remote.'),size=10.2,leading=13.7)+14
 y=sec(y,tr('EXPERIENCIA','EXPERIENCE'))
 y=job(y,tr('KU Benidorm — Relaciones públicas y venta de entradas','KU Benidorm — Event promoter and ticket sales'),tr('Febrero 2026 – actualidad','February 2026 – present'),tr('Captación, promoción en redes sociales, contacto por WhatsApp, fidelización, venta de entradas y seguimiento. Uso personal de RRPP Manager.','Customer acquisition, social media promotion, WhatsApp communication, retention, ticket sales and tracking. Personal use of RRPP Manager.'))
 y=job(y,tr('Tot d’Animals — Dependiente en prácticas','Tot d’Animals — Retail assistant (vocational placement)'),tr('Mayo–junio 2026','May–June 2026'),tr('Atención y asesoramiento, reposición, stock, albaranes y apoyo en almacén.','Customer advice, replenishment, stock, delivery notes and warehouse support.'))
 y=job(y,tr('UNIDE — Ayudante de comercio','UNIDE — Store assistant (short-term)'),tr('Verano de 2026 · apoyo puntual','Summer 2026 · short-term support'),tr('Apoyo puntual a producción, colocación de pedidos y atención al cliente.','Short-term production support, organising orders and assisting customers.'))
 y=sec(y+2,tr('FORMACIÓN E IDIOMAS','EDUCATION AND LANGUAGES'))
 y=p(40,y,tr('Grado Medio en Actividades Comerciales — IES Pere Maria Orts i Bosch. En curso; finalización prevista 2027. ESO finalizada — IES La Nucía.','Intermediate vocational training in Commercial Activities — IES Pere Maria Orts i Bosch. In progress; expected completion 2027. Compulsory secondary education (ESO) completed — IES La Nucía.'),size=10.2,leading=13.5)+5
 y=p(40,y,tr('Español: nativo. Catalán: intermedio. Inglés: intermedio-alto autoevaluado; certificación A2.','Spanish: native. Catalan: intermediate. English: self-assessed upper intermediate; A2 certificate.'),size=10.2,leading=13.5)+12
 y=sec(y,tr('PROYECTOS Y COMPETENCIAS','PROJECTS AND SKILLS'))
 y=p(40,y,tr('RRPP Manager (en uso personal); Green-Tech (prototipo académico); GreenBot (en desarrollo); AI Prompt Architect (diseño finalizado); Software Development Architect (prototipo); Sarau (en desarrollo).','RRPP Manager (personal use); Green-Tech (academic prototype); GreenBot (in development); AI Prompt Architect (design completed); Software Development Architect (prototype); Sarau (in development).'),size=10.2,leading=13.5)+5
 y=p(40,y,tr('Ventas, atención al cliente, marketing en redes sociales, WordPress, WooCommerce, Canva, Word, Excel, IA generativa, diseño de prompts y automatización asistida.','Sales, customer service, social media marketing, WordPress, WooCommerce, Canva, Word, Excel, generative AI, prompt engineering and AI-assisted automation.'),size=10.2,leading=13.5)
 assert y<H-42,(out,y)
 txt(40,H-29,tr('Versión pública de portafolio · diciembre 2026','Public portfolio version · December 2026'),8,'I',muted);c.showPage();c.save()
 print(out,y)
