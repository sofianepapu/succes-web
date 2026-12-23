import json
src=open('gen.py').read().split("C={")[0];exec(src)
R={
'r_resenas':[('star','¿Tienes un','4,2','en Google?',2),('trending-up','Para llegar a','4,5','con 180 reseñas necesitas…',2),('star','','#108','reseñas de 5 estrellas',3),('thumbs-down','Y una sola de 1 estrella','cuesta 4','reseñas nuevas de 5 estrellas',2.5),('calculator','Haz la cuenta de tu negocio','gratis','Enlace en la bio',3)],
'r_movil':[('smartphone','4 trucos para grabar mejor con el','móvil','',2),('sparkles','Limpia la','lente','Es gratis y se nota muchísimo',2),('sun','La luz, siempre','delante','Nunca detrás de la persona',2),('timer','Clips de','3 a 5 s','Sin mover la cámara a lo loco',2),('zap','Lo mejor, en el segundo','uno','Si no engancha ahí, ya se han ido',2.5),('bookmark','Para tu próxima grabación,','guárdalo','',2.5)],
'r_cliente':[('door-open','Esto hace tu cliente antes de','entrar','en tu local',2.5),('search','Te','busca','en Google Maps',1.5),('star','Mira tu','nota','',1.5),('thumbs-down','Abre las','malas','Siempre las malas',2),('message-circle','Y mira si','contestas','',2),('store','Si no contestas, se va','al lado','',2.5),('gauge','¿Cómo te ve a ti?','Míralo','Gratis. Enlace en la bio',3)]}
X='''.r{width:1080px;height:1920px;position:relative;overflow:hidden;background:#0d0d0e}.sc{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:200px 90px 420px;font-family:Manrope;color:#f3eee2;background:radial-gradient(900px 700px at 50% 32%,#29292d,transparent 70%),#0d0d0e}.sc.y{background:radial-gradient(800px 600px at 22% 14%,#ffe27a,transparent 70%),#fc0;color:#0d0d0e}.sc .disc{width:350px;height:350px;margin-bottom:70px}.sc .pre{font:800 78px/1.1 Manrope;max-width:900px}.sc.y .pre{font:900 88px/1.03 Archivo;font-stretch:115%}.sc .post{font-size:54px;max-width:860px}.sc .big{margin:26px 0 30px}.r .lg{bottom:330px}.r .lg svg.logo-m2{height:78px}'''
for k,S in R.items():
    h=H if 0 else '<!doctype html><meta charset=utf-8><style>'+CSS+X+'</style><div class="r">'
    for i,(ico,pre,big,post,d) in enumerate(S):
        y=i==0 or i==len(S)-1
        h+=f'<div class="sc {"y" if y else ""}" data-d="{d}"><div class="disc a">{ic(ico,170,"#fc0")}</div><div class="pre a">{pre}</div><div class="big fit a" data-n="{big[1:] if big[0]=="#" else ""}">{big.strip("#")}</div><div class="post a">{post}</div><div class="lg">{logoY if y else logo}</div></div>'
    h+='''</div><script>
const S=[...document.querySelectorAll('.sc')];let T=0;S.forEach(s=>{s.t0=T;T+=+s.dataset.d});window.TOTAL=T;
const back=x=>{x=Math.min(1,Math.max(0,x));const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},out=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);
window.fit=()=>document.querySelectorAll('.fit').forEach(e=>{let s=230;e.style.fontSize=s+'px';while(e.offsetWidth>900&&s>70){s-=4;e.style.fontSize=s+'px'}});
window.render=t=>{S.forEach((s,i)=>{const l=t-s.t0,on=l>=0&&l<+s.dataset.d+.34;s.style.visibility=on?'visible':'hidden';s.style.zIndex=i;if(!on)return;
 const w=i?out(l/.34):1;s.style.clipPath=w<1?`circle(${w*1300}px at 50% 42%)`:'none';
 s.querySelectorAll('.a').forEach((e,j)=>{const q=i?back((l-.06-j*.09)/.38):1;const y=e.classList.contains('fit')&&s.classList.contains('y');e.style.opacity=i?out((l-.04-j*.09)/.2):1;e.style.transform=(j===0?`translateY(${Math.sin(t*2.4)*10}px) `:'')+`scale(${.55+.45*q+ (e.classList.contains('fit')?Math.min(l,4)*.012:0)})`+(y?' skewX(-7deg)':'')});
 const n=s.querySelector('[data-n]:not([data-n=""])');if(n){n.textContent=Math.round(+n.dataset.n*out((l-.15)/1.5))}})};
</script>'''
    open(k+'.html','w').write(h)
