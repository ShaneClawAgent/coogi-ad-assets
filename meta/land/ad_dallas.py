import sys
from PIL import Image, ImageDraw, ImageFont
OUT=sys.argv[1]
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
sp("GIFT THE DALLAS",mf(22,600),x0,162,RED,7)
af=ImageFont.truetype(ANTON,112)
for i,l in enumerate(["THE ONE","THEY'LL","WEAR."]): d.text((x0-4,196+i*104),l,font=af,fill=BLACK)
tile=(x0,548,1030,968); d.rectangle(tile,fill=(0,0,0,0))
d.text((x0,1000),"The Dallas Crewneck.",font=mf(29,500),fill=BLACK)
d.text((x0,1040),"Cable knit, signature color.",font=mf(29,500),fill=BLACK)
d.rectangle((x0,1102,1030,1190),fill=YEL)
sp("20% OFF",mf(27,800),x0+22,1113,BLACK,3); sp("SITEWIDE",mf(27,800),x0+22,1148,BLACK,3)
d.text((x0,1204),"Some exclusions apply. Ends Dec 24.",font=mf(17,500),fill=(90,90,90))
im.save(OUT+'/dallas_gift_4x5_overlay.png')
p=Image.new('RGB',(W,H),(150,150,150)); p.paste(im,(0,0),im); p.save(OUT+'/prev_dallas.jpg',quality=85)
