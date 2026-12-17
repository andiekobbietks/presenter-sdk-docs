from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

out = Path(__file__).resolve().parents[1] / 'public' / 'images'
out.mkdir(parents=True, exist_ok=True)

# Tokens sourced from presenter-sdk brand/tokens.json (Presenter theme)
T = {
    'bg': '#020617',        # slate-950
    'surface': '#0F172A',   # slate-900
    'raised': '#1E293B',    # slate-800
    'border': '#334155',    # slate-700
    'text': '#F1F5F9',      # slate-100
    'muted': '#94A3B8',     # slate-400
    'muted2': '#64748B',    # slate-500
    'cyan': '#22D3EE',      # cyan-400 / accent
    'cyanStrong': '#06B6D4',# cyan-500
    'cyanDeep': '#083344',  # cyan-950
    'teal': '#005B54',      # accent
    'tealHover': '#004A44',
    'white': '#FFFFFF',
    'success': '#4ADE80',
    'warning': '#FBBF24',
}

def font(size, bold=False):
    names = ['segoeuib.ttf', 'arialbd.ttf'] if bold else ['segoeui.ttf', 'arial.ttf']
    for name in names:
        p = Path('C:/Windows/Fonts') / name
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()

F = font(18)
FB = font(18, True)
FS = font(14)
FX = font(12)
FXX = font(11)
FT = font(24, True)

def rr(draw, xy, r, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)

def tx(draw, xy, s, fill=T['text'], f=F):
    draw.text(xy, s, fill=fill, font=f)

def centered(draw, box, s, fill=T['text'], f=F):
    x1,y1,x2,y2 = box
    b = draw.textbbox((0,0), s, font=f)
    w=b[2]-b[0]; h=b[3]-b[1]
    draw.text((x1+(x2-x1-w)/2, y1+(y2-y1-h)/2 - 1), s, fill=fill, font=f)

def ramp_legend(draw, x, y):
    # tonal ramp swatches (slate + cyan)
    tx(draw, (x, y), 'Design tokens (Presenter theme)', T['muted'], FX)
    swatches = [
        ('bg/950', T['bg']), ('surface/900', T['surface']), ('raised/800', T['raised']),
        ('border/700', T['border']), ('muted/400', T['muted']), ('text/100', T['text']),
        ('cyan/400', T['cyan']), ('cyan/500', T['cyanStrong']), ('teal', T['teal'])
    ]
    sx = x
    for name, col in swatches:
        rr(draw, (sx, y+20, sx+26, y+46), 5, col, '#475569' if col in (T['bg'],T['surface'],T['raised']) else col)
        sx += 30
    tx(draw, (x, y+52), 'slate ramp + cyan accent + teal primary', T['muted2'], FXX)

