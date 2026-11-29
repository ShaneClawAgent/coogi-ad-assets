import sys
sys.path.insert(0,'/home/claude/reels')
from reel import *
exec(open('cm.py').read().split('# ---------------- desktop')[0].split("from reel import *")[1])
def offer2(f,d,x0,y,w,h,bg,tc,big,small,outline=False):
    if outline: d.rectangle((x0,y,x0+w,y+h),outline=WH,width=max(3,h//50))
    else: d.rectangle((x0,y,x0+w,y+h),fill=bg)
    b=fit(big,AB,w-int(w*0.12),int(h*0.42),tc); sm=fit(small,INTER_B,w-int(w*0.14),int(h*0.13),tc,max(2,h//60))
    tot=b.height+int(h*0.1)+sm.height; yy=y+(h-tot)//2
    f.paste(b,(x0+(w-b.width)//2,yy),b); f.paste(sm,(x0+(w-sm.width)//2,yy+b.height+int(h*0.1)),sm)
OFFS=[(WH,BG,'25% OFF','EVERYTHING',False),(COB,WH,'UP TO 45% OFF','SALE SECTION ITEMS',False),(LIME,BG,'2X','REWARD POINTS',False),(BG,WH,'FREE','MYSTERY GIFT',True)]
def grid4(f,d,x0,y,w,h,g):
    bw=(w-g)//2; bh=(h-g)//2
    for i,(bg,tc,big,small,ol) in enumerate(OFFS): offer2(f,d,x0+(i%2)*(bw+g),y+(i//2)*(bh+g),bw,bh,bg,tc,big,small,ol)
P3=[('blue-green-crewneck-vinyl.jpg',0.47,0.16,0.80),('womens-longsleeve-blue.jpg',0.5,0.27,0.92),('blue-hoodie-set-night.jpg',0.41,0.16,0.80)]
B3=[('classic-crewneck-night.jpg',0.5,0.2,0.92),('womens-knit-tee.jpg',0.5,0.2,0.85),('tonal-navy-crewneck.jpg',0.47,0.2,0.8)]
OUT='/mnt/user-data/outputs/'
# ---- site desktop
W_,H_=2576,1449
f=Image.new('RGB',(W_,H_),BG); grid(f,92); d=ImageDraw.Draw(f)
px0=1500; g=10; pw=(W_-px0-2*g)//3
for i,(n,cx,t,b) in enumerate(P3): f.paste(photo(n,pw,H_,cx,t,b,1.0),(px0+i*(pw+g),0))
d.rectangle((px0-14,0,px0-1,H_),fill=LIME)
x0=150; cw=px0-14-x0-120
y=pill(f,d,x0,300,'NO CODE NEEDED',32)+26
h=fit('CYBER MONDAY',AB,cw,400,WH)
h1=fit('CYBER',AB,cw,235,WH); f.paste(h1,(x0-6,y),h1); y+=h1.height+14
h2=fit('MONDAY',AB,cw,235,LIME); f.paste(h2,(x0-6,y),h2); y+=h2.height+40
grid4(f,d,x0,y,cw,H_-90-y,18)
f.save(OUT+'coogi-cyber-monday-4offer-desktop.jpg',quality=92)
# ---- tall (site mobile 1080x1920, tapcart 750x1333 from same layout)
def tall(W_,H_):
    s=W_/1080
    f=Image.new('RGB',(W_,H_),BG); grid(f,int(90*s)); d=ImageDraw.Draw(f)
    g=int(8*s); pw=(W_-2*g)//3; ph=int(500*s); bh2=int(330*s)
    for i,(n,cx,t,b) in enumerate(P3): f.paste(photo(n,pw,ph,cx,t,b,1.0),(i*(pw+g),0))
    for i,(n,cx,t,b) in enumerate(B3): f.paste(photo(n,pw,bh2,cx,t,b,1.0),(i*(pw+g),H_-bh2))
    lb=int(12*s); d.rectangle((0,ph,W_,ph+lb),fill=LIME); d.rectangle((0,H_-bh2-lb,W_,H_-bh2),fill=LIME)
    x0=int(112*s); cw=int(856*s)
    y=pill(f,d,x0,ph+lb+int(40*s),'NO CODE NEEDED',int(26*s))+int(20*s)
    h1=fit('CYBER',AB,cw,int(250*s),WH); f.paste(h1,(x0-3,y),h1); y+=h1.height+int(10*s)
    h2=fit('MONDAY',AB,cw,int(250*s),LIME); f.paste(h2,(x0-3,y),h2); y+=h2.height+int(30*s)
    grid4(f,d,x0,y,cw,H_-bh2-lb-int(40*s)-y,int(14*s))
    return f
tall(1080,1920).save(OUT+'coogi-cyber-monday-4offer-mobile.jpg',quality=92)
tall(1500,2666).resize((750,1333),Image.LANCZOS).save(OUT+'tapcart/coogi-cyber-monday-4offer-banner-750x1333.jpg',quality=93)
# ---- push 900x600
S=2; W_,H_=900*S,600*S
f=Image.new('RGB',(W_,H_),BG); grid(f,60); d=ImageDraw.Draw(f)
px0=560*S; g=5*S; pw=(W_-px0-g)//2
for i,(n,cx,t,b) in enumerate([P3[0],P3[2]]): f.paste(photo(n,pw,H_,cx,t,b,1.0),(px0+i*(pw+g),0))
d.rectangle((px0-8*S,0,px0-1,H_),fill=LIME)
x0=30*S; cw=px0-8*S-x0-28*S
y=pill(f,d,x0,36*S,'NO CODE NEEDED',14*S)+12*S
h1=fit('CYBER',AB,cw,150*S,WH); f.paste(h1,(x0-3,y),h1); y+=h1.height+6*S
h2=fit('MONDAY',AB,cw,150*S,LIME); f.paste(h2,(x0-3,y),h2); y+=h2.height+18*S
grid4(f,d,x0,y,cw,H_-32*S-y,8*S)
out=OUT+'tapcart/coogi-cyber-monday-4offer-push-900x600.jpg'
f.resize((900,600),Image.LANCZOS).save(out,quality=93); f.resize((300,200),Image.LANCZOS).save(out.replace('900x600','300x200'),quality=93)
# sheet
a=Image.open(OUT+'coogi-cyber-monday-4offer-desktop.jpg').resize((1100,619)); b=Image.open(OUT+'coogi-cyber-monday-4offer-mobile.jpg').resize((348,619)); c=Image.open(out).resize((928,619))
Sh=Image.new('RGB',(1100+348+928+20,619),'white'); Sh.paste(a,(0,0)); Sh.paste(b,(1110,0)); Sh.paste(c,(1468,0)); Sh.save('/tmp/cm4.jpg',quality=88)
