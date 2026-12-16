from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

out = Path(__file__).resolve().parents[1] / 'public' / 'images'
out.mkdir(parents=True, exist_ok=True)

def font(size, bold=False):
    # Windows fonts
    names = ['segoeuib.ttf', 'arialbd.ttf'] if bold else ['segoeui.ttf', 'arial.ttf']
    for name in names:
        for base in [Path('C:/Windows/Fonts')]:
            p = base / name
            if p.exists():
                return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()

F = font(18)
FB = font(18, True)
FS = font(14)
FSM = font(13)
FX = font(12)

def rounded(draw, xy, r, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)

def text(draw, xy, s, fill='#1f2937', f=F):
    draw.text(xy, s, fill=fill, font=f)

def center_text(draw, box, s, fill='#1f2937', f=F):
    x1,y1,x2,y2 = box
    b = draw.textbbox((0,0), s, font=f)
    w=b[2]-b[0]; h=b[3]-b[1]
    draw.text((x1+(x2-x1-w)/2, y1+(y2-y1-h)/2 - 1), s, fill=fill, font=f)

def make_dock():
    W,H=1200,520
    img=Image.new('RGB',(W,H),'#F6F8FB')
    d=ImageDraw.Draw(img)
    # page backdrop
    rounded(d,(40,30,1160,490),18,'#FFFFFF','#D9E2EF',2)
    text(d,(70,60),'Product page', '#6B7280', FS)
    text(d,(70,90),'Your product interface stays in focus. The narration UI floats on top.', '#374151', F)
    # fake content blocks
    rounded(d,(70,140,700,220),10,'#F3F6FA','#E5EAF2')
    text(d,(90,165),'Feature area / dashboard / onboarding screen', '#6B7280', FS)
    rounded(d,(70,240,420,420),10,'#F3F6FA','#E5EAF2')
    rounded(d,(440,240,700,420),10,'#F3F6FA','#E5EAF2')
    text(d,(90,320),'Main content', '#9CA3AF', FS)
    text(d,(460,320),'Supporting content', '#9CA3AF', FS)

    # caption
    rounded(d,(760,150,1120,250),14,'#111827','#111827')
    text(d,(790,170),'Narration caption', '#9CA3AF', FX)
    text(d,(790,196),'“This screen shows the project summary and the next', '#F9FAFB', FS)
    text(d,(790,218),'action your team should take.”', '#F9FAFB', FS)

    # dock
    rounded(d,(760,280,1120,430),18,'#FFFFFF','#C9D7EA',2)
    text(d,(790,300),'NarrationDock', '#111827', FB)
    text(d,(790,325),'Presenter SDK UI component', '#6B7280', FX)
    # controls
    labels=['Play','Pause','Stop']
    colors=['#3558A8','#EEF3FB','#EEF3FB']
    outlines=['#3558A8','#C9D7EA','#C9D7EA']
    tcolors=['#FFFFFF','#1F2937','#1F2937']
    x=790
    for lab,fill,ol,tc in zip(labels,colors,outlines,tcolors):
        rounded(d,(x,355,x+92,395),10,fill,ol)
        center_text(d,(x,355,x+92,395),lab,tc,FS)
        x+=102
    # speed
    text(d,(790,405),'Speed', '#6B7280', FX)
    rounded(d,(840,400,1085,420),6,'#E8EEF7','#E8EEF7')
    rounded(d,(840,400,980,420),6,'#5B8DEF','#5B8DEF')
    text(d,(1092,398),'1.0x', '#374151', FX)

    # label
    text(d,(70,455),'Static UI preview (illustrative). Shows NarrationDock + NarrationCaption placement.', '#6B7280', FX)
    img.save(out/'ui-narration-dock.png')

