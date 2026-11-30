import sys
sys.path.insert(0,'/home/claude/reels')
from reel import *
exec(open('cm4.py').read().split("OUT='/mnt/user-data/outputs/'")[0])
src=open('cm_email4.py').read()
exec('def tile'+src.split('def tile')[1].split("tile('tonal")[0])
exec('def strip'+src.split('def strip')[1].split('\nstrip(')[0])
D='/home/claude/coogi-ad-assets/email/cyber-monday/'
W_=1200; ph=620
tmp=Image.new('RGB',(W_,2600),BG); grid(tmp,60); d=ImageDraw.Draw(tmp)
g=8; pw=(W_-2*g)//3
PH=[('classic-crewneck-night.jpg',0.5,0.17,0.89),('womens-longsleeve-blue.jpg',0.5,0.27,0.92),('blue-green-crewneck-vinyl.jpg',0.47,0.16,0.80)]
for i,(n,cx,t,b) in enumerate(PH): tmp.paste(photo(n,pw,ph,cx,t,b,1.0),(i*(pw+g),0))
d.rectangle((0,ph,W_,ph+12),fill=LIME)
x0=60; cw=W_-120
y=pill(tmp,d,x0,ph+12+46,'CYBER MONDAY · ENDS TONIGHT',30)+24
h=fit('LAST DAY',AB,cw,330,WH); tmp.paste(h,(x0-4,y),h); y+=h.height+14
h=fit('TO SAVE',AB,cw,330,LIME); tmp.paste(h,(x0-4,y),h); y+=h.height+26
s=fit('THE BIGGEST EVENT OF THE YEAR · NO CODE NEEDED',INTER_B,cw,34,WH,5); tmp.paste(s,(x0,y),s); y+=s.height+36
grid4(tmp,d,x0,y,cw,440,16); y+=440+56
tmp.crop((0,0,W_,y)).save(D+'cmld-hero.jpg',quality=91)
tile('camo-hoodie.jpg',0.5,0.16,0.9,'SHOP MEN →','cmld-tile-men.jpg',LIME,BG)
tile('womens-knit-tee.jpg',0.5,0.2,0.85,'SHOP WOMEN →','cmld-tile-women.jpg',COB,WH)
strip('cmld-strip-ends.jpg',LIME,BG,'ENDS TONIGHT','LAST CHANCE FOR ALL 4 OFFERS','burgundy-track-jacket.jpg',(0.5,0.1,0.75),accent=BG)
ims=[Image.open(D+'cmld-hero.jpg')]
t=Image.new('RGB',(1200,760),BG); t.paste(Image.open(D+'cmld-tile-men.jpg'),(0,0)); t.paste(Image.open(D+'cmld-tile-women.jpg'),(604,0)); ims.append(t)
ims.append(Image.open(D+'cmld-strip-ends.jpg'))
H=sum(i.height for i in ims)+16; S=Image.new('RGB',(1200,H),BG); y=0
for i in ims: S.paste(i,(0,y)); y+=i.height+8
S.resize((600,H//2)).save('/tmp/cmld.jpg',quality=88); S.save('/mnt/user-data/outputs/coogi-cyber-monday-last-day-email-preview.jpg',quality=88); print(H)
