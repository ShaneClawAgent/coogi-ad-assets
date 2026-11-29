import sys
sys.path.insert(0,'/home/claude/reels')
from reel import *
exec(open('cm4.py').read().split("OUT='/mnt/user-data/outputs/'")[0])
D='/home/claude/coogi-ad-assets/email/cyber-monday/'
W_=1200
# 1 hero
ph=600
tmp=Image.new('RGB',(W_,2400),BG); grid(tmp,60); d=ImageDraw.Draw(tmp)
g=8; pw=(W_-2*g)//3
for i,(n,cx,t,b) in enumerate(P3): tmp.paste(photo(n,pw,ph,cx,t,b,1.0),(i*(pw+g),0))
d.rectangle((0,ph,W_,ph+12),fill=LIME)
x0=60; cw=W_-120
y=pill(tmp,d,x0,ph+12+46,'STARTS NOW · NO CODE NEEDED',30)+24
h=fit('CYBER',AB,cw,330,WH); tmp.paste(h,(x0-4,y),h); y+=h.height+12
h=fit('MONDAY',AB,cw,330,LIME); tmp.paste(h,(x0-4,y),h); y+=h.height+36
grid4(tmp,d,x0,y,cw,440,16); y+=440+56
tmp.crop((0,0,W_,y)).save(D+'cm4-hero.jpg',quality=91); print('hero',y)
# 2 shop tiles (two separate images 596 wide)
def tile(name,cx,top,bot,label,fn,bg,tc):
    w,h=596,760
    f=Image.new('RGB',(w,h),BG); d=ImageDraw.Draw(f)
    f.paste(photo(name,w,h-130,cx,top,bot,1.0),(0,0))
    d.rectangle((0,h-130,w,h),fill=bg)
    t=fit(label,AB,w-80,64,tc); f.paste(t,((w-t.width)//2,h-130+(130-t.height)//2),t)
    f.save(D+fn,quality=91)
tile('tonal-navy-crewneck.jpg',0.47,0.2,0.86,'SHOP MEN →','cm4-tile-men.jpg',LIME,BG)
tile('womens-longsleeve-orange.jpg',0.5,0.2,0.9,'SHOP WOMEN →','cm4-tile-women.jpg',COB,WH)
# 3 graphic strips
def strip(fn,bg,tc,big,small,photo_name,pc,accent=None,outline=False):
    h=420; f=Image.new('RGB',(W_,h),bg); d=ImageDraw.Draw(f)
    if bg==BG: grid(f,60); d=ImageDraw.Draw(f)
    pw=430; f.paste(photo(photo_name,pw,h,*pc,1.0),(W_-pw,0))
    d.rectangle((W_-pw-10,0,W_-pw-1,h),fill=accent or tc)
    x0=56; cw=W_-pw-10-x0-50
    b=fit(big,AB,cw,210,tc); s=fit(small,INTER_B,cw,34,tc,5)
    tot=b.height+26+s.height; y=(h-tot)//2
    f.paste(b,(x0-3,y),b); f.paste(s,(x0,y+b.height+26),s)
    if outline: d.rectangle((14,14,W_-pw-24,h-14),outline=WH,width=4)
    f.save(D+fn,quality=91)
strip('cm4-strip-2x.jpg',LIME,BG,'2X POINTS','DOUBLE REWARD POINTS ON EVERY ORDER','classic-crewneck-night.jpg',(0.5,0.2,0.75),accent=BG)
strip('cm4-strip-gift.jpg',BG,WH,'FREE GIFT','A MYSTERY GIFT WITH EVERY ORDER','womens-cardigan-pink-bag-car.jpg',(0.42,0.25,0.75),accent=LIME)
strip('cm4-strip-sale.jpg',COB,WH,'UP TO 45% OFF','SALE SECTION ITEMS · SHOP THE SALE →','camo-hoodie.jpg',(0.5,0.17,0.7),accent=WH)
# preview sheet
ims=[Image.open(D+'cm4-hero.jpg')]
row=Image.new('RGB',(W_,760),'white'); row.paste(Image.open(D+'cm4-tile-men.jpg'),(0,0)); row.paste(Image.open(D+'cm4-tile-women.jpg'),(604,0)); ims.append(row)
for n in ['cm4-strip-2x.jpg','cm4-strip-gift.jpg','cm4-strip-sale.jpg']: ims.append(Image.open(D+n))
H=sum(i.height for i in ims)+8*len(ims)
S=Image.new('RGB',(W_,H),'white'); y=0
for i in ims: S.paste(i,(0,y)); y+=i.height+8
S.resize((500,int(H*500/W_))).save('/tmp/cm_email.jpg',quality=85); print(H)
