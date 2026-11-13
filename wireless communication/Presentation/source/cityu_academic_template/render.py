from pathlib import Path
from PIL import Image,ImageDraw
import fitz
p=Path(__file__).parent/'build';doc=fitz.open(p/'CityUHK_Wireless_Academic_Template.pdf');print('PDF pages:',len(doc));r=p/'render';r.mkdir(exist_ok=True)
for i,page in enumerate(doc):
 page.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False).save(r/f'slide_{i+1:02d}.png')
for start in range(0,len(doc),6):
 sheet=Image.new('RGB',(1440,1280),'#e5e7eb');d=ImageDraw.Draw(sheet)
 for j in range(start,min(start+6,len(doc))):
  im=Image.open(r/f'slide_{j+1:02d}.png');im.thumbnail((700,393));x=15+(j-start)%2*715;y=15+(j-start)//2*423;sheet.paste(im,(x,y));d.text((x+4,y+396),f'{j+1:02d}',fill='#333333')
 sheet.save(r/f'contact_{start//6+1}.jpg',quality=92)
