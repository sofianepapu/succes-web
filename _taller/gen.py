import json,re,os
L='node_modules/lucide-static/icons/'
logo=json.load(open('web_logo.json'))['nav']
logoY=logo.replace('#F3EEE2','#0D0D0E').replace('#FFCC00','#0D0D0E').replace('stroke="#0D0D0E"','stroke="#FFCC00"')
def ic(n,s,c,w=1.6):
    t=open(L+n+'.svg').read();inner=re.search(r'<svg[^>]*>(.*)</svg>',t,re.S).group(1)
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>'
CSS='''@font-face{font-family:Archivo;src:url(../assets/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}@font-face{font-family:Manrope;src:url(../assets/manrope.woff2);font-weight:200 800}
*{box-sizing:border-box;margin:0}body{width:1080px}.s{width:1080px;height:1350px;position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:120px 84px 170px;font-family:Manrope;color:#f3eee2;background:radial-gradient(700px 500px at 50% 22%,#242427,transparent 70%),#0d0d0e}
.y{background:radial-gradient(700px 460px at 22% 8%,#ffe27a,transparent 70%),#fc0;color:#0d0d0e}.ball{position:absolute;border-radius:50%;background:radial-gradient(circle at 34% 28%,#56565c,#1b1b1e 42%,#0a0a0b 78%);box-shadow:0 34px 60px rgba(0,0,0,.42)}
.big{font:900 150px/.98 Archivo;font-stretch:122%;text-transform:uppercase;letter-spacing:-.01em;color:#fc0;white-space:nowrap}.y .big{color:#fc0;background:#0d0d0e;padding:.1em .22em .08em;transform:skewX(-7deg);margin:.12em 0}
.pre{font:700 62px/1.14 Manrope;text-wrap:balance;max-width:880px}.y .pre{font:900 82px/1.02 Archivo;font-stretch:115%;text-transform:uppercase}.post{font:600 46px/1.32 Manrope;color:#cfcbc1;text-wrap:balance;max-width:820px}.y .post{color:#0d0d0e;font-weight:700}
.disc{width:300px;height:300px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 34% 28%,#4b4b50,#1a1a1d 45%,#0b0b0c 80%);box-shadow:0 0 0 5px #fc0,0 40px 70px rgba(0,0,0,.6);position:relative;margin-bottom:64px}.disc i{position:absolute;right:-14px;top:-6px;width:92px;height:92px;border-radius:50%;background:#fc0;color:#0d0d0e;font:900 50px/92px Archivo;font-style:normal}
.lg{position:absolute;left:0;right:0;bottom:66px;display:flex;justify-content:center}.lg svg.logo-m2{height:62px;width:auto}.sw{position:absolute;right:60px;bottom:74px}.pill{background:#fc0;color:#0d0d0e;border-radius:99px;font:800 48px Manrope;padding:28px 56px;margin-top:44px}.gap{height:34px}'''
def slide(d,i,n):
    if i==0:
        k,pre,big,post=d
        return f'<div class="s y"><div class="ball" style="width:250px;height:250px;right:-70px;top:-60px"></div><div class="ball" style="width:120px;height:120px;left:120px;top:130px"></div><div class="ball" style="width:190px;height:190px;left:-70px;bottom:120px"></div>{ic(k,150,"#0d0d0e",1.9)}<div class="gap"></div><div class="pre">{pre}</div><div class="big fit">{big}</div><div class="post" style="margin-top:22px">{post}</div><div class="lg">{logoY}</div><div class="sw">{ic("arrow-right",56,"#0d0d0e",2.4)}</div></div>'
    if i==n-1:
        k,pre,big,post,cta=d
        return f'<div class="s"><div class="ball" style="width:230px;height:230px;right:-80px;top:70px;box-shadow:0 0 0 5px #fc0"></div><div class="disc">{ic(k,140,"#fc0")}</div><div class="pre">{pre}</div><div class="big fit" style="margin:18px 0 20px">{big}</div><div class="post">{post}</div><div class="pill">{cta}</div><div class="lg">{logo}</div></div>'
    k,pre,big,post=d
    return f'<div class="s"><div class="disc">{ic(k,146,"#fc0")}<i>{i}</i></div><div class="pre">{pre}</div><div class="big fit" style="margin:18px 0 24px">{big}</div><div class="post">{post}</div><div class="lg">{logo}</div></div>'
