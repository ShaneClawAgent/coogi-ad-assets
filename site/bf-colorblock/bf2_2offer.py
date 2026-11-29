from PIL import Image, ImageDraw, ImageFont
AN=[l for l in __import__('subprocess').check_output("fc-list | grep -i anton | cut -d: -f1",shell=True,text=True).split('\n') if l][0]
IB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def A(s): return ImageFont.truetype(AN,s)
def I(s): return ImageFont.truetype(IB,s)
K=(13,13,13); W=(255,255,255); Y=(255,204,0); R=(214,40,40); B=(22,104,220); G=(0,138,78)
D=Image.open('/mnt/user-data/uploads/119db2c3-image.jpg').convert('RGB')
M=Image.open('/mnt/user-data/uploads/28261538-image.jpg').convert('RGB')
def cover(t,w,h):
    tw,th=t.size; r=w/h
    if tw/th>r: nw=int(th*r); t=t.crop(((tw-nw)//2,0,(tw-nw)//2+nw,th))
    else: nh=int(tw/r); t=t.crop((0,0,tw,nh))
    return t.resize((w,h),Image.LANCZOS)
def tx(dr,xy,t,font,fill,anchor='ls'): dr.text(xy,t,font=font,fill=fill,anchor=anchor)
def spaced(dr,x,y,t,font,fill,sp):
    for c in t: dr.text((x,y),c,font=font,fill=fill,anchor='ls'); x+=dr.textlength(c,font=font)+sp
    return x
OFF=[(Y,K,'25% OFF','SITEWIDE'),(R,W,'UP TO 45% OFF','SALE SECTION ITEMS')]
# ---------- desktop ----------
im=Image.new('RGB',(2576,1449),K); dr=ImageDraw.Draw(im)
t=lambda a,b,c,d:D.crop((a+3,b+3,c-3,d-3))
grid=[t(2150,970,2576,1449),t(430,485,855,965),t(1720,970,2145,1449),t(430,970,855,1449),t(0,485,425,965),t(1720,485,2145,965)]
gx=1530; g=8; cw=(2576-gx-g)//2; ch=(1449-2*g)//3
for i,tt in enumerate(grid):
    im.paste(cover(tt,cw,ch),(gx+(i%2)*(cw+g), (i//2)*(ch+g)))
L=110; BW=1340
tx(dr,(L-5,628),'BLACK FRIDAY',A(215),W)
y=662; bh=230; gap=18
for bg,fg,big,small in OFF:
    dr.rectangle((L,y,L+BW,y+bh),fill=bg)
    f=A(140); tx(dr,(L+40,y+bh-52),big,f,fg); x=L+40+dr.textlength(big,font=f)+40
    fs=I(46)
    while dr.textlength(small,font=fs)+ (len(small)-1)*5 > L+BW-36-x: fs=I(fs.size-2)
    spaced(dr,x,y+bh-70,small,fs,fg,5)
    y+=bh+gap
spaced(dr,L,y+70,'NO CODE NEEDED  ·  APPLIED AT CHECKOUT',I(44),W,8)
im.save('/mnt/user-data/outputs/coogi-bf-colorblock-2offer-desktop.jpg',quality=93)
# ---------- mobile ----------
im=Image.new('RGB',(1080,1920),K); dr=ImageDraw.Draw(im)
m=lambda a,b,c,d:M.crop((a+3,b+3,c-3,d-3))
top=[m(0,1157,354,1533),m(362,1157,718,1533),m(726,1157,1080,1533)]
bot=[m(0,1543,354,1920),m(362,1543,718,1920),m(726,1543,1080,1920)]
g=6; cw=(1080-2*g)//3
for i,tt in enumerate(top): im.paste(cover(tt,cw,372),(i*(cw+g),0))
for i,tt in enumerate(bot): im.paste(cover(tt,cw,372),(i*(cw+g),1920-372))
x0=112; BW=856
w=sum(dr.textlength(c,font=I(26)) for c in 'COOGI  ·  NO CODE NEEDED')+7*22
spaced(dr,(1080-w)/2,455,'COOGI  ·  NO CODE NEEDED',I(26),Y,7)
tx(dr,(540,676),'BLACK FRIDAY',A(170),W,'ms')
y=735; bh=330; gap=20
for bg,fg,big,small in OFF:
    dr.rectangle((x0,y,x0+BW,y+bh),fill=bg)
    f=A(176)
    while dr.textlength(big,font=f)>BW-70: f=A(f.size-4)
    tx(dr,(x0+34,y+208),big,f,fg)
    fs=I(42)
    while dr.textlength(small,font=fs)+(len(small)-1)*5 > BW-70: fs=I(fs.size-2)
    spaced(dr,x0+36,y+bh-44,small,fs,fg,5)
    y+=bh+gap
im.save('/mnt/user-data/outputs/coogi-bf-colorblock-2offer-mobile.jpg',quality=93)