def make_dock():
    W,H=1280,620
    img=Image.new('RGB',(W,H),T['bg'])
    d=ImageDraw.Draw(img)
    # app frame
    rr(d,(36,30,1244,560),20,T['surface'],T['border'],2)
    tx(d,(70,58),'Product page (host app)', T['muted'], FS)
    tx(d,(70,86),'Narration UI uses Presenter design tokens: slate ramp surfaces, cyan focus/accent, teal primary actions.', T['muted2'], FX)

    # content blocks
    rr(d,(70,130,760,210),10,T['raised'],T['border'])
    tx(d,(92,160),'Feature area / dashboard / onboarding screen', T['muted'], FS)
    rr(d,(70,230,405,500),12,'#111B2E',T['border'])
    rr(d,(425,230,760,500),12,'#111B2E',T['border'])
    tx(d,(92,345),'Main content', T['muted2'], FS)
    tx(d,(447,345),'Supporting content', T['muted2'], FS)

    # caption (dark overlay style)
    rr(d,(800,140,1205,260),16,'#111827','#334155')
    tx(d,(830,162),'NarrationCaption', T['cyan'], FX)
    tx(d,(830,190),'“This screen shows the project summary and the next', T['text'], FS)
    tx(d,(830,214),'action your team should take.”', T['text'], FS)

    # dock
    rr(d,(800,290,1205,470),18,T['raised'],T['border'],2)
    tx(d,(830,314),'NarrationDock', T['text'], FB)
    tx(d,(830,340),'presenter.ui token surface', T['muted'], FX)
    # buttons
    btns=[('Play',T['teal'],T['white'],T['teal']),('Pause',T['surface'],T['text'],T['border']),('Stop',T['surface'],T['text'],T['border'])]
    x=830
    for lab,fill,fg,ol in btns:
        rr(d,(x,372,x+100,416),10,fill,ol)
        centered(d,(x,372,x+100,416),lab,fg,FS)
        x+=112
    tx(d,(830,436),'Speed', T['muted'], FX)
    rr(d,(882,432,1150,450),6,'#1E293B','#334155')
    rr(d,(882,432,1030,450),6,T['cyanStrong'],T['cyanStrong'])
    tx(d,(1158,428),'1.0x', T['text'], FX)

    ramp_legend(d,70,520)
    tx(d,(800,548),'Static UI preview (illustrative). Colours map to tokens.json / uiTokens.ts.', T['muted2'], FXX)
    img.save(out/'ui-narration-dock.png')

def make_presenter():
    W,H=1280,700
    img=Image.new('RGB',(W,H),T['bg'])
    d=ImageDraw.Draw(img)
    rr(d,(36,30,1244,660),20,T['surface'],T['border'],2)
    tx(d,(70,58),'ProductPresenter', T['text'], FT)
    tx(d,(70,94),'Route-aware walkthrough with narration, captions, and controls (dark surface + cyan accent).', T['muted'], FS)

    # left
    rr(d,(70,136,790,600),16,'#0B1220',T['border'])
    tx(d,(96,156),'Your product UI', T['muted2'], FX)
    rr(d,(96,186,764,240),10,T['raised'],T['border'])
    tx(d,(118,202),'Step 2 of 5: Review the project summary', T['text'], FB)
    rr(d,(96,262,520,560),12,T['surface'],T['border'])
    tx(d,(118,282),'Summary panel', T['text'], FS)
    for i,y in enumerate([320,350,380,410,440,470,500]):
        w=360 if i%2==0 else 290
        rr(d,(118,y,118+w,y+14),4,'#1E293B','#1E293B')
    rr(d,(540,262,764,390),12,T['surface'],T['border'])
    tx(d,(562,282),'Next action', T['text'], FS)
    rr(d,(562,322,732,364),10,T['teal'],T['teal'])
    centered(d,(562,322,732,364),'Continue',T['white'],FS)
    rr(d,(540,410,764,560),12,T['surface'],T['border'])
    tx(d,(562,430),'Context', T['text'], FS)
    rr(d,(562,464,732,478),4,'#1E293B','#1E293B')
    rr(d,(562,492,700,506),4,'#1E293B','#1E293B')

    # right
    rr(d,(820,136,1210,600),16,'#0B1220',T['border'])
    tx(d,(846,156),'Narration and controls', T['muted2'], FX)
    rr(d,(846,186,1184,320),14,'#111827','#334155')
    tx(d,(868,206),'NarrationCaption', T['cyan'], FX)
    tx(d,(868,236),'“Review the summary, then', T['text'], FS)
    tx(d,(868,260),'select Continue when ready.”', T['text'], FS)
    tx(d,(868,292),'voice: en-GB-SoniaNeural', T['muted2'], FXX)

    rr(d,(846,342,1184,500),14,T['raised'],T['border'])
    tx(d,(868,362),'NarrationDock', T['text'], FB)
    for i,(lab,fill,fg) in enumerate([('Play',T['teal'],T['white']),('Pause',T['surface'],T['text']),('Stop',T['surface'],T['text'])]):
        x=868+i*96
        rr(d,(x,398,x+84,438),10,fill,T['border'])
        centered(d,(x,398,x+84,438),lab,fg,FS)
    tx(d,(868,456),'Persona: Product guide', T['muted'], FX)
    tx(d,(868,478),'State: playing (cyan accent)', T['cyan'], FXX)

    rr(d,(846,522,1184,572),12,T['raised'],T['border'])
    tx(d,(868,538),'Step 2 of 5', T['text'], FX)
    rr(d,(960,542,1160,554),6,'#334155','#334155')
    rr(d,(960,542,1040,554),6,T['cyan'],T['cyan'])

    ramp_legend(d,70,620)
    tx(d,(760,648),'Static UI preview (illustrative). Token source: brand/tokens.json.', T['muted2'], FXX)
    img.save(out/'ui-product-presenter.png')