C={
'maps':[('map-pin','5 errores en Google Maps que te dejan','sin clientes','Y se arreglan gratis. Desliza'),
('message-circle','Quien te lee ve un local que no','escucha','No contestas las reseñas, ni buenas ni malas.'),
('camera','La gente elige primero con los','ojos','Tus fotos son antiguas o las subió un cliente.'),
('clock','Quien se encuentra la persiana bajada no','vuelve','El horario de tu ficha no es el real.'),
('list','Google no sabe a quién','enseñarte','Te faltan la categoría, la carta o los servicios.'),
('star','«Gracias por su visita» no','convence','Contestas a todos lo mismo, copiado y pegado.'),
('gauge','¿Cuántos tienes tú?','Revísalo','Guarda este post y haz la auditoría gratis en 1 minuto.','Enlace en la bio')],
'unaestrella':[('star','Te han puesto','1 estrella','Contesta así y te hará ganar clientes. Desliza'),
('hand-heart','Aunque duela, primero','agradece','«Gracias por contárnoslo, Marta.»'),
('heart','No discutas.','Reconoce','«Sentimos que esperaras tanto el sábado.»'),
('target','Di qué vas a cambiar, solo si es','verdad','«Hemos puesto a una persona más en sala.»'),
('phone','Lo delicado, siempre en','privado','«Escríbenos y lo hablamos con calma.»'),
('eye','No contestas a esa persona. Contestas a','todos','A cada cliente que lea esa reseña mañana.'),
('bookmark','Para cuando te toque,','guárdalo','Tienes más ejemplos para copiar, por sectores y gratis.','Enlace en la bio')],
'tienda':[('shirt','5 errores que dejan tu Instagram','sin ventas','¿Cuántos tienes tú? Desliza'),
('tag','«Precio por privado». Quien tiene que preguntar, se','va','Pon el precio en la foto o en el texto.'),
('user','La prenda en percha no se vende.','Puesta, sí','Enséñala en una persona, aunque seas tú.'),
('ruler','Sin tallas ni medidas, hay','dudas','Y con dudas nadie compra.'),
('map-pin','Les gustas, pero no te','encuentran','Tu bio no dice dónde estás ni a qué hora abres.'),
('message-circle','Cada mensaje sin contestar era un','cliente','Responde el mismo día, aunque sea corto.'),
('send','¿Conoces a alguien con tienda?','Envíaselo','Y mira gratis cómo está tu negocio en 1 minuto.','Enlace en la bio')],
'plan':[('calendar','Tu contenido de 2027 en','4 pasos','Guárdalo y empieza esta semana. Desliza'),
('map-pin','Antes de publicar nada, arregla tu','ficha','Fotos, horario y servicios en Google.'),
('target','Habla siempre de','3 temas','Lo que vendes, cómo lo haces y quién lo hace.'),
('video','Graba todo el mes en','un día','Una tarde y una lista de planos: tienes para semanas.'),
('star','Cada semana, un rato para tus','reseñas','Es lo que lee la gente antes de ir.'),
('rocket','El año se gana en','enero','¿Prefieres que lo hagamos nosotros? Precio cerrado y sin permanencia.','Enlace en la bio')]}
H='<!doctype html><meta charset=utf-8><style>'+CSS+'</style>'
for k,v in C.items(): open(f'{k}.html','w').write(H+''.join(slide(d,i,len(v)) for i,d in enumerate(v)))
v=open('volvemos.html').read();
open('volvemos.html','w').write(v.replace('+8 AÑOS','DESDE 2019'))
json.dump({k:len(v) for k,v in C.items()},open('n.json','w'))
