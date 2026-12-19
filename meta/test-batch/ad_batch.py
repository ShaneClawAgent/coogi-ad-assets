import sys,json
from PIL import Image, ImageDraw, ImageFont
OUT=sys.argv[1]
ANTON="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
MONT="/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
def mf(s,w=700):
    f=ImageFont.truetype(MONT,int(s)); f.set_variation_by_axes([w]); return f
def af(s): return ImageFont.truetype(ANTON,int(s))
CREAM=(244,242,238); BLACK=(12,12,12); RED=(200,16,46); YEL=(255,200,0); WHITE=(255,255,255); GOLD=(214,170,60)
W,H=1080,1350
B='https://cdn.shopify.com/s/files/1/1198/1820/'
man=[]
def tw(d,t,f,s=0): return sum(d.textlength(c,font=f)+s for c in t)-s
def sp(d,t,f,x,y,fill,s):
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+s
def ctr(d,t,f,cx,y,fill,s=0): sp(d,t,f,cx-tw(d,t,f,s)/2,y,fill,s)
def fit(d,t,size,w,maxw,step=0.5):
    while d.textlength(t,font=mf(size,w))>maxw: size-=step
    return size
def panel(slug,eyebrow,lines,cap1,cap2,b1,b2,fine,model,flat):
    im=Image.new('RGBA',(W,H),CREAM+(255,)); d=ImageDraw.Draw(im); PX=620; x0=670
    d.rectangle((0,0,PX,H),fill=(0,0,0,0))
    es,esp=22,6
    while tw(d,eyebrow,mf(es,600),esp)>360: es-=0.5; esp=max(3,esp-0.25)
    sp(d,eyebrow,mf(es,600),x0,162,RED,esp)
    hs=112
    while max(d.textlength(l,font=af(hs)) for l in lines)>366: hs-=2
    for i,l in enumerate(lines): d.text((x0-4,196+i*104),l,font=af(hs),fill=BLACK)
    d.rectangle((x0,548,1030,968),fill=(0,0,0,0))
    cs=min(fit(d,cap1,29,500,360),fit(d,cap2,29,500,360))
    d.text((x0,1000),cap1,font=mf(cs,500),fill=BLACK); d.text((x0,1040),cap2,font=mf(cs,500),fill=BLACK)
    d.rectangle((x0,1102,1030,1190),fill=YEL)
    sp(d,b1,mf(27,800),x0+22,1113,BLACK,3); sp(d,b2,mf(27,800),x0+22,1148,BLACK,3)
    d.text((x0,1204),fine,font=mf(17,500),fill=(90,90,90))
    im.save(f'{OUT}/{slug}.png')
    man.append({'slug':slug,'layers':[{'u':B+model,'box':[0,0,PX,H],'mode':'cover','fy':0.2,'z':1},{'u':B+flat,'box':[x0,548,1030,968],'mode':'contain','z':1.25}]})
def twoup(slug,title,bar,l1,l2,left,right,rmode='cover',lz=1.25):
    c=Image.new('RGBA',(W,H),CREAM+(255,)); d=ImageDraw.Draw(c)
    ctr(d,title,af(112),W/2,40,BLACK)
    barh=215; m=24; gap=14; ty=210; th=H-barh-ty-14; twd=(W-2*m-gap)//2
    h1=[m,ty,m+twd,ty+th]; hx=m+twd+gap; h2=[hx,ty,hx+twd,ty+th]
    d.rectangle(h1,fill=(0,0,0,0)); d.rectangle(h2,fill=(0,0,0,0))
    cf=mf(26,800)
    for lab,cx in ((l1,m+twd/2),(l2,hx+twd/2)):
        w=tw(d,lab,cf,2)+36; h=46; y=ty+th-h-26
        d.rectangle((cx-w/2,y,cx+w/2,y+h),fill=BLACK+(255,)); ctr(d,lab,cf,cx,y+8,WHITE,2)
    d.rectangle((0,H-barh,W,H),fill=BLACK+(255,))
    bs=100
    while d.textlength(bar,font=af(bs))>W-80: bs-=2
    ctr(d,bar,af(bs),W/2,H-barh+22,WHITE)
    ctr(d,"COOGI  ·  SINCE 1969",mf(22,700),W/2,H-barh+160,GOLD,5)
    c.save(f'{OUT}/{slug}.png')
    man.append({'slug':slug,'layers':[{'u':B+left,'box':h1,'mode':'contain','z':lz},{'u':B+right,'box':h2,'mode':rmode,'fy':0.15,'z':1 if rmode=='cover' else lz}]})
