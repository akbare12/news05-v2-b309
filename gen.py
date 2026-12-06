#!/usr/bin/env python3
"""Render the 5 Dec 2026 news sheet (1024 wide). Build-time only; uses PIL."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1024, 1584
NAVY=(10,26,58); NAVY2=(16,42,92); PAPER=(247,243,233); INK=(24,26,34)
RED=(196,42,42); GOLD=(232,166,32); TEAL=(16,122,116); SKY=(96,164,214)
CREAM=(255,251,240); GREY=(96,100,112); LINE=(206,198,178); DARK=(18,22,38)
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANSR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),(226,233,240)); d=ImageDraw.Draw(img,"RGBA")
def rr(box,r,fill,outline=None,width=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def wrap(text,font,maxw):
    words,lines,cur=text.split(),[],""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=maxw or not cur: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,s,font,fill=INK,anchor="la",spacing=2):
    d.multiline_text((x,y),s,font=font,fill=fill,anchor=anchor,spacing=spacing)
def para(x,y,s,font,maxw,fill=INK,lh=None,maxlines=9):
    lh=lh or font.size+3; lines=wrap(s,font,maxw)[:maxlines]
    for i,l in enumerate(lines): d.text((x,y+i*lh),l,font=font,fill=fill)
    return y+len(lines)*lh
def chip(x,y,s,fill,fg=(255,255,255),font=None):
    font=font or F(SANS,11); w=d.textlength(s,font=font)+16
    rr((x,y,x+w,y+20),10,fill); d.text((x+8,y+4),s,font=font,fill=fg); return x+w
def num_badge(x,y,n,fill=RED,r=13):
    d.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=(255,255,255),width=2)
    d.text((x,y),str(n),font=F(SANS,13 if n<10 else 11),fill=(255,255,255),anchor="mm")

# ---------- MASTHEAD (navy) ----------
d.rectangle((0,0,W,158),fill=NAVY)
d.rectangle((0,158,W,164),fill=GOLD)
text(28,14,"THE DAILY LEDGER",F(SANS,15),GOLD)
text(28,36,"Saturday 5 December 2026",F(SERIF,41),(255,255,255))
text(30,92,"33 dated, sourced stories  -  6 continents  -  13 drawn scenes  -  map  -  date check",
     F(SANSR,16),(196,212,240))
bx=688
for s in ("33 STORIES","6 CONTINENTS","13 SCENES"):
    rr((bx,18,bx+100,46),8,NAVY2,outline=(90,120,190))
    text(bx+50,25,s,F(SANS,11),(255,255,255),"ma"); bx+=108
rr((688,54,996,84),8,RED)
text(842,61,"FINAL RESULTS EDITION",F(SANS,14),(255,255,255),"ma")
d.rectangle((0,126,W,158),fill=(6,16,38))
text(28,133,"TICKER  Ukraine 12+ dead  |  Fort Hood execution 19:17 UTC  |  Reko Diq siege ends, 8 hostages dead  |  Gambia marble vote",
     F(SANS,13.5 if False else 13),(255,226,160))

# ---------- HERO SCENES ----------
def scene_ukraine(x,y,w,h):
    d.rectangle((x,y,x+w,y+h),fill=(38,54,96))
    d.rectangle((x,y+h*0.62,x+w,y+h),fill=(24,66,88))            # river
    d.polygon([(x+18,y+h*0.62),(x+w*0.55,y+h*0.34),(x+w*0.72,y+h*0.62)],fill=(120,128,140))  # dam
    for i in range(5): d.line((x+30+i*26,y+h*0.60,x+52+i*26,y+h*0.42),fill=(210,216,224),width=3)
    for i,(dx,dy) in enumerate([(0.12,0.16),(0.38,0.10),(0.64,0.20),(0.84,0.12)]):  # drones
        cx,cy=x+w*dx,y+h*dy
        d.line((cx-13,cy-7,cx+13,cy+7),fill=(240,240,240),width=3)
        d.line((cx-13,cy+7,cx+13,cy-7),fill=(240,240,240),width=3)
        d.ellipse((cx-5,cy-5,cx+5,cy+5),fill=GOLD)
    for i in range(3):  # power pylons, one dark
        px=x+w*(0.16+i*0.3); d.line((px,y+h*0.95,px,y+h*0.66),fill=(230,230,230),width=3)
        d.line((px-14,y+h*0.70,px+14,y+h*0.70),fill=(230,230,230),width=3)
    d.polygon([(x+w*0.78,y+h*0.30),(x+w*0.86,y+h*0.52),(x+w*0.70,y+h*0.52)],fill=(255,140,40))
def scene_pakistan(x,y,w,h):
    d.rectangle((x,y,x+w,y+h),fill=(238,206,150))
    d.polygon([(x,y+h),(x+w*0.34,y+h*0.18),(x+w*0.62,y+h)],fill=(150,104,66))
    d.polygon([(x+w*0.38,y+h),(x+w*0.72,y+h*0.30),(x+w,y+h)],fill=(176,126,78))
    d.polygon([(x+w*0.30,y+h*0.26),(x+w*0.34,y+h*0.18),(x+w*0.39,y+h*0.27)],fill=(255,255,255))
    bx,by=x+w*0.30,y+h*0.58; d.rectangle((bx,by,bx+w*0.42,by+h*0.34),fill=(96,74,58))  # compound
    for i in range(4): d.rectangle((bx+10+i*w*0.10,by+10,bx+22+i*w*0.10,by+26),fill=(255,214,120))
    d.rectangle((bx+w*0.16,by+h*0.16,bx+w*0.26,by+h*0.34),fill=(40,30,24))
    for i in range(6):  # evacuated figures
        fx=x+w*(0.08+i*0.15); fy=y+h*0.94
        d.ellipse((fx-4,fy-16,fx+4,fy-8),fill=INK); d.line((fx,fy-8,fx,fy+4),fill=INK,width=3)
    d.ellipse((x+w*0.82,y+h*0.08,x+w*0.94,y+h*0.08+w*0.12),fill=(255,180,60))
def scene_usa(x,y,w,h):
    d.rectangle((x,y,x+w,y+h),fill=(200,216,238))
    for i in range(7): d.rectangle((x,y+i*h/7,x+w,y+(i+0.5)*h/7),fill=(178,60,64))  # stripes hint
    d.rectangle((x,y,x+w*0.42,y+h*0.5),fill=NAVY2)
    for r in range(3):
        for c in range(4):
            cx,cy=x+16+c*w*0.095,y+14+r*h*0.15
            d.ellipse((cx-4,cy-4,cx+4,cy+4),fill=(255,255,255))
    bx,by=x+w*0.18,y+h*0.44
    d.polygon([(bx-8,by),(bx+w*0.32,by-h*0.20),(bx+w*0.72,by)],fill=(240,238,230))  # pediment
    for i in range(5):
        cx=bx+i*w*0.15; d.rectangle((cx,by,cx+13,by+h*0.46),fill=(248,246,238),outline=(150,150,150))
    d.rectangle((bx-10,by+h*0.46,bx+w*0.74,by+h*0.54),fill=(226,222,208))
    d.ellipse((x+w*0.80,y+h*0.62,x+w*0.80+34,y+h*0.62+34),fill=(255,255,255),outline=INK,width=2)  # clock
    d.line((x+w*0.80+17,y+h*0.62+17,x+w*0.80+17,y+h*0.62+6),fill=INK,width=3)
    d.line((x+w*0.80+17,y+h*0.62+17,x+w*0.80+27,y+h*0.62+21),fill=RED,width=3)

HEROES=[
 (1,"EUROPE . WAR","Ukraine: Russian strikes kill 12+",
  "123 drones + 25 cruise missiles; Kaniv dam road shut, power cuts.",
  "WHY IT MATTERS: grid hit before winter.","CONFIRMED",scene_ukraine),
 (2,"ASIA . SIEGE","Pakistan: Reko Diq siege ends",
  "8 hostages dead (+ soldier), 7 gunmen killed, 1,000+ evacuated.",
  "WHY IT MATTERS: mine security.","CONFIRMED",scene_pakistan),
 (3,"N. AMERICA . JUSTICE","USA executes Fort Hood gunman",
  "Nidal Hasan, firing squad 19:17 UTC; killed 13 in 2009.",
  "WHY IT MATTERS: first since 1961.","OFFICIAL",scene_usa),
]
hy=178
d.rectangle((0,164,W,494),fill=(28,36,60))  # dark hero backdrop band
for i,(n,kick,head,body,why,status,scene) in enumerate(HEROES):
    x=24+i*330; w=314
    rr((x,hy,x+w,hy+308),12,CREAM,outline=LINE,width=2)
    scene(x+10,hy+10,w-20,128); num_badge(x+26,hy+26,n)
    text(x+14,hy+146,kick,F(SANS,11),RED)
    yy=para(x+14,hy+162,head,F(SERIF,21),w-28,lh=24)
    yy=para(x+14,yy+2,body,F(SANSR,14),w-28,lh=18)
    yy=para(x+14,yy+4,why,F(SANS,12),w-28,fill=NAVY2,lh=16)
    chip(x+14,hy+274,status,TEAL if status=="CONFIRMED" else NAVY2)
    text(x+w-14,hy+277,"5 DEC",F(SANS,11),GREY,"ra")

# ---------- KPI STRIP (tengah) ----------
ky=502
rr((24,ky,1000,ky+74),12,NAVY)
text(40,ky+9,"DAY IN NUMBERS",F(SANS,12),GOLD)
KPIS=[("12+","Ukraine dead","1"),("123","drones launched","1"),("8","Reko hostages dead","2"),
      ("1961","first execution since","3"),("1.15M","Gambia voters","4"),("5","tankers claimed","9")]
for i,(big,small,sup) in enumerate(KPIS):
    x=40+i*160
    text(x,ky+28,big,F(SERIF,27),(255,255,255))
    text(x+d.textlength(big,font=F(SERIF,27))+3,ky+28,sup,F(SANS,12),GOLD)
    text(x,ky+58,small,F(SANSR,11),(190,205,235))
    if i: d.line((x-14,ky+14,x-14,ky+62),fill=(60,86,140),width=2)

# ---------- CARDS 4-13 + MAP RIGHT ----------
def icon(kind,x,y,s):
    d.rounded_rectangle((x,y,x+s,y+s),8,fill=(232,238,248))
    cx,cy=x+s/2,y+s/2
    if kind=="ballot":
        d.rectangle((cx-16,cy-4,cx+16,cy+18),fill=NAVY2); d.ellipse((cx-8,cy-20,cx+8,cy-4),fill=GOLD,outline=INK)
    elif kind=="missile":
        d.line((cx-18,cy+18,cx+12,cy-12),fill=RED,width=5)
        d.polygon([(cx+18,cy-18),(cx+6,cy-16),(cx+16,cy-6)],fill=INK)
        d.arc((cx-22,cy-22,cx+22,cy+22),200,340,fill=TEAL,width=4)
    elif kind=="tent":
        d.polygon([(cx-20,cy+12),(cx,cy-16),(cx+20,cy+12)],fill=TEAL)
        d.polygon([(cx-7,cy+12),(cx,cy-2),(cx+7,cy+12)],fill=(20,60,58))
        d.line((x+4,cy+19,x+s-4,cy+19),fill=SKY,width=4)
    elif kind=="forum":
        d.arc((cx-20,cy-18,cx+20,cy+22),180,360,fill=NAVY2,width=5)
        for i in range(4): d.line((cx-16+i*11,cy+2,cx-16+i*11,cy+18),fill=NAVY2,width=4)
        d.line((cx-22,cy+20,cx+22,cy+20),fill=GOLD,width=4)
    elif kind=="convoy":
        d.rectangle((cx-20,cy-2,cx+14,cy+14),fill=(70,70,80)); d.rectangle((cx-12,cy-14,cx+4,cy-2),fill=SKY)
        for wx in (cx-12,cx+6): d.ellipse((wx-5,cy+11,wx+5,cy+21),fill=INK)
        for dx,dy in ((14,-16),(20,-6),(10,-24)): d.ellipse((cx+dx,cy+dy,cx+dx+7,cy+dy+7),fill=GREY)
    elif kind=="tanker":
        d.polygon([(cx-22,cy+8),(cx+22,cy+8),(cx+14,cy+20),(cx-14,cy+20)],fill=(50,58,74))
        d.rectangle((cx-14,cy-2,cx+10,cy+8),fill=(120,130,148))
        d.polygon([(cx+2,cy-22),(cx+10,cy-6),(cx-4,cy-6)],fill=(255,130,40))
        d.line((x+3,cy+23,x+s-3,cy+23),fill=SKY,width=3)
    elif kind=="f1":
        d.polygon([(cx-24,cy+12),(cx-6,cy+2),(cx+16,cy+4),(cx+24,cy+12)],fill=RED)
        d.rectangle((cx-4,cy-10,cx+6,cy+3),fill=INK)
        for wx in (cx-15,cx+14): d.ellipse((wx-7,cy+8,wx+7,cy+22),fill=INK)
        d.line((cx-24,cy-14,cx-24,cy+12),fill=INK,width=3)
    elif kind=="ball":
        d.ellipse((cx-19,cy-19,cx+19,cy+19),fill=(255,255,255),outline=INK,width=2)
        d.polygon([(cx,cy-8),(cx+8,cy-2),(cx+5,cy+8),(cx-5,cy+8),(cx-8,cy-2)],fill=INK)
    elif kind=="sun":
        d.ellipse((cx-12,cy-12,cx+12,cy+12),fill=(255,160,40))
        for a in range(0,360,45):
            d.line((cx+16*math.cos(math.radians(a)),cy+16*math.sin(math.radians(a)),
                    cx+23*math.cos(math.radians(a)),cy+23*math.sin(math.radians(a))),fill=RED,width=3)
        d.line((cx-16,cy+16,cx+16,cy-16),fill=RED,width=4)
    else:  # asteroid probe
        d.polygon([(cx-6,cy-14),(cx+14,cy-6),(cx+8,cy+14),(cx-14,cy+8)],fill=(140,120,100))
        d.rectangle((cx-26,cy-4,cx-14,cy+4),fill=SKY); d.line((cx-14,cy,cx-6,cy),fill=INK,width=3)
        for dx,dy in ((-20,-18),(18,-18),(20,16)): d.ellipse((cx+dx,cy+dy,cx+dx+4,cy+dy+4),fill=GOLD)

CARDS=[
 (4,"AFRICA . VOTE","ballot","Gambia marble vote: Barrow seeks 3rd term","1.15M voters, 7 candidates; polls close 17:00 UTC.","CONFIRMED"),
 (5,"ASIA . AIR DEFENCE","missile","Saudi: Houthi missile downed over Riyadh","Intercept reported for a 3rd straight night.","REPORTED"),
 (6,"ASIA . WEATHER","tent","Gaza winter storms flood tent camps","12 camps, 1,000+ shelters hit by flooding.","REPORTED"),
 (7,"ASIA . DIPLOMACY","forum","Doha Forum opens, 6,750 delegates","Guterres + MI6 chief warn on AI risks.","OFFICIAL"),
 (8,"S. AMERICA . POLITICS","convoy","Venezuela: stones at Machado convoy","Leader unhurt after convoy attacked.","CONFIRMED"),
 (9,"ASIA . GULF","tanker","Iran IRGC claims 5 tankers exploded","Claim in the Gulf; never confirmed.","CLAIM"),
 (10,"ASIA . F1","f1","Hadjar takes first pole in Abu Dhabi","Maiden pole position confirmed.","CONFIRMED"),
 (11,"EUROPE . FOOTBALL","ball","Chelsea beat 10-man Liverpool 3-0","Red card, then three unanswered goals.","CONFIRMED"),
 (12,"OCEANIA . HEAT","sun","Sydney fire bans as heat nears 40C","Total fire bans declared officially.","OFFICIAL"),
 (13,"ASIA . SPACE","asteroid","China Tianwen-2 samples Kamo'oalewa","Asteroid sampling 03:59 UTC.","OFFICIAL"),
]
cy0=592
for i,(n,kick,kind,head,body,status) in enumerate(CARDS):
    col,row=i%2,i//2; x=24+col*322; y=cy0+row*104; w=312
    rr((x,y,x+w,y+96),10,(26,34,56),outline=(70,86,130),width=2)
    icon(kind,x+10,y+12,58); num_badge(x+20,y+20,n,fill=RED,r=11)
    text(x+78,y+9,kick,F(SANS,10),GOLD)
    yy=para(x+78,y+23,head,F(SANS,14),w-90,fill=(245,247,252),lh=17,maxlines=3)
    para(x+78,max(yy+1,y+62),body,F(SANSR,11),w-90,fill=(185,198,220),lh=14,maxlines=2)
    text(x+w-10,y+80,status,F(SANS,9),(120,230,200) if status in("CONFIRMED","OFFICIAL") else (255,150,130),"ra")

# map panel right
mx,my,mw,mh=676,592,324,512
rr((mx,my,mx+mw,my+mh),12,(222,236,244),outline=LINE,width=2)
text(mx+16,my+12,"WORLD MAP - PINS 1-13",F(SANS,13),NAVY)
text(mx+16,my+32,"every pictured story, placed",F(SANSR,11),(170,205,225))
# simplified continents (whole-world blobs, recognisable)
LAND=(168,196,150); LAND2=(140,178,132)
def land(pts,fill=LAND): d.polygon([(mx+px,my+py) for px,py in pts],fill=fill,outline=(110,140,104))
land([(20,116),(52,84),(104,72),(142,84),(148,108),(122,128),(104,146),(92,166),(70,158),(48,146),(26,138)])  # N America
land([(88,192),(116,184),(134,206),(124,252),(106,298),(94,300),(86,244),(80,210)])                            # S America
land([(150,92),(182,76),(214,82),(232,100),(210,118),(186,112),(168,122),(150,112)])                           # Europe
land([(156,138),(198,128),(226,146),(222,188),(200,240),(182,252),(166,206),(150,168)])                        # Africa
land([(214,84),(268,68),(306,84),(308,118),(282,140),(258,128),(238,142),(220,118)])                           # Asia
land([(240,148),(268,144),(278,172),(258,196),(244,176)],LAND2)                                                # SE Asia
land([(252,236),(296,228),(310,254),(288,276),(256,268),(246,252)])                                            # Australia
PINS={1:(200,100),2:(248,124),3:(84,122),4:(158,162),5:(228,138),6:(214,124),7:(242,154),
      8:(104,204),9:(234,170),10:(262,184),11:(172,94),12:(288,254),13:(296,102)}
for n,(px,py) in PINS.items():
    num_badge(mx+px,my+py,n,fill=RED if n<=3 else NAVY2,r=10)
text(mx+16,my+322,"TIMELINE (UTC)",F(SANS,12),NAVY)
TL=[("03:59","Tianwen-2 samples asteroid 13"),("17:00","Gambia polls close 4"),
    ("19:17","Fort Hood execution 3"),("all day","Ukraine strikes, power cuts 1")]
ty=my+344
for t,s in TL:
    text(mx+16,ty,t,F(SANS,12),RED); text(mx+78,ty,s,F(SANSR,12),INK); ty+=24
d.line((mx+16,ty+2,mx+mw-16,ty+2),fill=LINE,width=2)
para(mx+16,ty+10,"Status key: CONFIRMED / OFFICIAL = verified. REPORTED = single-source. CLAIM = asserted, unconfirmed.",
     F(SANSR,11),mw-32,fill=(60,64,76),lh=15)

# ---------- ALSO (dark band) 14-33 ----------
ALSO=[
 ("Bitcoin drops ~$40.8-42k; $4.3B liquidations","DATA"),
 ("DR Congo: Uvira rebel push condemned","OFFICIAL"),
 ("New Zealand recount: Labour no majority","OFFICIAL"),
 ("Greece cyberattack hits tax portal","BBC"),
 ("Bolivia diesel strike bites transport","WIRE"),
 ("Uganda bus crash leaves 10 dead","WIRE"),
 ("Italy: Meloni addresses parliament","WIRE"),
 ("Lebanon: Hezbollah vows to keep arms","WIRE"),
 ("India: Modi at summit talks","WIRE"),
 ("Ukraine ZNPP runs on diesel generators","IAEA"),
 ("Mauritania boat capsizes off coast","AFP"),
 ("Brazil: Bolsonaro sentence upheld","WIRE"),
 ("Chess: Sindarov-Gukesh clash","FIDE"),
 ("SpaceX launches NROL-132 payload","OFFICIAL"),
 ("Uganda / Sudan RSF border tensions","WIRE"),
 ("Germany: Mercedes 7B deal signed","WIRE"),
 ("France tightens tourist visa rules","WIRE"),
 ("Wall Street stress test published","DATA"),
 ("India: SpiceJet halts flights 5-10 Dec","OFFICIAL"),
 ("Ukraine: Kaniv dam road shut after strikes","CONFIRMED"),
]
ay=1120
rr((24,ay,1000,ay+296),12,DARK)
text(40,ay+12,"ALSO ON 5 DECEMBER",F(SANS,15),GOLD)
text(984,ay+14,"source at right of every item",F(SANSR,11),(170,182,210),"ra")
for i,(s,src) in enumerate(ALSO):
    col,row=i//10,i%10; x=40+col*488; y=ay+44+row*25
    num_badge(x+10,y+8,14+i,fill=(52,66,110),r=10)
    text(x+28,y,s,F(SANSR,13),(238,240,248))
    text(x+472,y+1,src,F(SANS,10),GOLD,"ra")
    if row<9: d.line((x,y+21,x+472,y+21),fill=(44,52,80),width=1)

# ---------- DATE CHECK + FOOTER ----------
dy=1432
rr((24,dy,1000,dy+66),12,(255,244,214),outline=GOLD,width=2)
text(40,dy+9,"DATE CHECK - left out, not 5 December:",F(SANS,14),RED)
text(40,dy+33,"F-16 Hormuz  -  Fujian tunnel 26  -  Bolton 6 months  -  US jobs -6,000  -  Tunisia 23  -  Sarov   (all 4 December)",
     F(SANSR,14),INK)
fy=1512
d.line((24,fy,1000,fy),fill=LINE,width=2)
text(24,fy+10,"33 stories  -  13 pictured  -  6 continents  -  heroes: Ukraine / Pakistan / USA",F(SANS,12),NAVY2)
text(1000,fy+10,"Saturday 5 December 2026 - final results only",F(SANSR,12),GREY,"ra")
text(24,fy+32,"Legend: red pins = heroes 1-3, navy pins = cards 4-13. CLAIM items are labelled and never stated as fact.",
     F(SANSR,11),GREY)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print("wrote",out,img.size)
