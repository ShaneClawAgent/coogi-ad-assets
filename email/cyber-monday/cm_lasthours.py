import sys
sys.path.insert(0,'/home/claude/reels')
from reel import *
exec(open('cm4.py').read().split("OUT='/mnt/user-data/outputs/'")[0])
src=open('cm_email4.py').read()
exec('def strip'+src.split('def strip')[1].split('\nstrip(')[0])
OUT='/mnt/user-data/outputs/'; D='/home/claude/coogi-ad-assets/email/cyber-monday/'
# push
def push(photos,tag):
    S=2; W_,H_=900*S,600*S
    f=Image.new('RGB',(W_,H_),BG); grid(f,60); d=ImageDraw.Draw(f)
    px0=560*S; g=5*S; pw=(W_-px0-g)//2
    for i,(n,cx,t,b) in enumerate(photos): f.paste(photo(n,pw,H_,cx,t,b,1.0),(px0+i*(pw+g),0))
    d.rectangle((px0-8*S,0,px0-1,H_),fill=LIME)
    x0=30*S; cw=px0-8*S-x0-28*S
    y=pill(f,d,x0,30*S,'CYBER MONDAY · ENDS TONIGHT',13*S)+10*S
    h1=fit('LAST',AB,cw,150*S,WH); f.paste(h1,(x0-3,y),h1); y+=h1.height+4*S
    h2=fit('HOURS',AB,cw,150*S,LIME); f.paste(h2,(x0-3,y),h2); y+=h2.height+16*S
    grid4(f,d,x0,y,cw,H_-30*S-y,8*S)
    out=OUT+f'tapcart/coogi-cyber-monday-last-hours-push-{tag}-900x600.jpg'
    f.resize((900,600),Image.LANCZOS).save(out,quality=93); f.resize((300,200),Image.LANCZOS).save(out.replace('900x600','300x200'),quality=93); return out
a=push([('womens-longsleeve-blue.jpg',0.5,0.27,0.92),('classic-crewneck-night.jpg',0.5,0.17,0.89)],'a')
# email hero
W_=1200; ph=620
tmp=Image.new('RGB',(W_,2600),BG); grid(tmp,60); d=ImageDraw.Draw(tmp)
g=8; pw=(W_-2*g)//3
PH=[('blue-hoodie-set-night.jpg',0.41,0.16,0.80),('womens-knit-tee.jpg',0.5,0.2,0.85),('tonal-navy-crewneck.jpg',0.47,0.2,0.8)]
for i,(n,cx,t,b) in enumerate(PH): tmp.paste(photo(n,pw,ph,cx,t,b,1.0),(i*(pw+g),0))
d.rectangle((0,ph,W_,ph+12),fill=LIME)
x0=60; cw=W_-120
y=pill(tmp,d,x0,ph+12+46,'CYBER MONDAY · ENDS AT MIDNIGHT PT',30)+24
h=fit('LAST HOURS',AB,cw,330,WH); tmp.paste(h,(x0-4,y),h); y+=h.height+14
h=fit('TO SAVE',AB,cw,330,LIME); tmp.paste(h,(x0-4,y),h); y+=h.height+26
s=fit('THE BIGGEST EVENT OF THE YEAR IS ALMOST OVER',INTER_B,cw,34,WH,5); tmp.paste(s,(x0,y),s); y+=s.height+36
grid4(tmp,d,x0,y,cw,440,16); y+=440+56
tmp.crop((0,0,W_,y)).save(D+'cmlh-hero.jpg',quality=91)
strip('cmlh-strip-ends.jpg',LIME,BG,'LAST HOURS','ALL 4 OFFERS END AT MIDNIGHT PT','womens-longsleeve-orange.jpg',(0.5,0.2,0.9),accent=BG)
hh=Image.open(D+'cmlh-hero.jpg'); st=Image.open(D+'cmlh-strip-ends.jpg'); p=Image.open(a)
S=Image.new('RGB',(1200+16+900,max(hh.height+st.height+8,600)),'white'); S.paste(hh,(0,0)); S.paste(st,(0,hh.height+8)); S.paste(p,(1216,0)); S.resize((S.width//2,S.height//2)).save('/tmp/lh.jpg',quality=88)