def make_presenter():
    W,H=1200,620
    img=Image.new('RGB',(W,H),'#F6F8FB')
    d=ImageDraw.Draw(img)
    rounded(d,(40,30,1160,590),18,'#FFFFFF','#D9E2EF',2)
    text(d,(70,58),'ProductPresenter', '#111827', font(24,True))
    text(d,(70,90),'A route-aware product walkthrough with narration, captions, and controls.', '#6B7280', FS)

    # left: app content
    rounded(d,(70,130,760,540),14,'#FBFCFE','#DCE6F2')
    text(d,(95,150),'Your product UI', '#6B7280', FX)
    rounded(d,(95,180,730,230),10,'#EEF3FA','#E1E8F2')
    text(d,(115,196),'Step 2 of 5: Review the project summary', '#1F2937', FB)
    rounded(d,(95,250,500,500),10,'#FFFFFF','#E5EAF2')
    text(d,(115,270),'Summary panel', '#374151', FS)
    for i,y in enumerate([305,335,365,395,425,455]):
        w=340 if i%2==0 else 280
        rounded(d,(115,y,115+w,y+14),4,'#E8EDF5','#E8EDF5')
    rounded(d,(520,250,730,360),10,'#FFFFFF','#E5EAF2')
    text(d,(540,270),'Next action', '#374151', FS)
    rounded(d,(540,305,700,345),10,'#3558A8','#3558A8')
    center_text(d,(540,305,700,345),'Continue', '#FFFFFF', FS)
    rounded(d,(520,380,730,500),10,'#FFFFFF','#E5EAF2')
    text(d,(540,400),'Context', '#374151', FS)
    rounded(d,(540,430,700,444),4,'#E8EDF5','#E8EDF5')
    rounded(d,(540,454,680,468),4,'#E8EDF5','#E8EDF5')

    # right: presenter panel
    rounded(d,(790,130,1125,540),14,'#F8FAFD','#DCE6F2')
    text(d,(815,150),'Narration & controls', '#6B7280', FX)
    rounded(d,(815,180,1100,300),12,'#111827','#111827')
    text(d,(835,198),'Caption', '#9CA3AF', FX)
    text(d,(835,225),'“Review the summary, then', '#F9FAFB', FS)
    text(d,(835,247),'select Continue when ready.”', '#F9FAFB', FS)
    # controls
    rounded(d,(815,325,1100,460),12,'#FFFFFF','#D9E2EF')
    text(d,(835,340),'NarrationDock', '#111827', FB)
    for i,(lab,fill,tc) in enumerate([('Play','#3558A8','#FFF'),('Pause','#EEF3FB','#1F2937'),('Stop','#EEF3FB','#1F2937')]):
        x=835+i*86
        rounded(d,(x,375,x+76,410),10,fill,'#C9D7EA')
        center_text(d,(x,375,x+76,410),lab,tc,FS)
    text(d,(835,430),'Persona: Product guide', '#6B7280', FX)
    # progress
    rounded(d,(815,485,1100,515),10,'#EEF3FA','#E1E8F2')
    text(d,(835,492),'Step 2 of 5', '#374151', FX)
    rounded(d,(930,496,1075,506),5,'#D9E2EF','#D9E2EF')
    rounded(d,(930,496,988,506),5,'#5B8DEF','#5B8DEF')

    text(d,(70,555),'Static UI preview (illustrative). Shows ProductPresenter layout with NarrationDock and NarrationCaption.', '#6B7280', FX)
    img.save(out/'ui-product-presenter.png')

def make_walkthrough():
    W,H=1200,460
    img=Image.new('RGB',(W,H),'#F6F8FB')
    d=ImageDraw.Draw(img)
    rounded(d,(40,30,1160,430),18,'#FFFFFF','#D9E2EF',2)
    text(d,(70,58),'Walkthrough controls', '#111827', font(24,True))
    text(d,(70,90),'WalkthroughController + NarrationPlayer building blocks.', '#6B7280', FS)

    # player card
    rounded(d,(70,135,560,380),14,'#F8FAFD','#DCE6F2')
    text(d,(95,155),'NarrationPlayer', '#111827', FB)
    text(d,(95,180),'Play, pause, stop, and speed for one narration.', '#6B7280', FX)
    rounded(d,(95,215,535,270),10,'#111827','#111827')
    text(d,(115,233),'“Welcome. This walkthrough explains each screen.”', '#F9FAFB', FS)
    for i,(lab,fill,tc) in enumerate([('Play','#3558A8','#FFF'),('Pause','#EEF3FB','#1F2937'),('Stop','#EEF3FB','#1F2937')]):
        x=95+i*90
        rounded(d,(x,295,x+78,330),10,fill,'#C9D7EA')
        center_text(d,(x,295,x+78,330),lab,tc,FS)
    text(d,(390,303),'0:12 / 0:34', '#6B7280', FX)
    rounded(d,(95,350,535,362),6,'#E8EEF7','#E8EEF7')
    rounded(d,(95,350,260,362),6,'#5B8DEF','#5B8DEF')

    # walkthrough card
    rounded(d,(600,135,1125,380),14,'#F8FAFD','#DCE6F2')
    text(d,(625,155),'WalkthroughController', '#111827', FB)
    text(d,(625,180),'Step navigation for guided product tours.', '#6B7280', FX)
    steps=[('1. Welcome','done'),('2. Summary','active'),('3. Next action','next'),('4. Confirm','next')]
    y=220
    for label,status in steps:
        if status=='done': bg,fg,mark='#EAF7F1','#1F6A4A','done'
        elif status=='active': bg,fg,mark='#EAF0FB','#3558A8','active'
        else: bg,fg,mark='#F3F4F6','#6B7280','next'
        rounded(d,(625,y,1095,y+34),8,bg,bg)
        text(d,(640,y+8),label,fg,FS)
        text(d,(1030,y+8),mark,'#6B7280',FX)
        y+=42
    for i,(lab,fill,tc) in enumerate([('Back','#EEF3FB','#1F2937'),('Next step','#3558A8','#FFF')]):
        x=625+i*120
        w=100 if i==0 else 120
        rounded(d,(x,345,x+w,380),10,fill,'#C9D7EA')
        center_text(d,(x,345,x+w,380),lab,tc,FS)

    text(d,(70,398),'Static UI preview (illustrative). Component names match the Presenter SDK UI toolkit.', '#6B7280', FX)
    img.save(out/'ui-walkthrough-controls.png')

make_dock()
make_presenter()
make_walkthrough()
print('ok')
