import sys,json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT=sys.argv[1]
ANTON="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
MONT="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
def mf(s,w=700):
    f=ImageFont.truetype(MONT,int(s)); f.set_variation_by_axes([w]); return f
def af(s): return ImageFont.truetype(ANTON,int(s))
CREAM=(244,242,238); BLACK=(12,12,12); GOLD=(214,170,60); YEL=(250,200,20); WHITE=(255,255,255)
def tw(d,t,f,s=0): return sum(d.textlength(c,font=f)+s for c in t)-s
def ctr(d,t,f,cx,y,fill,s=0):
    x=cx-tw(d,t,f,s)/2
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+s
front=Image.open('/mnt/user-data/uploads/4c3f041c-image.jpg').convert('RGB')
from PIL import ImageChops as _IC
_bb=_IC.difference(front,Image.new('RGB',front.size,(255,255,255))).convert('L').point(lambda v:255 if v>18 else 0).getbbox()
frontc=front.crop(_bb)
def card(W,H,k=1.0):
    """returns RGBA card with transparent hole for the back tile, and hole box"""
    c=Image.new('RGBA',(W,H),CREAM+(255,)); d=ImageDraw.Draw(c)
    barh=int(H*0.165); title_y=int(H*0.035); ts=int(H*0.085)
    ctr(d,"FRONT & BACK.",af(ts),W/2,title_y,BLACK)
    m=int(W*0.022); gap=int(W*0.012); ty=int(H*0.165); th=H-barh-ty-int(H*0.012); twd=(W-2*m-gap)//2
    # front tile (white bg, contain)
    t=Image.new('RGB',(twd,th),WHITE); r=min(twd*0.94/frontc.width,th*0.80/frontc.height)
    f=frontc.resize((int(frontc.width*r),int(frontc.height*r)),Image.LANCZOS); t.paste(f,((twd-f.width)//2,int((th-f.height)*0.42))); c.paste(t,(m,ty))
    hx=m+twd+gap; hole=(hx,ty,hx+twd,ty+th)
    d.rectangle(hole,fill=(0,0,0,0))
    # chips
    cf=mf(H*0.021,800)
    for lab,cx in (("FRONT",m+twd/2),("BACK",hx+twd/2)):
        w=tw(d,lab,cf,2)+int(W*0.03); h=int(H*0.036); y=ty+th-h-int(H*0.02)
        d.rectangle((cx-w/2,y,cx+w/2,y+h),fill=BLACK+(255,)); ctr(d,lab,cf,cx,y+h*0.2,WHITE,2)
    d.rectangle((0,H-barh,W,H),fill=BLACK+(255,))
    ctr(d,"SHOP THE LAND",af(H*0.075),W/2,H-barh+int(barh*0.10),WHITE)
    ctr(d,"COOGI  ·  SINCE 1969",mf(H*0.017,700),W/2,H-barh+int(barh*0.72),GOLD,4)
    return c,hole
# 1:1
c,hole=card(1080,1080); c.save(OUT+'/land_twoup_1x1_overlay.png')
meta={'sq':{'w':1080,'h':1080,'hole':hole}}
# 9:16
W,H=1080,1920
bg=front.resize((1920,1920),Image.LANCZOS).crop((420,0,1500,1920)).filter(ImageFilter.GaussianBlur(40))
bg=Image.blend(bg,Image.new('RGB',(W,H),(20,20,20)),0.62).convert('RGBA'); d=ImageDraw.Draw(bg)
dots=[(0,160,222),(245,130,32),(76,175,80),(250,200,20),(229,57,53)]
for i,col in enumerate(dots): d.ellipse((W/2-80+i*36,118,W/2-80+i*36+26,144),fill=col)
ctr(d,"COOGI  ·  SINCE 1969  ·  COOGI.COM",mf(27,700),W/2,176,WHITE,5)
cw,chh=1016,1270; cx0=(W-cw)//2; cy0=262
cc,h2=card(cw,chh)
mask=Image.new('L',(cw,chh),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,cw,chh),radius=28,fill=255)
a=cc.split()[3]; from PIL import ImageChops
cc.putalpha(ImageChops.multiply(a,mask))
# everything under the hole must be transparent in final overlay: cut bg there too
hole2=(cx0+h2[0],cy0+h2[1],cx0+h2[2],cy0+h2[3])
ImageDraw.Draw(bg).rectangle(hole2,fill=(0,0,0,0))
bg.alpha_composite(cc,(cx0,cy0))
d=ImageDraw.Draw(bg)
pf=af(60); t="SHOP NOW  →"; pw=int(d.textlength("SHOP NOW",font=pf))+150; ph=104; px=(W-pw)//2; py=1604
d.rounded_rectangle((px,py,px+pw,py+ph),radius=52,fill=YEL)
d.text((px+44,py+8),"SHOP NOW",font=pf,fill=BLACK)
ax=px+pw-86; ay=py+ph//2; d.line((ax,ay,ax+44,ay),fill=BLACK,width=8); d.polygon([(ax+44,ay-16),(ax+64,ay),(ax+44,ay+16)],fill=BLACK)
bg.save(OUT+'/land_twoup_9x16_overlay.png')
meta['st']={'w':W,'h':H,'hole':hole2}
json.dump(meta,open(OUT+'/meta.json','w')); print(meta)
# local preview with grey placeholder
for n in ('1x1','9x16'):
    o=Image.open(OUT+'/land_twoup_%s_overlay.png'%n); p=Image.new('RGB',o.size,(150,150,150)); p.paste(o,(0,0),o); p.save(OUT+'/prev_%s.jpg'%n,quality=85)
