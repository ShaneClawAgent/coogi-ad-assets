import sys
sys.path.insert(0,'/home/claude/reels')
from reel import *
OUT='/mnt/user-data/outputs/'
CREAM2=(240,232,216); GOLD=(214,176,92); INK=(14,14,14)
def ctext(f,im,cx,y): f.paste(im,(int(cx-im.width/2),int(y)),im); return y+im.height
# ================= B: editorial serif, dark
def B(W_,H_,mobile):
    f=Image.new('RGB',(W_,H_),INK); d=ImageDraw.Draw(f)
    if not mobile:
        fr=[('womens-longsleeve-blue.jpg',0.5,0.27,0.92),('tonal-navy-crewneck.jpg',0.47,0.2,0.8)]
        fw,fh=500,1120; xs=[1470,2010]; ys=[200,130]
        for (n,cx,t,b),x,y in zip(fr,xs,ys):
            d.rectangle((x-6,y-6,x+fw+5,y+fh+5),outline=GOLD,width=3); f.paste(photo(n,fw,fh,cx,t,b,1.0),(x,y))
        x0=170; y=290
        lab=text('THE CYBER MONDAY EDIT',INTER_M,34,GOLD,12); f.paste(lab,(x0,y),lab); y+=lab.height+40
        a=text('Cyber',CARDO,270,CREAM2); f.paste(a,(x0-8,y),a); y+=a.height+10
        b=text('Monday.',CARDO_I,270,GOLD); f.paste(b,(x0-8,y),b); y+=b.height+60
        d.line((x0,y,x0+1100,y),fill=(90,84,70),width=3); y+=50
        o=text('25% off everything',CARDO,104,CREAM2); f.paste(o,(x0,y),o); y+=o.height+26
        o=text('Up to 45% off sale section items',CARDO_I,66,CREAM2); f.paste(o,(x0,y),o); y+=o.height+44
        n=text('NO CODE NEEDED  ·  APPLIED AT CHECKOUT',INTER_M,28,(170,160,140),8); f.paste(n,(x0,y),n); print('B desk end',y+n.height)
    else:
        ph=600; f.paste(photo('womens-longsleeve-blue.jpg',W_,ph,0.5,0.3,0.72,1.0),(0,0))
        d.rectangle((0,ph,W_,ph+4),fill=GOLD)
        cx=W_/2; y=ph+56
        y=ctext(f,text('THE CYBER MONDAY EDIT',INTER_M,26,GOLD,10),cx,y)+26
        y=ctext(f,text('Cyber',CARDO,200,CREAM2),cx,y)+0
        y=ctext(f,text('Monday.',CARDO_I,200,GOLD),cx,y)+44
        d.line((cx-300,y,cx+300,y),fill=(90,84,70),width=3); y+=40
        y=ctext(f,text('25% off everything',CARDO,84,CREAM2),cx,y)+20
        y=ctext(f,fit('Up to 45% off sale section items',CARDO_I,860,56,CREAM2),cx,y)+34
        y=ctext(f,text('NO CODE NEEDED',INTER_M,24,(170,160,140),8),cx,y)
        print('B mobile text end',y)
        bh=H_-1600; g=8; pw=(W_-g)//2
        for i,(n,c,t,b) in enumerate([('tonal-navy-crewneck.jpg',0.47,0.2,0.62),('blue-green-crewneck-vinyl.jpg',0.47,0.16,0.6)]): f.paste(photo(n,pw,bh,c,t,b,1.0),(i*(pw+g),1600))
        d.rectangle((0,1596,W_,1600),fill=GOLD)
    return f
