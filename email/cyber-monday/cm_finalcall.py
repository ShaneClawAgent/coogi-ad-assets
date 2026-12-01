import sys
sys.path.insert(0,'/home/claude/reels')
from reel import *
exec(open('cm4.py').read().split("OUT='/mnt/user-data/outputs/'")[0])
src=open('cm_email4.py').read()
exec('def strip'+src.split('def strip')[1].split('\nstrip(')[0])
OUT='/mnt/user-data/outputs/'; D='/home/claude/coogi-ad-assets/email/cyber-monday/'
T3=[('classic-crewneck-night.jpg',0.5,0.17,0.89),('womens-longsleeve-orange.jpg',0.5,0.2,0.9),('blue-green-crewneck-vinyl.jpg',0.47,0.16,0.80)]
U3=[('blue-hoodie-set-night.jpg',0.41,0.16,0.80),('womens-knit-tee.jpg',0.5,0.2,0.85),('tonal-navy-crewneck.jpg',0.47,0.2,0.8)]
PILL='CYBER MONDAY · ENDS AT MIDNIGHT PT'
# push
S=2; W_,H_=900*S,600*S
f=Image.new('RGB',(W_,H_),BG); grid(f,60); d=ImageDraw.Draw(f)
px0=560*S; g=5*S; pw=(W_-px0-g)//2
for i,(n,cx,t,b) in enumerate([T3[2],T3[1]]): f.paste(photo(n,pw,H_,cx,t,b,1.0),(px0+i*(pw+g),0))
d.rectangle((px0-8*S,0,px0-1,H_),fill=LIME)
x0=30*S; cw=px0-8*S-x0-28*S
y=pill(f,d,x0,30*S,PILL,12*S)+10*S
h1=fit('FINAL',AB,cw,150*S,WH); f.paste(h1,(x0-3,y),h1); y+=h1.height+4*S
h2=fit('CALL',AB,cw,150*S,LIME); f.paste(h2,(x0-3,y),h2); y+=h2.height+16*S
grid4(f,d,x0,y,cw,H_-30*S-y,8*S)
p=OUT+'tapcart/coogi-cyber-monday-final-call-push-900x600.jpg'
f.resize((900,600),Image.LANCZOS).save(p,quality=93); f.resize((300,200),Image.LANCZOS).save(p.replace('900x600','300x200'),quality=93)
# tapcart tall banner
def tall(W_,H_):
    s=W_/1080
    f=Image.new('RGB',(W_,H_),BG); grid(f,int(90*s)); d=ImageDraw.Draw(f)
    g=int(8*s); pw=(W_-2*g)//3; ph=int(500*s); bh2=int(330*s)
    for i,(n,cx,t,b) in enumerate(T3): f.paste(photo(n,pw,ph,cx,t,b,1.0),(i*(pw+g),0))
    for i,(n,cx,t,b) in enumerate(U3): f.paste(photo(n,pw,bh2,cx,t,b,1.0),(i*(pw+g),H_-bh2))
    lb=int(12*s); d.rectangle((0,ph,W_,ph+lb),fill=LIME); d.rectangle((0,H_-bh2-lb,W_,H_-bh2),fill=LIME)
    x0=int(112*s); cw=int(856*s)
    y=pill(f,d,x0,ph+lb+int(40*s),PILL,int(24*s))+int(20*s)
    h1=fit('FINAL',AB,cw,int(250*s),WH); f.paste(h1,(x0-3,y),h1); y+=h1.height+int(10*s)
    h2=fit('CALL',AB,cw,int(250*s),LIME); f.paste(h2,(x0-3,y),h2); y+=h2.height+int(30*s)
    grid4(f,d,x0,y,cw,H_-bh2-lb-int(40*s)-y,int(14*s))
    return f
b=OUT+'tapcart/coogi-cyber-monday-final-call-banner-750x1333.jpg'
tall(1500,2666).resize((750,1333),Image.LANCZOS).save(b,quality=93)
# short tapcart banner 750x531
S=2; W_,H_=750*S,531*S
f=Image.new('RGB',(W_,H_),BG); grid(f,60); d=ImageDraw.Draw(f)
px0=520*S; pw=W_-px0
n,cx,t,b_=T3[2]; f.paste(photo(n,pw,H_,cx,t,b_,1.0),(px0,0))
d.rectangle((px0-8*S,0,px0-1,H_),fill=LIME)
x0=26*S; cw=px0-8*S-x0-24*S
y=pill(f,d,x0,24*S,PILL,11*S)+8*S
h1=fit('FINAL CALL',AB,cw,120*S,WH); f.paste(h1,(x0-3,y),h1); y+=h1.height+14*S
grid4(f,d,x0,y,cw,H_-24*S-y,7*S)
b2=OUT+'tapcart/coogi-cyber-monday-final-call-banner-750x531.jpg'
f.resize((750,531),Image.LANCZOS).save(b2,quality=93)
# email hero
W_=1200; ph=620
tmp=Image.new('RGB',(W_,2600),BG); grid(tmp,60); d=ImageDraw.Draw(tmp)
g=8; pw=(W_-2*g)//3
for i,(n,cx,t,b_) in enumerate(T3): tmp.paste(photo(n,pw,ph,cx,t,b_,1.0),(i*(pw+g),0))
d.rectangle((0,ph,W_,ph+12),fill=LIME)
x0=60; cw=W_-120
y=pill(tmp,d,x0,ph+12+46,PILL,30)+24
h=fit('FINAL CALL',AB,cw,330,WH); tmp.paste(h,(x0-4,y),h); y+=h.height+14
h=fit("DON'T MISS OUT",AB,cw,330,LIME); tmp.paste(h,(x0-4,y),h); y+=h.height+26
s=fit('LAST CHANCE TO SAVE ON THE BIGGEST EVENT OF THE YEAR',INTER_B,cw,34,WH,5); tmp.paste(s,(x0,y),s); y+=s.height+36
grid4(tmp,d,x0,y,cw,440,16); y+=440+56
tmp.crop((0,0,W_,y)).save(D+'cmfc-hero.jpg',quality=91)
strip('cmfc-strip-ends.jpg',LIME,BG,'FINAL CALL','ALL 4 OFFERS END AT MIDNIGHT PT','camo-hoodie.jpg',(0.5,0.16,0.9),accent=BG)
hh=Image.open(D+'cmfc-hero.jpg'); st=Image.open(D+'cmfc-strip-ends.jpg')
S_=Image.new('RGB',(1200+16+900+16+750,max(hh.height+st.height+8,1333+16+600)),'white'); S_.paste(hh,(0,0)); S_.paste(st,(0,hh.height+8)); S_.paste(Image.open(p),(1216,0)); S_.paste(Image.open(b2),(1216,616)); S_.paste(Image.open(b),(2132,0))
S_.resize((S_.width*2//5,S_.height*2//5)).save('/tmp/fc.jpg',quality=88)
