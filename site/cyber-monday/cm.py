import sys
sys.path.insert(0,'/home/claude/reels')
from reel import *
AB=GF+'archivoblack/ArchivoBlack-Regular.ttf'
BG=(8,10,24); LIME=(198,255,0); COB=(31,75,255); GRID=(20,26,58)
def grid(f,step):
    d=ImageDraw.Draw(f)
    for x in range(0,f.width,step): d.line((x,0,x,f.height),fill=GRID,width=2)
    for y in range(0,f.height,step): d.line((0,y,f.width,y),fill=GRID,width=2)
def offer(f,d,x0,y,w,h,bg,tc,big,small):
    d.rectangle((x0,y,x0+w,y+h),fill=bg)
    b=fit(big,AB,w-60,int(h*0.5),tc); sm=fit(small,INTER_B,w-100,int(h*0.15),tc,4)
    tot=b.height+int(h*0.1)+sm.height; yy=y+(h-tot)//2
    f.paste(b,(x0+(w-b.width)//2,yy),b); f.paste(sm,(x0+(w-sm.width)//2,yy+b.height+int(h*0.1)),sm)
def pill(f,d,x0,y,s,size):
    t=text(s,INTER_B,size,BG,int(size*0.22)); pad=int(size*0.7)
    d.rectangle((x0,y,x0+t.width+2*pad,y+t.height+pad*2),fill=LIME); f.paste(t,(x0+pad,y+pad),t)
    return y+t.height+pad*2
# ---------------- desktop 2576x1449
W_,H_=2576,1449
f=Image.new('RGB',(W_,H_),BG); grid(f,92); d=ImageDraw.Draw(f)
PAN=[('blue-green-crewneck-vinyl.jpg',0.47,0.16,0.80),('womens-longsleeve-blue.jpg',0.5,0.27,0.92),('blue-hoodie-set-night.jpg',0.41,0.16,0.80)]
px0=1500; g=10; pw=(W_-px0-2*g)//3
for i,(n,cx,t,b) in enumerate(PAN): f.paste(photo(n,pw,H_,cx,t,b,1.0),(px0+i*(pw+g),0))
d.rectangle((px0-14,0,px0-1,H_),fill=LIME)
x0=150; cw=px0-14-x0-120
y=pill(f,d,x0,330,'NO CODE NEEDED',34)+34
h=fit('CYBER',AB,cw,400,WH); f.paste(h,(x0-6,y),h); y+=h.height+18
h=fit('MONDAY',AB,cw,400,LIME); f.paste(h,(x0-6,y),h); y+=h.height+48
bw=(cw-20)//2; bh=H_-110-y
offer(f,d,x0,y,bw,bh,WH,BG,'25% OFF','EVERYTHING'); offer(f,d,x0+bw+20,y,bw,bh,COB,WH,'UP TO 45% OFF','SALE SECTION ITEMS')
f.save('/mnt/user-data/outputs/coogi-cyber-monday-desktop.jpg',quality=92)
# ---------------- mobile 1080x1920
W_,H_=1080,1920
f=Image.new('RGB',(W_,H_),BG); grid(f,90); d=ImageDraw.Draw(f)
g=8; pw=(W_-2*g)//3; ph=640
top=PAN; bot=[('classic-crewneck-night.jpg',0.5,0.2,0.92),('womens-knit-tee.jpg',0.5,0.2,0.85),('tonal-navy-crewneck.jpg',0.47,0.2,0.8)]
for i,(n,cx,t,b) in enumerate(top): f.paste(photo(n,pw,ph,cx,t,b,1.0),(i*(pw+g),0))
bh2=420
for i,(n,cx,t,b) in enumerate(bot): f.paste(photo(n,pw,bh2,cx,t,b,1.0),(i*(pw+g),H_-bh2))
d.rectangle((0,ph,W_,ph+12),fill=LIME); d.rectangle((0,H_-bh2-12,W_,H_-bh2),fill=LIME)
x0=112; cw=856
y=pill(f,d,x0,ph+12+50,'NO CODE NEEDED',28)+26
h=fit('CYBER',AB,cw,300,WH); f.paste(h,(x0-4,y),h); y+=h.height+12
h=fit('MONDAY',AB,cw,300,LIME); f.paste(h,(x0-4,y),h); y+=h.height+34
bh=(H_-bh2-12-50-y-16)//2
offer(f,d,x0,y,cw,bh,WH,BG,'25% OFF','EVERYTHING'); offer(f,d,x0,y+bh+16,cw,bh,COB,WH,'UP TO 45% OFF','SALE SECTION ITEMS')
print(y,bh)
f.save('/mnt/user-data/outputs/coogi-cyber-monday-mobile.jpg',quality=92)
