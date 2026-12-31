import json,html
K='#0b0b0b'; CREAM='#f6f2ea'; GOLD='#d6b26a'; RED='#b3261a'
F="font-family:Arial,Helvetica,sans-serif"; S="font-family:Georgia,'Times New Roman',serif"
C="https://cdn.shopify.com/s/files/1/1198/1820/files/"
U="https://coogi.com/products/coogi-adelaide-crewneck-sweater-red-multicolor-textured-knit"
LOGO="https://raw.githubusercontent.com/ShaneClawAgent/coogi-ad-assets/main/brand/logo_white.png"
IM={'m2':"coogi-adelaide-crewneck-sweater-on-model-2_2048x2048_bae5ed33-89e4-44b1-bbda-122c99281850.jpg?v=1798695997",
'm1':"coogi-adelaide-crewneck-sweater-on-model-1_2048x2048_4a3c4ec3-1f58-42db-aa18-11af8e8306b7.jpg?v=1798695997",
'neck':"coogi-adelaide-crewneck-sweater-detail-neckline_2048x2048_585a74e2-a8f6-4339-b2ee-4170f921e2de.jpg?v=1798695997",
'cuff':"coogi-adelaide-crewneck-sweater-detail-cuff_2048x2048_ffad7a19-34f3-4377-9b2e-3d8ae6d78bca.jpg?v=1798695997",
'sleeve':"coogi-adelaide-crewneck-sweater-detail-sleeve_2048x2048_2d358489-0094-46a7-bff7-076d48483c70.jpg?v=1798695997",
'back':"coogi-adelaide-crewneck-sweater-back-v2_2048x2048_a390e2b3-aff3-41ad-bf9a-901da0393a06.jpg?v=1798695997",
'front':"coogi-adelaide-crewneck-sweater-front-v2_2048x2048_7cbd4133-14bd-41f6-8afa-7b526498cd2c.jpg?v=1798695997"}
def rule(col,m="18px auto 18px auto"): return f'<div style="width:56px;height:1px;background:{col};margin:{m};font-size:0;line-height:0">&nbsp;</div>'
def btn(t,bg=K,fg='#ffffff'): return f'<a href="{U}" style="display:inline-block;background:{bg};color:{fg};{F};font-size:12px;font-weight:bold;letter-spacing:4px;text-decoration:none;text-transform:uppercase;padding:17px 40px">{t}</a>'
def det(k,title,txt,alt):
    return f'''<td class="cx-col" width="50%" valign="top" style="padding:0 7px 26px 7px">
<a href="{U}"><img src="{C}{IM[k]}&width=800" width="279" alt="{html.escape(alt)}" style="display:block;width:100%;height:auto;border:0;background:#ffffff"></a>
<div style="{F};font-size:11px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{K};padding-top:14px">{title}</div>
<div style="{S};font-size:14px;line-height:22px;color:#3a3a3a;padding-top:6px">{txt}</div></td>'''
def spec(a,b,last=False):
    bd='' if last else f'border-bottom:1px solid #2a2a2a;'
    return f'<tr><td width="38%" valign="top" style="{bd}{F};font-size:11px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{GOLD};padding:14px 0">{a}</td><td valign="top" style="{bd}{S};font-size:15px;line-height:23px;color:#f1ece0;padding:12px 0">{b}</td></tr>'
