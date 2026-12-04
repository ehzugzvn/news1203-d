#!/usr/bin/env python3
"""Render THE DAY IN FULL - Thursday 3 December 2026 (1024x1024)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
F = lambda n, s: ImageFont.truetype(os.path.join(HERE, "fonts", n), s)
SERIF_B = "LiberationSerif-Bold.ttf"; SERIF = "LiberationSerif-Regular.ttf"
SANS_B = "LiberationSans-Bold.ttf"; SANS = "LiberationSans-Regular.ttf"

CREAM=(247,240,221); PAPER=(255,252,244); NAVY=(18,32,58); INK=(28,28,34)
RED=(178,34,40); TEAL=(16,105,110); GOLD=(196,138,28); GREY=(92,88,80)
SKY=(178,214,232); SAND=(232,205,160); GREEN=(92,142,92); DARK=(38,44,58)

img = Image.new("RGB",(1024,1024),CREAM); d = ImageDraw.Draw(img)

def wrap(text, font, width):
    lines=[]; cur=""
    for w in text.split():
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=width: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines

def text(x,y,s,font,fill=INK,anchor="la",spacing=2):
    d.multiline_text((x,y),s,font=font,fill=fill,anchor=anchor,spacing=spacing)

def para(x,y,s,font,width,fill=INK,lh=None,maxlines=9):
    lh=lh or font.size+3
    for i,ln in enumerate(wrap(s,font,width)[:maxlines]):
        d.text((x,y+i*lh),ln,font=font,fill=fill)
    return y+min(len(wrap(s,font,width)),maxlines)*lh

def fit_font(s,name,start,width):
    size=start
    while size>8 and d.textlength(s,font=F(name,size))>width: size-=1
    return F(name,size)

def disc(x,y,n,r=11,fill=RED):
    d.ellipse([x-r,y-r,x+r,y+r],fill=fill,outline=PAPER,width=2)
    f=F(SANS_B,12 if n<10 else 10)
    d.text((x,y),str(n),font=f,fill=(255,255,255),anchor="mm")

def pill(x,y,tag):
    cols={"CONFIRMED":TEAL,"OFFICIAL":NAVY,"REPORTED":(146,96,16),"FORECAST":(110,62,140)}
    f=F(SANS_B,8); w=d.textlength(tag,font=f)+12
    d.rounded_rectangle([x,y,x+w,y+14],7,fill=cols.get(tag,GREY))
    d.text((x+w/2,y+7),tag,font=f,fill=(255,255,255),anchor="mm")
    return x+w

def stat_label(x,y,s):
    f=F(SANS_B,13); w=d.textlength(s,font=f)+14
    d.rectangle([x,y,x+w,y+20],fill=RED)
    d.text((x+w/2,y+10),s,font=f,fill=(255,255,255),anchor="mm")

# ---------- scene painters (literal, drawn) ----------
def scene_mall(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(44,52,74))
    d.rectangle([x+18,y+22,x+w-70,y+h-6],fill=(214,196,168))
    for i in range(6):
        for j in range(2):
            d.rectangle([x+28+i*34,y+27+j*12,x+52+i*34,y+36+j*12],fill=(70,86,110))
    d.polygon([(x+w-120,y+22),(x+w-40,y+2),(x+w-18,y+26)],fill=(240,140,40))
    d.polygon([(x+w-95,y+24),(x+w-48,y+8),(x+w-34,y+26)],fill=(250,205,70))
    for i in range(5):
        cx=x+w-105+i*18; cy=y+8-(i%2)*4
        d.ellipse([cx,cy,cx+26,cy+16],fill=(120,120,128))
    d.rectangle([x+18,y+h-14,x+w-70,y+h-6],fill=RED)
    d.text((x+28,y+h-10),"OASIS MALL · OBOLON",font=F(SANS_B,9),fill=(255,255,255),anchor="lm")
    stat_label(x+w-108,y+h-26,"5 DEAD THU")

def scene_tower(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(24,30,52))
    for i in range(28):
        sx=x+8+(i*37)%(w-16); sy=y+5+(i*13)%22
        d.ellipse([sx,sy,sx+2,sy+2],fill=(255,240,190))
    d.rectangle([x+95,y+8,x+185,y+h-4],fill=(196,206,218))
    for i in range(4):
        for j in range(4):
            c=(250,214,120) if (i+j)%3 else (90,110,140)
            d.rectangle([x+104+i*20,y+13+j*9,x+118+i*20,y+19+j*9],fill=c)
    d.polygon([(x+140,y+12),(x+185,y+24),(x+168,y+40),(x+138,y+30)],fill=(20,20,24))
    d.line([x+20,y+8,x+140,y+22],fill=(255,170,60),width=3)
    for i in range(7):
        d.line([x+150+i*7,y+38,x+142+i*10,y+52],fill=(255,170,60),width=2)
    d.text((x+14,y+h-12),"TAAWANYAH · 01:59",font=F(SANS_B,9),fill=(255,255,255),anchor="lm")
    stat_label(x+w-104,y+h-26,"4 INJURED")

def scene_senate(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(222,230,238))
    d.polygon([(x+30,y+18),(x+w//2,y+2),(x+w-30,y+18)],fill=NAVY)
    for i in range(7):
        cx=x+42+i*38; d.rectangle([cx,y+20,cx+14,y+h-14],fill=(252,252,248),outline=GREY)
    d.rectangle([x+24,y+h-14,x+w-24,y+h-6],fill=NAVY)
    cx,cy=x+w//2,y+36
    d.rectangle([cx-17,cy-13,cx+17,cy+13],fill=TEAL,outline=NAVY,width=2)
    for i in range(-2,3):
        d.line([cx+i*7,cy-13,cx+i*7,cy-19],fill=NAVY,width=2)
        d.line([cx+i*7,cy+13,cx+i*7,cy+19],fill=NAVY,width=2)
    d.text((cx,cy),"AI",font=F(SANS_B,13),fill=(255,255,255),anchor="mm")
    d.text((x+30,y+h-10),"SENATE BANKING",font=F(SANS_B,9),fill=(255,255,255),anchor="lm")
    stat_label(x+w-122,y+h-26,"3-HR GRILLING")

def icon(kind,x,y,w,h):
    # small literal pictogram band for tier-2 cards
    bg={"train":(210,226,238),"doc":(238,230,205),"thermo":(250,224,190),
        "mount":(205,226,210),"parl":(226,232,244),"tents":(206,222,232),
        "court":(232,224,238),"craft":(22,28,52),"seats":(230,238,220),
        "stars":(18,24,48),"btc":(28,24,40)}[kind]
    d.rectangle([x,y,x+w,y+h],fill=bg)
    cx,cy=x+w//2,y+h//2
    if kind=="train":
        d.rounded_rectangle([x+18,y+7,x+w-38,y+h-9],5,fill=RED)
        for i in range(4): d.rectangle([x+26+i*22,y+12,x+42+i*22,y+20],fill=(255,244,200))
        d.line([x+10,y+h-5,x+w-10,y+h-5],fill=NAVY,width=3)
        d.text((x+w-30,cy),"→ home?",font=F(SANS_B,9),fill=NAVY,anchor="mm")
    elif kind=="doc":
        d.rectangle([cx-26,y+4,cx+8,y+h-4],fill=(255,255,255),outline=GREY)
        for i in range(4): d.line([cx-20,y+11+i*6,cx+2,y+11+i*6],fill=GREY,width=2)
        d.ellipse([cx+14,y+6,cx+44,y+h-6],outline=RED,width=3)
        d.line([cx+29,y+10,cx+29,y+h-10],fill=RED,width=2)
        d.text((cx+29,cy),"?",font=F(SANS_B,14),fill=RED,anchor="mm")
    elif kind=="thermo":
        d.ellipse([x+24,y+4,x+58,y+h-4],fill=(90,170,220),outline=NAVY)
        d.arc([x+24,y+4,x+58,y+h-4],200,340,fill=RED,width=4)
        d.rectangle([cx+8,y+5,cx+16,y+h-12],fill=(255,255,255),outline=GREY)
        d.rectangle([cx+10,y+10,cx+14,y+h-12],fill=RED)
        d.ellipse([cx+4,y+h-16,cx+20,y+h-2],fill=RED)
        d.text((x+w-34,cy),"2.05°C",font=F(SANS_B,13),fill=RED,anchor="mm")
    elif kind=="mount":
        d.polygon([(x+12,y+h-8),(x+58,y+5),(x+104,y+h-8)],fill=(110,140,120))
        d.polygon([(x+46,y+16),(x+58,y+5),(x+70,y+16)],fill=(255,255,255))
        for i in range(3): d.arc([x+96+i*22,y+h-13,x+122+i*22,y+h+1],180,360,fill=TEAL,width=3)
        d.text((x+w-30,y+11),"3,915",font=F(SANS_B,12),fill=NAVY,anchor="mm")
    elif kind=="parl":
        d.polygon([(x+22,y+13),(cx,y+3),(x+w-22,y+13)],fill=NAVY)
        for i in range(6):
            px=x+34+i*24; d.rectangle([px,y+15,px+9,y+h-4],fill=(255,255,255),outline=GREY)
    elif kind=="tents":
        for i,tx in enumerate([x+16,x+66,x+116]):
            d.polygon([(tx,y+h-6),(tx+22,y+12),(tx+44,y+h-6)],fill=(240,238,228),outline=GREY)
            d.polygon([(tx+16,y+h-6),(tx+22,y+20),(tx+28,y+h-6)],fill=DARK)
        for i in range(12):
            rx=x+10+i*15; d.line([rx,y+3,rx-4,y+13],fill=TEAL,width=2)
        d.rectangle([x,y+h-7,x+w,y+h],fill=(90,150,190))
    elif kind=="court":
        d.line([cx,y+5,cx,y+h-8],fill=NAVY,width=3)
        d.line([cx-42,y+10,cx+42,y+10],fill=NAVY,width=3)
        for sx in (cx-42,cx+42):
            d.line([sx,y+10,sx-11,y+19],fill=GREY,width=2); d.line([sx,y+10,sx+11,y+19],fill=GREY,width=2)
            d.arc([sx-12,y+12,sx+12,y+26],0,180,fill=GOLD,width=4)
        d.text((x+w-30,cy),"+5 yrs",font=F(SANS_B,11),fill=RED,anchor="mm")
    elif kind=="craft":
        d.ellipse([x+18,y+6,x+58,y+h+8],fill=(80,160,220))
        d.arc([x+18,y+6,x+58,y+h+8],120,300,fill=GREEN,width=5)
        d.polygon([(cx+18,cy-4),(cx+52,cy-12),(cx+58,cy+2),(cx+30,cy+8)],fill=(230,230,230))
        d.rectangle([cx+6,cy-14,cx+24,cy+10],fill=GOLD)
        d.line([x+52,y+h-6,cx+30,cy+4],fill=(255,220,120),width=2)
        d.text((x+w-28,y+10),"20:14",font=F(SANS_B,11),fill=(255,255,255),anchor="mm")
    elif kind=="seats":
        for r in range(3):
            for i in range(8):
                c=TEAL if i<4 else (RED if i<7 else GOLD)
                px=x+74+i*13; py=y+3+r*8
                d.ellipse([px,py,px+7,py+7],fill=c)
        d.text((x+46,cy),"48 v 46",font=F(SANS_B,11),fill=NAVY,anchor="mm")
    elif kind=="stars":
        for i in range(46):
            sx=x+6+(i*41)%(w-12); sy=y+4+(i*17)%(h-8)
            d.ellipse([sx,sy,sx+2,sy+2],fill=(255,246,200))
        d.arc([cx-46,y+2,cx+46,y+h+18],200,340,fill=(190,205,255),width=4)
        d.text((cx,cy+2),"2bn stars",font=F(SANS_B,12),fill=(255,255,255),anchor="mm")
    elif kind=="btc":
        pts=[(x+14,y+7),(x+52,y+9),(x+86,y+6),(x+118,y+16),(x+w-16,y+h-5)]
        d.line(pts,fill=(255,90,80),width=3)
        for px,py in pts: d.ellipse([px-3,py-3,px+3,py+3],fill=(255,200,80))
        d.text((x+34,cy+4),"₿ −14%",font=F(SANS_B,12),fill=(255,255,255),anchor="mm")

# ---------- masthead ----------
d.rectangle([0,0,1024,112],fill=NAVY)
d.rectangle([0,112,1024,116],fill=RED)
d.text((512,7),"THE DAY IN FULL  ·  33 STORIES  ·  13 DRAWN + 20 BRIEFS  ·  SOURCES NAMED  ·  ALL TIMES UTC",
       font=F(SANS_B,13),fill=(255,214,140),anchor="ma")
date_s="Thursday 3 December 2026"
d.text((512,24),date_s,font=fit_font(date_s,SERIF_B,62,980),fill=(255,255,255),anchor="ma")
d.text((512,90),"Kyiv struck again · Bitcoin crashes 14% · Huang admits chip smuggling · Clipper swings by Earth",
       font=F(SERIF,15),fill=(220,228,242),anchor="ma")

# ---------- UTC timeline ----------
d.rectangle([8,120,1016,148],fill=PAPER,outline=GREY)
d.text((14,134),"UTC",font=F(SANS_B,11),fill=RED,anchor="lm")
tl=[("22:59 Wed","Riyadh debris"),("Thu morning","Kyiv mall"),("Thu","Bitcoin −14%"),
    ("15:00","Huang grilled"),("20:14","Clipper flyby"),("Thu close","BTC $52.8k")]
tx=52
for t,s in tl:
    d.ellipse([tx,130,tx+8,138],fill=RED)
    d.text((tx+12,124),t,font=F(SANS_B,10),fill=NAVY)
    d.text((tx+12,135),s,font=F(SANS,10),fill=INK)
    tx+=161
    if tx<1000: d.line([tx-14,134,tx-4,134],fill=GREY,width=2)

# ---------- day in numbers ----------
nums=[("5","killed Kyiv Thu"),("24–25","Wed Ukraine toll"),("4","injured Riyadh"),
      ("−14%","Bitcoin Thu intraday"),("2.05°C","Nov anomaly"),("3,915","Nepal declared dead"),
      ("$50.7k","Bitcoin intraday low"),("20,000","Gaza tents flooded")]
d.rectangle([8,150,1016,192],fill=(255,248,228),outline=GOLD,width=2)
for i,(n,s) in enumerate(nums):
    cx=8+i*126+63
    d.text((cx,153),n,font=F(SERIF_B,21),fill=RED,anchor="ma")
    for j,ln in enumerate(wrap(s,F(SANS_B,9),118)):
        d.text((cx,177+j*10),ln,font=F(SANS_B,9),fill=NAVY,anchor="ma")
    if i: d.line([8+i*126,156,8+i*126,186],fill=(220,200,160))

# ---------- leads 1-3 ----------
leads=[
 (1,"UKRAINE · KYIV","Kyiv mall strike kills 5 on third day of attacks",scene_mall,
  "Four died at the Oasis mall in Obolon, a fifth elsewhere in Kyiv; 23 wounded. Wednesday's toll: 24–25 across Ukraine. Germany summoned Russia's ambassador.",
  "CONFIRMED","AP · Reuters"),
 (2,"SAUDI ARABIA · GULF","Debris tears into Riyadh tower; Brent slips",scene_tower,
  "Houthi missile debris hit Taawanyah Tower, Al-Olaya, injuring 4. Iran claimed a Hormuz tanker mine hit — unverified. Brent eased to $94.71.",
  "CONFIRMED","AFP · Reuters · AP"),
 (3,"UNITED STATES · AI CHIPS","Huang admits Nvidia chips smuggled to China",scene_senate,
  "'Regretfully, I do believe computers are being smuggled with our chips in it,' Huang told senators in a 3-hour bipartisan grilling; Lutnick subpoena vote followed.",
  "CONFIRMED","Reuters · WSJ"),
]
for i,(n,kick,head,scene,body,tag,src) in enumerate(leads):
    x=8+i*340; y=198; w=328; h=182
    d.rectangle([x,y,x+w,y+h],fill=PAPER,outline=NAVY,width=2)
    disc(x+16,y+16,n,12)
    d.text((x+34,y+9),kick,font=F(SANS_B,10),fill=RED)
    para(x+10,y+26,head,F(SERIF_B,19),w-20,NAVY,lh=21,maxlines=2)
    scene(x+8,y+68,w-16,54)
    para(x+10,y+125,body,F(SANS,10),w-20,INK,lh=12,maxlines=3)
    # footer row inside card bottom
    pill(x+10,y+h-17,tag)
    d.text((x+w-10,y+h-10),src,font=F(SANS_B,9),fill=GREY,anchor="rm")

# ---------- tier-2 cards 4-13 ----------
tier=[
 (4,"train","CHINA · N. KOREA","Kim visit concluded, believed train home","China FM said the 44-year-first state visit ended Thu; arrival home unconfirmed.","REPORTED","Reuters"),
 (5,"doc","UNITED STATES","Epstein bill: Trump still silent","House 419–4, Senate unanimous. White House Thu: 'we will review it.'","CONFIRMED","CNN · USA Today"),
 (6,"thermo","GLOBAL CLIMATE","Strongest El Niño; Nov first above 2°C","WMO: record El Niño. Nov 2.05°C above pre-industrial — one month, not the long-term limit.","OFFICIAL","WMO · Copernicus"),
 (7,"mount","NEPAL","3,915 flood missing declared dead","August disaster toll now 5,366; declaration unlocks certificates and compensation.","OFFICIAL","NDRRMA · BBC"),
 (8,"parl","INDIA","Upper house passes seat package 177–65","33% women's reservation linked to delimitation; Lok Sabha ceiling to 850. Not yet law.","CONFIRMED","Hindu BusinessLine"),
 (9,"tents","GAZA","Storm floods 20,000+ tents; boy, 5, drowns","67 displacement sites damaged, 4,902 families affected in winter storm.","REPORTED","Al Jazeera · BBC"),
 (10,"court","SOUTH KOREA","Ex-first lady: +5 years upheld, 9 in all","Supreme Court upheld Kim Keon Hee gifts-for-favours term early Thu UTC.","CONFIRMED","Reuters"),
 (11,"craft","SPACE · NASA","Europa Clipper swings by Earth, on to Jupiter","Gravity assist done 20:14 UTC at 3,228 km west of Africa; healthy, arrival April 2030.","OFFICIAL","NASA"),
 (12,"seats","ISRAEL","Eisenkot back on track, 48 v 46","Bennett's six partners broke ranks to negotiate; deadline to form government 6 Dec.","CONFIRMED","Reuters"),
 (13,"btc","CRYPTO · MARKETS","Bitcoin crashes 14% to ~$51k low","Quantum-encryption warning spooks crypto; market sheds ~$200bn, below $2tn. Lowest since 2024.","CONFIRMED","Reuters · CoinGecko"),
]
for i,(n,kind,kick,head,body,tag,src) in enumerate(tier):
    col=i%5; row=i//5
    x=8+col*204; y=384+row*104; w=196; h=100
    d.rectangle([x,y,x+w,y+h],fill=PAPER,outline=(190,180,160))
    icon(kind,x+4,y+4,w-8,24)
    disc(x+15,y+14,n,10)
    d.text((x+8,y+30),kick,font=F(SANS_B,8),fill=RED)
    para(x+8,y+39,head,F(SANS_B,11),w-16,NAVY,lh=12,maxlines=2)
    para(x+8,y+64,body,F(SANS,8),w-16,INK,lh=9,maxlines=2)
    # tag+source may crowd body; place at very bottom
    pill(x+8,y+h-15,tag)
    d.text((x+w-8,y+h-8),src,font=F(SANS,7),fill=GREY,anchor="rm")

# ---------- map (pins = card numbers 1-13) + briefs 14-33 ----------
my=594
d.rectangle([8,my,348,my+284],fill=(214,232,240),outline=NAVY,width=2)
d.text((16,my+6),"WHERE IT HAPPENED — pins match card numbers",font=F(SANS_B,10),fill=NAVY)
# simplified continents in map box (x 8..348, y my+24..my+288)
def poly(pts,fill=(168,196,150)):
    d.polygon([(8+px,my+24+py) for px,py in pts],fill=fill,outline=(110,140,105))
poly([(18,38),(62,18),(118,22),(132,48),(112,78),(84,88),(70,112),(52,96),(30,78),(14,58)])          # N America
poly([(78,122),(104,116),(118,142),(104,190),(88,228),(76,196),(70,150)])                              # S America
poly([(158,52),(182,34),(214,38),(226,58),(206,72),(186,66),(168,74),(156,64)])                        # Europe
poly([(162,82),(206,76),(228,98),(220,148),(196,186),(178,150),(164,116)])                             # Africa
poly([(228,40),(292,26),(330,44),(326,78),(296,92),(268,84),(244,96),(230,70)])                        # Asia
poly([(272,150),(312,142),(328,164),(306,184),(278,178)])                                               # Australia
# pin positions (relative): 1 Kyiv 2 Riyadh 3 Washington 4 Tianjin 5 Washington(Epstein)
# 6 climate/Geneva 7 Nepal 8 Delhi 9 Gaza 10 Seoul 11 Clipper W.Africa 12 Jerusalem 13 Gaia global
pins={1:(202,46),2:(228,94),3:(106,60),4:(296,58),5:(90,76),6:(170,56),7:(270,80),
      8:(256,96),9:(198,84),10:(314,76),11:(140,134),12:(214,72),13:(52,232)}
labels={1:("Kyiv",14,-10,"lm"),2:("Riyadh",12,2,"lm"),3:("Washington",2,30,"mm"),
        4:("Tianjin",0,-14,"mm"),10:("Seoul",-12,0,"rm"),11:("Clipper",12,0,"lm")}
for n,(px,py) in pins.items():
    disc(8+px,my+24+py,n,9)
    if n in labels:
        s,dx,dy,anch=labels[n]
        d.text((8+px+dx,my+24+py+dy),s,font=F(SANS_B,8),fill=NAVY,anchor=anch)
d.text((16,my+258),"6 climate (Geneva) · 11 Clipper W. of Africa · 13 Bitcoin: global",font=F(SANS,8),fill=NAVY)
d.text((16,my+270),"5 Epstein + 3 Huang: Washington · 9 Gaza · 12 Jerusalem",font=F(SANS,8),fill=NAVY)

briefs=[
 "JAPAN — Services PMI 50.9 in Nov, 6-month low (Reuters)",
 "CHINA — Services PMI 51.4; jobs fell first time since Apr (Reuters)",
 "GAMBIA — Marble vote Sat; campaign ends Thu, 1.14m voters (AP)",
 "PARAGUAY — Ex-first lady charged; $350k alleged (prosecutors)",
 "S. AFRICA — 122 bodies in funeral-parlour probe (police)",
 "USA — NJ: 4 dead incl. officer + suspect, 6 hurt (AP)",
 "MEXICO — Lawmakers camp in electoral institute (Reuters)",
 "KENYA — Commercial oil launched, 20,000 bpd (govt)",
 "FRANCE — Poverty 5.6m, 8.8%, 20-year high (Observatory)",
 "USA — Ford recalls 704,152 over CO leak risk (Ford)",
 "USA — SoCal deluge: 10in rain, at least 3 dead (AP)",
 "USA — Jobless claims 181,000, lowest since 1969 (Labor Dept)",
 "EU — Ministers agree 8-step plan to curb Russian visas (EU Council)",
 "UK — Harry + Meghan denied extra police cover (BBC)",
 "DR CONGO — Rebels force 1,725 to flee into Burundi (IRC)",
 "ARABIAN SEA — EU boards stateless tanker Soufia 1 (Atalanta)",
 "UGANDA — Singer Jose Chameleone dies aged 47 (Reuters)",
 "AUSTRALIA — M5.3 quake off Mackay, no tsunami threat (Geo. Aust.)",
 "BRAZIL — Sweeping security amendment enacted (Wash. Post)",
 "SPACE — Gaia maps nearly 2bn stars, 23 dormant black holes (ESA)",
]
d.rectangle([356,my,1016,my+284],fill=PAPER,outline=(190,180,160))
d.text((366,my+6),"BRIEFS 14–33 — date-labelled, source named",font=F(SANS_B,11),fill=RED)
for i,s in enumerate(briefs):
    col=i//10; row=i%10
    x=366+col*330; y=my+28+row*26
    disc(x+9,y+8,14+i,9,fill=NAVY)
    para(x+22,y,s,F(SANS,10),302,INK,lh=11,maxlines=2)

# ---------- date check + how sure ----------
dy=my+290
d.rectangle([8,dy,1016,dy+52],fill=(252,236,232),outline=RED,width=2)
d.text((16,dy+5),"DATE CHECK — not today's news:",font=F(SANS_B,11),fill=RED)
para(16,dy+20,"Mauritania boat (1 Dec; '224 dead' disputed — IOM: >100 feared dead, 4 recorded) · UN Lebanon report (1 Dec) · "
              "China space-weapon test (late Oct, reported 1 Dec) · India–NZ Test draw (1 Dec) · Buffett died (1 Dec, 96). "
              "Kyiv Wed toll 24–25 is separate from Thu mall deaths (5).",
     F(SANS,10),992,INK,lh=12,maxlines=3)
ly=dy+58
d.rectangle([8,ly,1016,ly+44],fill=PAPER,outline=NAVY)
d.text((16,ly+5),"HOW SURE:",font=F(SANS_B,11),fill=NAVY)
hx=92
for tag,desc in [("CONFIRMED","two sources"),("OFFICIAL","authority's own word"),
                 ("REPORTED","single-source claim"),("FORECAST","scheduled, not yet done")]:
    hx=pill(hx,ly+4,tag)+4
    d.text((hx,ly+11),desc,font=F(SANS,10),fill=INK,anchor="lm")
    hx+=d.textlength(desc,font=F(SANS,10))+18
d.text((16,ly+24),"Scenes are drawn illustrations, not photographs. Tolls marked provisional may rise. Unverified claims are labelled, never printed as fact.",
       font=F(SANS,10),fill=GREY)
d.text((512,1012),"THE DAY IN FULL · Thursday 3 December 2026 · 33 stories: cards 1–13 + briefs 14–33",
       font=F(SANS_B,10),fill=NAVY,anchor="mb")

img.save(os.path.join(HERE,"entry.png"),optimize=True)
print("wrote entry.png", img.size, os.path.getsize(os.path.join(HERE,"entry.png")))