def make_walkthrough():
    W,H=1280,560
    img=Image.new('RGB',(W,H),T['bg'])
    d=ImageDraw.Draw(img)
    rr(d,(36,30,1244,530),20,T['surface'],T['border'],2)
    tx(d,(70,58),'Walkthrough controls', T['text'], FT)
    tx(d,(70,94),'NarrationPlayer and WalkthroughController using the same slate/cyan/teal token ramp.', T['muted'], FS)

    rr(d,(70,140,620,470),16,'#0B1220',T['border'])
    tx(d,(96,162),'NarrationPlayer', T['text'], FB)
    tx(d,(96,188),'Play, pause, stop, and speed for one narration.', T['muted2'], FX)
    rr(d,(96,224,594,286),12,'#111827','#334155')
    tx(d,(118,246),'“Welcome. This walkthrough explains each screen.”', T['text'], FS)
    for i,(lab,fill,fg) in enumerate([('Play',T['teal'],T['white']),('Pause',T['surface'],T['text']),('Stop',T['surface'],T['text'])]):
        x=96+i*96
        rr(d,(x,312,x+84,352),10,fill,T['border'])
        centered(d,(x,312,x+84,352),lab,fg,FS)
    tx(d,(430,320),'0:12 / 0:34', T['muted'], FX)
    rr(d,(96,374,594,388),6,'#334155','#334155')
    rr(d,(96,374,290,388),6,T['cyanStrong'],T['cyanStrong'])
    tx(d,(96,404),'Progress uses cyan-500; controls use teal primary.', T['muted2'], FXX)

    rr(d,(660,140,1210,470),16,'#0B1220',T['border'])
    tx(d,(686,162),'WalkthroughController', T['text'], FB)
    tx(d,(686,188),'Step navigation for guided product tours.', T['muted2'], FX)
    steps=[('1. Welcome','done'),('2. Summary','active'),('3. Next action','next'),('4. Confirm','next')]
    y=228
    for label,status in steps:
        if status=='done': bg,fg,mark,border='#164E63',T['cyan'],'done','#164E63'  # cyan-900 bg, cyan-400 text
        elif status=='active': bg,fg,mark,border=T['cyanDeep'],T['cyan'],'active',T['cyanStrong']  # selected: cyan-950 + cyan-500 border
        else: bg,fg,mark,border=T['raised'],T['muted'],'next',T['border']  # slate-800/400/700
        rr(d,(686,y,1180,y+38),8,bg,border)
        tx(d,(704,y+10),label,fg,FS)
        tx(d,(1115,y+10),mark,T['muted2'],FX)
        y+=46
    rr(d,(686,424,790,462),10,T['surface'],T['border'])
    centered(d,(686,424,790,462),'Back',T['text'],FS)
    rr(d,(804,424,934,462),10,T['teal'],T['teal'])
    centered(d,(804,424,934,462),'Next step',T['white'],FS)

    ramp_legend(d,70,488)
    tx(d,(700,516),'Static UI preview (illustrative). Uses actual token names/values from Presenter theme.', T['muted2'], FXX)
    img.save(out/'ui-walkthrough-controls.png')

make_dock()
make_presenter()
make_walkthrough()
print('ok')