css='@media only screen and (max-width:620px){.cx-wrap{width:100%!important}.cx-h1{font-size:38px!important;line-height:44px!important}.cx-pad{padding-left:22px!important;padding-right:22px!important}}'
body=f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{K};margin:0;padding:0">
<tr><td align="center">
<table role="presentation" class="cx-wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:{CREAM}">
<tr><td class="cx-pad" align="center" style="background:{K};padding:40px 44px 40px 44px">
<a href="https://coogi.com"><img src="{LOGO}" width="130" alt="COOGI Australia" style="display:block;width:130px;height:auto;border:0;margin:0 auto"></a>
<div style="{F};font-size:11px;letter-spacing:6px;color:{GOLD};text-transform:uppercase;padding-top:30px">Just Arrived</div>
<div class="cx-h1" style="{S};font-size:50px;line-height:56px;color:#ffffff;padding-top:14px;font-style:italic">The Adelaide</div>
<div style="{F};font-size:12px;letter-spacing:5px;color:#ffffff;text-transform:uppercase;padding-top:12px">Crewneck Sweater</div>
{rule(GOLD,"22px auto 0 auto")}
</td></tr>
<tr><td style="background:#ffffff"><a href="{U}"><img src="{C}{IM['m2']}&width=1200" width="600" alt="Man wearing the COOGI Adelaide Crewneck Sweater in red, teal, navy and gold textured knit" style="display:block;width:100%;height:auto;border:0"></a></td></tr>
<tr><td class="cx-pad" align="center" style="padding:40px 48px 40px 48px">
<div style="{F};font-size:11px;letter-spacing:5px;color:{RED};text-transform:uppercase">Our 3-Dimensional Knit At Full Volume</div>
<div style="{S};font-size:17px;line-height:29px;color:#2a2a2a;padding-top:16px">Led by a blazing red-orange and backed by teal green, navy, golden yellow and cream. Down the centre runs a flat jacquard panel of paisley swirls and dotted medallions, with a wide sweep of teal textured knit rising beside it.</div>
<div style="padding-top:26px">{btn("Shop The Adelaide")}</div>
</td></tr>
<tr><td class="cx-pad" align="center" style="background:#ffffff;padding:40px 40px 22px 40px">
<div style="{F};font-size:11px;letter-spacing:5px;color:{RED};text-transform:uppercase">Look Closer</div>
<div style="{S};font-size:30px;line-height:36px;color:{K};padding-top:12px;font-style:italic">The Details</div>
{rule(RED,"16px auto 14px auto")}
<div style="{S};font-size:15px;line-height:25px;color:#3a3a3a">Many stitch types in one garment. Raised, rope-like cords twist the length of the sweater next to wavy yellow ribbons, looped chain stitches and flat patterned panels, so the surface has real depth and changes from every angle.</div>
</td></tr>
<tr><td style="background:#ffffff;padding:10px 14px 0 14px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
{det('neck','The Neckline','Black ribbed crew neckline finished with a gold zigzag band.','Close-up of the black ribbed neckline with gold zigzag band on the COOGI Adelaide Crewneck Sweater')}
{det('cuff','The Cuff','White embroidered COOGI script on the black ribbed cuff.','Close-up of the embroidered COOGI script on the cuff of the Adelaide Crewneck Sweater')}
</tr><tr>
{det('sleeve','The Sleeves','Horizontal bands of color and texture, with a yellow, black and red diamond stripe at the upper arm.','Close-up of the banded sleeve and raised cord knit on the COOGI Adelaide Crewneck Sweater')}
{det('back','The Back','The all-over multicolor knit continues across the back.','Back view of the COOGI Adelaide Crewneck Sweater')}
</tr></table></td></tr>
<tr><td class="cx-pad" align="center" style="background:{K};padding:40px 44px 36px 44px">
<div style="{F};font-size:11px;letter-spacing:5px;color:{GOLD};text-transform:uppercase">The Specifics</div>
<div style="{S};font-size:28px;line-height:34px;color:#ffffff;padding-top:12px;font-style:italic">Made To Be Kept</div>
{rule(GOLD,"16px auto 10px auto")}
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="text-align:left">
{spec("Color","Adelaide Red Multi")}
{spec("Material","100% mercerized cotton")}
{spec("Knit","Authentic COOGI sweater knit, all over the front, back and sleeves")}
{spec("Fit","Classic crewneck silhouette with ribbed cuffs and hem")}
{spec("Sizes","Men's S to 5XL")}
{spec("Made In","Sri Lanka")}
{spec("Price","$600 for S to 3XL, $720 for 4XL and 5XL",True)}
</table>
</td></tr>
<tr><td style="background:#ffffff"><a href="{U}"><img src="{C}{IM['m1']}&width=1200" width="600" alt="Man with locs wearing the COOGI Adelaide Crewneck Sweater with black trousers" style="display:block;width:100%;height:auto;border:0"></a></td></tr>
<tr><td class="cx-pad" align="center" style="padding:38px 48px 44px 48px">
<div style="{F};font-size:11px;letter-spacing:5px;color:{RED};text-transform:uppercase">How To Wear It</div>
<div style="{S};font-size:17px;line-height:29px;color:#2a2a2a;padding-top:16px">Wear it with black denim and boots and let the sweater carry the outfit, or layer it under a dark coat so the color shows at the collar and cuffs.</div>
<div style="padding-top:26px">{btn("Shop The Adelaide")}</div>
</td></tr>
<tr><td class="cx-pad" align="center" style="background:{K};padding:30px 40px 32px 40px">
<div style="{S};font-size:20px;line-height:28px;color:#ffffff;font-style:italic">Unmistakably COOGI</div>
<div style="{F};font-size:11px;line-height:19px;letter-spacing:3px;color:{GOLD};text-transform:uppercase;padding-top:12px">Free Ground Shipping On U.S. Orders $100+ &nbsp;|&nbsp; Free Returns &amp; Exchanges</div>
</td></tr>
</table>
</td></tr>
</table>'''
open('/home/claude/adelaide_email/email_adelaide_launch.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>\nbody{{margin:0}}\n{css}\n</style></head><body>\n'+body+'</body></html>')
json.dump({'html':body,'css':css},open('/home/claude/adelaide_email/email_adelaide_launch_parts.json','w'))
print(len(body))
