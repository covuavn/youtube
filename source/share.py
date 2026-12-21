from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
w,h=1200,630
im=Image.new('RGB',(w,h))
p=im.load()
for y in range(h):
 for x in range(w):
  a=max(0,1-((x-850)**2/850**2 +(y-305)**2/550**2)**.5)
  p[x,y]=(int(42+42*a),int(21+21*a),int(19+15*a))
d=ImageDraw.Draw(im);d.line((58,72,1142,72),fill='#a77655',width=2)
font=lambda n,path='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf':ImageFont.truetype(path,n)
s=lambda n:font(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
d.text((58,105),'KỲ ĐÀI PHONG VÂN  ·  CỜ TƯỚNG',font=s(27),fill='#f1c787')
d.text((52,181),'Khoan xem',font=font(77),fill='#faf0dc')
d.text((52,282),'lời giải.',font=font(83),fill='#f3b978')
d.text((62,437),'Học luật · Đọc kỳ phổ · Giải thế cờ',font=s(22),fill='#f3ddba')
d.rounded_rectangle((718,106,1139,557),radius=8,fill='#d9aa75',outline='#f0ce96',width=3)
for row in range(10):
 y=135+43*row;d.line((755,y,1099,y),fill='#75452f',width=2)
for col in range(9):
 x=755+43*col;d.line((x,135,x,307),fill='#75452f',width=2);d.line((x,350,x,522),fill='#75452f',width=2)
d.line((755,307,755,350),fill='#75452f',width=2);d.line((1099,307,1099,350),fill='#75452f',width=2)
for y in (135,436):
 d.line((884,y,970,y+86),fill='#75452f',width=2);d.line((970,y,884,y+86),fill='#75452f',width=2)
for r,cols in ((0,range(9)),(3,range(0,9,2)),(6,range(0,9,2)),(9,range(9))):
 for c in cols:
  x,y=755+43*c,135+43*r
  color='#842732' if r>4 else '#38261e'
  d.ellipse((x-14,y-14,x+14,y+14),fill='#f3d299',outline=color,width=2)
  v=('XMTSGSTMX'[c] if r in (0,9) else 'T')
  d.text((x,y),v,font=font(13),anchor='mm',fill=color)
d.line((58,567,1142,567),fill='#a77655',width=2)
d.text((61,578),'covuavn.github.io/youtube',font=s(19),fill='#e9cd9e')
im.save(Path(__file__).resolve().parent / 'theme/share.png',optimize=True)