# ================= C: photo-led
def C(W_,H_,mobile):
    f=Image.new('RGB',(W_,H_),K)
    if not mobile:
        P=[('blue-hoodie-set-night.jpg',0.41,0.16,0.80),('blue-green-crewneck-vinyl.jpg',0.47,0.16,0.80),('womens-longsleeve-orange.jpg',0.5,0.2,0.85),('classic-crewneck-night.jpg',0.5,0.2,0.92)]
        g=8; pw=(W_-3*g)//4
        for i,(n,cx,t,b) in enumerate(P): f.paste(photo(n,pw,H_,cx,t,b,1.0),(i*(pw+g),0))
        f=Image.blend(f,Image.new('RGB',(W_,H_),K),0.52); d=ImageDraw.Draw(f); cx=W_/2
        y=330
        t=text('NO CODE NEEDED',INTER_B,36,WH,12); pad=26
        d.rectangle((cx-t.width/2-pad*1.6,y,cx+t.width/2+pad*1.6,y+t.height+pad*2),outline=WH,width=4); f.paste(t,(int(cx-t.width/2),y+pad),t); y+=t.height+pad*2+50
        y=ctext(f,fit('CYBER MONDAY',ANTON,2200,520,WH),cx,y)+60
        bw=1040; bh=190; gg=24
        for i,(bg,tc,s) in enumerate([(WH,K,'25% OFF EVERYTHING'),(R,WH,'UP TO 45% OFF SALE ITEMS')]):
            x=int(cx-bw-gg/2+i*(bw+gg)); d.rectangle((x,y,x+bw,y+bh),fill=bg)
            tx=fit(s,ANTON,bw-90,110,tc); f.paste(tx,(x+(bw-tx.width)//2,y+(bh-tx.height)//2),tx)
    else:
        P=[('blue-hoodie-set-night.jpg',0.41,0.16,0.80),('blue-green-crewneck-vinyl.jpg',0.47,0.16,0.80),('womens-longsleeve-orange.jpg',0.5,0.2,0.85),('classic-crewneck-night.jpg',0.5,0.2,0.92)]
        g=8; pw=(W_-g)//2; ph=(H_-g)//2
        for i,(n,cx,t,b) in enumerate(P): f.paste(photo(n,pw,ph,cx,t,b,1.0),((i%2)*(pw+g),(i//2)*(ph+g)))
        f=Image.blend(f,Image.new('RGB',(W_,H_),K),0.55); d=ImageDraw.Draw(f); cx=W_/2
        y=560
        t=text('NO CODE NEEDED',INTER_B,28,WH,10); pad=20
        d.rectangle((cx-t.width/2-pad*1.6,y,cx+t.width/2+pad*1.6,y+t.height+pad*2),outline=WH,width=3); f.paste(t,(int(cx-t.width/2),y+pad),t); y+=t.height+pad*2+36
        y=ctext(f,fit('CYBER',ANTON,856,420,WH),cx,y)+22
        y=ctext(f,fit('MONDAY',ANTON,856,420,WH),cx,y)+44
        bw=856; bh=140
        for bg,tc,s in [(WH,K,'25% OFF EVERYTHING'),(R,WH,'UP TO 45% OFF SALE ITEMS')]:
            x=int(cx-bw/2); d.rectangle((x,y,x+bw,y+bh),fill=bg)
            tx=fit(s,ANTON,bw-70,84,tc); f.paste(tx,(x+(bw-tx.width)//2,y+(bh-tx.height)//2),tx); y+=bh+14
        print('C mobile end',y)
    return f
for name,fn in [('b-editorial',B),('c-photo',C)]:
    fn(2576,1449,False).save(OUT+f'coogi-cyber-monday-{name}-desktop.jpg',quality=92)
    fn(1080,1920,True).save(OUT+f'coogi-cyber-monday-{name}-mobile.jpg',quality=92)
import shutil
shutil.copy(OUT+'coogi-cyber-monday-desktop.jpg',OUT+'coogi-cyber-monday-a-tech-desktop.jpg'); shutil.copy(OUT+'coogi-cyber-monday-mobile.jpg',OUT+'coogi-cyber-monday-a-tech-mobile.jpg')
# overview sheet
S=Image.new('RGB',(3*860+40,484+765+60),(40,40,40))
for i,n in enumerate(['a-tech','b-editorial','c-photo']):
    dsk=Image.open(OUT+f'coogi-cyber-monday-{n}-desktop.jpg').resize((860,484)); mb=Image.open(OUT+f'coogi-cyber-monday-{n}-mobile.jpg').resize((430,765))
    S.paste(dsk,(10+i*870,10)); S.paste(mb,(10+i*870+215,510))
S.save('/tmp/cm_sheet.jpg',quality=85)
