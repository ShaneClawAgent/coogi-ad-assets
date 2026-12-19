import sys
from PIL import Image, ImageDraw, ImageFont
OUT,slug,eyebrow,cap1,cap2=sys.argv[1:6]
ANTON="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
MONT="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
def mf(s,w=700):
    f=ImageFont.truetype(MONT,int(s)); f.set_variation_by_axes([w]); return f
CREAM=(244,242,238); BLACK=(12,12,12); RED=(200,16,46); YEL=(255,200,0)
W,H=1080,1350; PX=620
im=Image.new('RGBA',(W,H),CREAM+(255,)); d=ImageDraw.Draw(im)
d.rectangle((0,0,PX,H),fill=(0,0,0,0))
x0=670
def sp(t,f,x,y,fill,s):
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+s
es,esp=22,6
while sum(d.textlength(c,font=mf(es,600))+esp for c in eyebrow)-esp>360: es-=0.5; esp=max(3,esp-0.25)
sp(eyebrow,mf(es,600),x0,162,RED,esp)
af=ImageFont.truetype(ANTON,112)
for i,l in enumerate(["THE ONE","THEY'LL","WEAR."]): d.text((x0-4,196+i*104),l,font=af,fill=BLACK)
d.rectangle((x0,548,1030,968),fill=(0,0,0,0))
cs=29
while max(d.textlength(cap1,font=mf(cs,500)),d.textlength(cap2,font=mf(cs,500)))>360: cs-=0.5
d.text((x0,1000),cap1,font=mf(cs,500),fill=BLACK)
d.text((x0,1040),cap2,font=mf(cs,500),fill=BLACK)
d.rectangle((x0,1102,1030,1190),fill=YEL)
sp("FREE 2 DAY",mf(27,800),x0+22,1113,BLACK,3); sp("SHIPPING",mf(27,800),x0+22,1148,BLACK,3)
d.text((x0,1204),"On U.S. orders $400 and over.",font=mf(17,500),fill=(90,90,90))
im.save(OUT+'/%s_gift_4x5_overlay.png'%slug)