def sticker(slug,title,sub,flat):
    c=Image.new('RGBA',(W,H),WHITE+(255,)); d=ImageDraw.Draw(c)
    d.rectangle((0,0,W,300),fill=CREAM+(255,))
    d.text((70,60),title,font=af(150),fill=BLACK)
    d.text((74,244),sub,font=mf(30,500),fill=(40,40,40))
    hole=[90,330,990,1190]; d.rectangle(hole,fill=(0,0,0,0))
    d.rectangle((0,1210,W,H),fill=BLACK+(255,))
    ctr(d,"SHOP NOW  →",af(64),W/2,1232,YEL)
    dots=[(0,160,222),(245,130,32),(76,175,80),(250,200,20),(229,57,53)]
    c.save(f'{OUT}/{slug}.png')
    # badge drawn as separate top layer file
    b=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(b)
    bd.ellipse((790,960,1010,1180),fill=RED+(255,))
    t=Image.new('RGBA',(220,220),(0,0,0,0)); td=ImageDraw.Draw(t)
    td.text((110,62),"EST.",font=af(70),fill=WHITE,anchor='mm'); td.text((110,140),"1969",font=af(70),fill=WHITE,anchor='mm')
    t=t.rotate(12,resample=Image.BICUBIC); b.alpha_composite(t,(790,960)); b.save(f'{OUT}/{slug}_top.png')
    man.append({'slug':slug,'top':slug+'_top.png','layers':[{'u':B+flat,'box':hole,'mode':'contain','z':1.12}]})
F2="On U.S. orders $100 and over."
panel('t01_navy_crewneck_panel','SPECIAL EDITION',['DEEP','NAVY','KNIT.'],'The Navy Crewneck.','3D textured knit.','FREE U.S.','SHIPPING',F2,'files/NAVYbaseFRONTcutOPT4.jpg','files/NavyCUTflatOPT.jpg')
panel('t02_trucker_red_panel','KNIT TRUCKER JACKET',['RED,','ALL','OVER.'],'The Knit Trucker Jacket.','Red textured sweater knit.','FREE U.S.','SHIPPING',F2,'files/truckerREDmodelFRONTopt.jpg','files/TRUCKERredFLATopt_d65870c5-af40-4f06-8958-6e66f9a37703.jpg')
panel('t03_black_multi_polo_panel','LIGHTWEIGHT KNIT',['THE','KNIT','POLO.'],'The Black Multi Polo.','Lightweight sweater knit.','FREE U.S.','SHIPPING',F2,'files/coogi-multicolor-knit-polo-01-model-front.jpg','files/coogi-multicolor-knit-polo-04-flat-front.jpg')
panel('t04_red_alert_polo_panel','LIGHTWEIGHT KNIT',['RED','ALERT','POLO.'],'The Red Alert Polo.','Lightweight sweater knit.','FREE U.S.','SHIPPING',F2,'files/poloFRONTcloseCROPoptCRCT.jpg','files/REDpoloFLATopt.jpg')
twoup('t05_red_alert_crewneck_twoup','FRONT & BACK.','SHOP THE RED ALERT','FRONT','BACK','files/Red_crew_Flat.jpg','files/BACKcutOPT_21fd5b8f-fa5d-4883-a5e2-378e16076cc0.jpg')
twoup('t06_trucker_blue_twoup','FRONT & BACK.','SHOP THE TRUCKER JACKET','FRONT','BACK','files/TRUCKERgreyFLATopt2.jpg','files/GREYbackOPT.jpg')
sticker('t07_blackout_crewneck_sticker','QUIET FLEX.','The Blackout Crewneck. All black, all texture.','files/BLACKflAT4opt.jpg')
json.dump(man,open(OUT+'/manifest.json','w'))
print(len(man))
