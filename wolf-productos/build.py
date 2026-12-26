items=[
 ("p01","Huger","Pre-entreno","Huger.","Integralmedica · sabor Bubble Gum.<br><b>200 mg de cafeína, 2 g de beta-alanina y 2 g de arginina.</b>"),
 ("p02","","Resveratrol","y NAD.","Resveratrol 500 de Star Nutrition<br><b>y NAD de Gold Nutrition, en cápsulas.</b>"),
 ("p03","","Yoga","Proyec.","Mat Pro de PVC y bloques de yoga.<br><b>Para entrenar en casa o en clase.</b>"),
 ("p04","","Pre-entreno","Psychotic.","Insane Labz · sabor uva.<br><b>35 servicios.</b>"),
 ("p05","","Vitamina","K2 + D3.","Innova Naturals · 30 cápsulas.<br><b>K2 100 mcg y D3 4000 UI.</b>"),
 ("p06","","Vitaminas","y minerales.","Magnesio, B12, vitamina C, K2 + D3<br><b>y colágeno Beauty de Ultrapure.</b>"),
 ("p07","","Proteínas","para elegir.","Vegetal, isolate y whey.<br><b>Gold Nutrition, Hoch y Xtrenght.</b>"),
 ("p08","","Shakers","Everlast.","Con compartimento abajo.<br><b>Elegí tu color.</b>"),
 ("p09","","Animal","Pak.","Multivitamínico de Universal.<br><b>44 packs.</b>"),
 ("p10","","Omega 3","Fish Oil.","Nucleo Fit · 60 cápsulas.<br><b>600 mg: EPA 360 mg y DHA 240 mg.</b>"),
 ("p11","","Multivitamin","Complex.","Hoch Sport · vitaminas y minerales.<br><b>60 cápsulas.</b>"),
]
css='''<style>
:root{--lime:#D9DF58;--white:#F5F3EA;--ink:#1d1d16}
*{margin:0;padding:0;box-sizing:border-box}
body{background:#666;font-family:"Inter",sans-serif}
.story{width:1080px;height:1920px;position:relative;overflow:hidden;background:#151513;margin-bottom:40px;color:var(--white)}
.story.clear{background:transparent}
img.bg{position:absolute;left:0;width:1080px;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 300px)}
.dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,15,13,.9) 0%,rgba(15,15,13,.75) 28%,rgba(15,15,13,.15) 50%,rgba(15,15,13,.1) 100%)}
.txt{position:absolute;left:84px;right:84px;top:170px}
.pill{display:inline-block;background:var(--lime);color:var(--ink);font-weight:700;font-size:34px;padding:12px 24px;border-radius:14px}
h1{font-weight:700;font-size:118px;line-height:1.02;letter-spacing:-.035em;margin-top:24px;text-transform:uppercase}
h1 .l{color:var(--lime)}
p{font-size:38px;line-height:1.32;margin-top:30px}
p b{font-weight:700}
</style>'''
def section(id,img,l1,l2,sub,imgstyle,clear=False):
    bg='<div class="dim" style="background:linear-gradient(180deg,rgba(15,15,13,.88) 0%,rgba(15,15,13,.7) 25%,rgba(15,15,13,0) 42%)"></div>' if clear else f'<img class="bg" src="img/{img}.jpg" style="{imgstyle}"><div class="dim"></div>'
    return f'''<section class="story{' clear' if clear else ''}" id="{id}">{bg}
  <div class="txt"><span class="pill">10% OFF HOY</span><h1>{l1}<br><span class="l">{l2}</span></h1><p>{sub}</p></div></section>\n'''
body=''
for n,(img,_,l1,l2,sub) in enumerate(items,1):
    st='height:1920px;top:150px;object-fit:cover' if img=='p02' else 'bottom:0'
    body+=section(f's{n}',img,l1,l2,sub,st)
body+=section('s12','',"Creatina","y colágeno.","Creatina monohidrato de Star Nutrition<br><b>y colágeno Beauty de Eudaplen.</b>",'',clear=True)
open('wolf-productos/historias.html','w').write('<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Productos Wolf</title>'+css+'</head><body>\n'+body+'</body></html>')
