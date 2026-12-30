import io, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageOps
W,H=1600,750
img=Image.new('RGB',(W,H),(18,7,31))
px=img.load()
for y in range(H):
 for x in range(W):
  t=(x/W*0.65+y/H*0.35)
  px[x,y]=(int(18+73*t),int(7+23*t),int(31+151*t))
d=ImageDraw.Draw(img,'RGBA')
F='/usr/share/fonts/truetype/dejavu/'
serif=lambda s:ImageFont.truetype(F+'DejaVuSerif-Bold.ttf',s)
serifi=lambda s:ImageFont.truetype(F+'DejaVuSerif-Italic.ttf',s)
sans=lambda s:ImageFont.truetype(F+'DejaVuSans.ttf',s)
sansb=lambda s:ImageFont.truetype(F+'DejaVuSans-Bold.ttf',s)
mono=lambda s:ImageFont.truetype(F+'DejaVuSansMono.ttf',s)
for r in range(3):
 d.ellipse([1030-r*45,25-r*25,1550+r*45,725+r*25],outline=(196,181,253,70),width=2)
for i in range(60):
 d.ellipse([1015+i*9,35+((i*37)%680),1019+i*9,39+((i*37)%680)],fill=(246,193,119,90))
# terminal pill
d.rounded_rectangle([72,56,650,118],radius=31,fill=(11,4,22,220),outline=(139,92,246),width=2)
for i,c in enumerate([(255,95,87),(254,188,46),(40,200,64)]):
 d.ellipse([100+i*34,78,118+i*34,96],fill=c)
d.text((212,72),'$ whoami',font=mono(27),fill=(196,181,253))
d.text((350,72),'-> GenAI Engineer',font=mono(27),fill=(246,193,119))
d.rectangle([622,72,636,102],fill=(246,193,119))
d.text((72,150),'Aravind Kumar',font=serif(92),fill=(255,255,255))
d.text((72,252),'Arigela',font=serifi(92),fill=(246,170,90))
d.rounded_rectangle([76,378,172,386],radius=4,fill=(246,170,90))
d.text((196,360),'GenAI Engineer - FinTech',font=sansb(34),fill=(255,233,214))
for i,line in enumerate(['MSc FinTech, University of Chester. Building RAG,','MCP & LangGraph systems that turn financial','data into decisions - shipped as live products.']):
 d.text((76,428+i*42),line,font=sans(27),fill=(237,233,254))
badges=[('Python',(55,118,171)),('SQL',(51,103,145)),('RAG',(194,65,12)),('MCP',(109,40,217)),('LangGraph',(21,128,61))]
x=76
for label,col in badges:
 w=44+len(label)*15
 d.rounded_rectangle([x,578,x+w,634],radius=28,fill=col)
 d.text((x+w/2,606),label,font=sansb(23),fill=(255,255,255),anchor='mm')
 x+=w+16
d.text((76,672),'"Biggest risk is not taking risk."',font=serifi(27),fill=(196,181,253))
# photo arch inside same box
url='https://github.com/Aravind1Kumar.png?size=800'
photo=Image.open(io.BytesIO(urllib.request.urlopen(url).read())).convert('RGB')
photo=ImageOps.fit(photo,(400,560))
mask=Image.new('L',(400,560),0)
md=ImageDraw.Draw(mask)
md.pieslice([0,0,400,400],180,360,fill=255)
md.rectangle([0,200,400,560],fill=255)
img.paste(photo,(1100,95),mask)
d=ImageDraw.Draw(img,'RGBA')
d.arc([1100,95,1500,495],180,360,fill=(246,193,119),width=5)
d.line([1100,295,1100,655],fill=(246,193,119),width=5)
d.line([1500,295,1500,655],fill=(246,193,119),width=5)
d.line([1100,655,1500,655],fill=(246,193,119),width=5)
d.ellipse([1292,42,1308,58],fill=(246,193,119))
d.rounded_rectangle([4,4,W-5,H-5],radius=36,outline=(246,193,119,160),width=3)
img.save('assets/hero.png')
print('wrote assets/hero.png')
