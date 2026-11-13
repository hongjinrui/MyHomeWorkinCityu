#!/usr/bin/env python3
"""Build the filled-in CityUHK academic PPT. Run from this directory.
Dependencies: python-pptx, numpy, matplotlib, Pillow, latex2mathml, mathml2omml.
"""
from pathlib import Path
import json,sys,math,csv,shutil
from copy import deepcopy
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.chart import XL_CHART_TYPE,XL_LEGEND_POSITION,XL_TICK_MARK,XL_LABEL_POSITION
from pptx.chart.data import XyChartData
from lxml import etree
import latex2mathml.converter,mathml2omml
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'build';OUT.mkdir(exist_ok=True)
AS=ROOT/'assets';AS.mkdir(exist_ok=True)
DATA=ROOT/'data'
INK='242A33';GRAY='5B6672';BURG='9A2350';TEAL='197F86';LIGHT='F5F6F8';LINE='DCE0E5';PALE='FAF1F5';BLUE='3D6489';WHITE='FFFFFF'
FONT='Arial';CN='Noto Sans CJK SC'
W=13.333333;H=7.5
prs=Presentation();prs.slide_width=Inches(W);prs.slide_height=Inches(H)
prs.core_properties.title='CityUHK Academic Presentation | Movable Antennas'
prs.core_properties.subject='Editable wireless communication academic PPT template'
prs.core_properties.author='Jinrui Hong / CityUHK student presentation'
prs.core_properties.keywords='CityUHK, wireless communication, academic template, editable equations'
NSM='http://schemas.openxmlformats.org/officeDocument/2006/math';NSA='http://schemas.openxmlformats.org/drawingml/2006/main'
Q=lambda ns,tag:'{'+ns+'}'+tag
LOGO=AS/'cityu_logo.png'
slide_meta=[]
def rgb(c):return RGBColor.from_string(c)
def rect(s,x,y,w,h,fill=None,line=None,lw=1,radius=False):
 sh=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,Inches(x),Inches(y),Inches(w),Inches(h))
 if radius:
  try:sh.adjustments[0]=.1
  except:pass
 if fill:sh.fill.solid();sh.fill.fore_color.rgb=rgb(fill)
 else:sh.fill.background()
 if line:sh.line.color.rgb=rgb(line);sh.line.width=Pt(lw)
 else:sh.line.fill.background()
 return sh
def line(s,x,y,x2,y2,c=LINE,lw=1,dash=False):
 sh=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Inches(x),Inches(y),Inches(x2),Inches(y2));sh.line.color.rgb=rgb(c);sh.line.width=Pt(lw)
 if dash:
  from pptx.enum.dml import MSO_LINE_DASH_STYLE
  sh.line.dash_style=MSO_LINE_DASH_STYLE.DASH
 return sh
def txt(s,text,x,y,w,h,size=20,color=INK,bold=False,font=FONT,align=None,margin=0,va=MSO_ANCHOR.TOP):
 sh=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=sh.text_frame;tf.clear();tf.word_wrap=True
 tf.margin_left=tf.margin_right=Inches(margin);tf.margin_top=tf.margin_bottom=0;tf.vertical_anchor=va
 for i,t in enumerate(str(text).split('\n\n')):
  p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.text=t;p.font.name=font;p.font.size=Pt(size);p.font.bold=bold;p.font.color.rgb=rgb(color)
  p.space_before=Pt(0);p.space_after=Pt(5);p.line_spacing=1.13
  if align is not None:p.alignment=align
  for r in p.runs:
   rp=r._r.get_or_add_rPr();etree.SubElement(rp,Q(NSA,'ea'),typeface=CN)
 sh.name='Text: '+str(text)[:65]
 return sh
def bullet(s,title,body,x,y,w=3.4,color=BURG):
 line(s,x,y,x+.38,y,color,2.5);txt(s,title,x,y+.14,w,.4,19,color,True);txt(s,body,x,y+.67,w,1.2,19)
def eq(s,latex,x,y,w,h=1,size=28,num=None,align='center'):
 region_x,region_y,region_w,region_h=x,y,w,h
 from matplotlib.mathtext import MathTextParser
 from matplotlib.font_manager import FontProperties
 import re
 metric_latex=re.sub(r'\\le(?![A-Za-z])',r'\\leq',latex)
 metric_latex=re.sub(r'\\ge(?![A-Za-z])',r'\\geq',metric_latex)
 try:
  mm=MathTextParser('path').parse('$'+metric_latex+'$',dpi=72,prop=FontProperties(size=size,math_fontfamily='stix'))
  nw,nh=mm.width/72*1.40,mm.height/72*1.40
  sf=min(1.0,w/nw);nw*=sf;nh*=sf
  x=x+({'left':0,'center':.5,'right':1}[align])*(w-nw);y=y+(h-nh)/2;w,h=nw,nh
 except Exception as err:
  print('Math metrics fallback:',latex,str(err).splitlines()[0])
 sh=txt(s,'',x,y,w,h,size,va=MSO_ANCHOR.MIDDLE);sh.name='Equation: '+latex
 p=sh.text_frame.paragraphs[0];p.alignment={'left':PP_ALIGN.LEFT,'center':PP_ALIGN.CENTER,'right':PP_ALIGN.RIGHT}[align]
 raw=mathml2omml.convert(latex2mathml.converter.convert(latex))
 # mathml2omml 0.0.2 has a mismatched close tag for an overbar.
 raw=raw.replace('<m:pos m:val="top"/></m:groupChr>', '<m:pos m:val="top"/></m:groupChrPr>')
 e=etree.fromstring(('<a14:m xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main" xmlns:m="'+NSM+'" xmlns:a="'+NSA+'"><m:oMathPara><m:oMathParaPr><m:jc m:val="'+align+'"/></m:oMathParaPr>'+raw+'</m:oMathPara></a14:m>').encode())
 for lim in list(e.findall('.//'+Q(NSM,'limUpp'))):
  lv=lim.find(Q(NSM,'lim'))
  if lv is not None and ''.join(lv.itertext())=='^':
   acc=etree.Element(Q(NSM,'acc'));ap=etree.SubElement(acc,Q(NSM,'accPr'));etree.SubElement(ap,Q(NSM,'chr'),{Q(NSM,'val'):'̂'})
   acc.append(deepcopy(lim.find(Q(NSM,'e'))));lim.getparent().replace(lim,acc)
 for r in e.findall('.//'+Q(NSM,'r')):
  rp=etree.Element(Q(NSA,'rPr'),sz=str(int(size*100)));r.insert(1,rp)
  sf=etree.SubElement(rp,Q(NSA,'solidFill'));etree.SubElement(sf,Q(NSA,'srgbClr'),val=INK)
  etree.SubElement(rp,Q(NSA,'latin'),typeface='Cambria Math')
 p._p.append(e)
 if num:txt(s,'('+str(num)+')',region_x+region_w+.05,region_y,w=.45,h=region_h,size=14,color=GRAY,align=PP_ALIGN.RIGHT,va=MSO_ANCHOR.MIDDLE)
 return sh
def note(s,recipe,scientific='',sources=''):
 text='【模板替换说明】\n'+recipe+'\n\n【内容与证据边界】\n'+scientific+'\n\n【来源】\n'+sources+'\n\n全局：16:9；白底；Arial（中文 Noto Sans CJK SC）；标题28 pt，正文20 pt，主公式28–30 pt，推导24–26 pt，图注14 pt。所有公式是可编辑 Office Math；曲线图含嵌入的Excel数据。双击公式编辑；右键图表→编辑数据。保持图注和引用来源。'
 s.notes_slide.notes_text_frame.text=text
 slide_meta.append({'number':len(prs.slides),'title':next((sh.text for sh in s.shapes if sh.has_text_frame and sh.text and sh.text_frame.paragraphs[0].font.size and sh.text_frame.paragraphs[0].font.size.pt>=26),''),'recipe':recipe})
def base(title,section='COMMUNICATION',num=None):
 s=prs.slides.add_slide(prs.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=rgb(WHITE)
 txt(s,'EE6603  /  WIRELESS COMMUNICATION',.55,.24,8,.22,10,GRAY,True)
 txt(s,title,.55,.70,10.65,.65,28,INK,True)
 s.shapes.add_picture(str(LOGO),Inches(11.73),Inches(.25),width=Inches(1.0))
 line(s,.55,1.47,12.77,1.47,LINE,1);line(s,.55,1.47,1.3,1.47,BURG,2.5)
 line(s,.55,7.06,12.77,7.06,LINE,.7)
 txt(s,'CityUHK  ·  Movable Antennas',.55,7.17,5,.18,9.5,GRAY)
 txt(s,section,7.0,7.17,5.1,.18,9,GRAY,align=PP_ALIGN.RIGHT)
 txt(s,f'{len(prs.slides):02d}',12.28,7.12,.48,.25,12,BURG,True,align=PP_ALIGN.RIGHT)
 return s
def label(s,t,x,y,w=8):return txt(s,t,x,y,w,.25,12,BURG,True)
def caption(s,t,x=.65,y=6.57,w=12):return txt(s,t,x,y,w,.36,13.5,GRAY)
def takeaway(s,t,y=6.05):
 rect(s,.55,y,12.22,.42,PALE);txt(s,t,.72,y+.055,11.87,.3,17,BURG,True)
def dot(s,x,y,r=.055,c=BURG):
 sh=s.shapes.add_shape(MSO_SHAPE.OVAL,Inches(x-r),Inches(y-r),Inches(2*r),Inches(2*r));sh.fill.solid();sh.fill.fore_color.rgb=rgb(c);sh.line.fill.background();return sh
def arrow(s,x,y,x2,y2,c=GRAY,lw=1.4):
 sh=line(s,x,y,x2,y2,c,lw);ln=sh.line._get_or_add_ln();etree.SubElement(ln,Q(NSA,'headEnd'),type='none');etree.SubElement(ln,Q(NSA,'tailEnd'),type='triangle');return sh
def table(s,headers,rows,x,y,widths,rowh=.58,fs=17):
 total=sum(widths);rect(s,x,y,total,.5,LIGHT)
 xx=x
 for t,w in zip(headers,widths):txt(s,t,xx+.1,y+.11,w-.18,.35,fs-1,GRAY,True);xx+=w
 line(s,x,y+.5,x+total,y+.5,INK,1.1)
 yy=y+.5
 for row in rows:
  xx=x
  for t,w in zip(row,widths):txt(s,t,xx+.1,yy+.14,w-.18,rowh-.14,fs);xx+=w
  yy+=rowh;line(s,x,yy,x+total,yy,LINE,.7)
 return yy
def chart(s,series,x,y,w,h,xlabel,ylabel,xlim=None,ylim=None,legend=True,markers=False):
 cd=XyChartData()
 for name,xx,yy,c in series:
  se=cd.add_series(name)
  for a,b in zip(xx,yy):se.add_data_point(float(a),float(b))
 ch=s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,Inches(x),Inches(y),Inches(w),Inches(h),cd).chart
 ch.has_legend=legend
 if legend:
  ch.legend.position=XL_LEGEND_POSITION.BOTTOM;ch.legend.include_in_layout=False;ch.legend.font.name=FONT;ch.legend.font.size=Pt(13)
 ch.chart_style=13
 for se,(_,_,_,c) in zip(ch.series,series):
  se.format.line.color.rgb=rgb(c);se.format.line.width=Pt(2.1);se.smooth=False
  if markers:
   from pptx.enum.chart import XL_MARKER_STYLE
   se.marker.style=XL_MARKER_STYLE.CIRCLE;se.marker.size=5;se.marker.format.fill.solid();se.marker.format.fill.fore_color.rgb=rgb(c);se.marker.format.line.color.rgb=rgb(c)
 for ax,title,lim in [(ch.category_axis,xlabel,xlim),(ch.value_axis,ylabel,ylim)]:
  ax.has_title=True;ax.axis_title.text_frame.text=title
  for p in ax.axis_title.text_frame.paragraphs:p.font.name=FONT;p.font.size=Pt(15);p.font.color.rgb=rgb(INK)
  ax.tick_labels.font.name=FONT;ax.tick_labels.font.size=Pt(13);ax.tick_labels.font.color.rgb=rgb(GRAY)
  ax.major_tick_mark=XL_TICK_MARK.OUTSIDE;ax.minor_tick_mark=XL_TICK_MARK.NONE
  ax.format.line.color.rgb=rgb(LINE)
  if lim:ax.minimum_scale=lim[0];ax.maximum_scale=lim[1]
 ch.value_axis.has_major_gridlines=True;ch.value_axis.major_gridlines.format.line.color.rgb=rgb('E7EAEE');ch.value_axis.major_gridlines.format.line.width=Pt(.5)
 ch.category_axis.has_major_gridlines=False
 from pptx.enum.chart import XL_AXIS_CROSSES, XL_TICK_LABEL_POSITION
 ch.value_axis.crosses=XL_AXIS_CROSSES.MINIMUM
 ch.category_axis.crosses=XL_AXIS_CROSSES.MINIMUM
 ch.value_axis.tick_label_position=XL_TICK_LABEL_POSITION.LOW
 ch.category_axis.tick_label_position=XL_TICK_LABEL_POSITION.LOW
 # Remove chart-area strokes and background.
 cs=ch._chartSpace
 sp=cs.find(Q('http://schemas.openxmlformats.org/drawingml/2006/chart','spPr'))
 if sp is None:sp=etree.SubElement(cs,Q('http://schemas.openxmlformats.org/drawingml/2006/chart','spPr'))
 etree.SubElement(sp,Q(NSA,'noFill'));ln=etree.SubElement(sp,Q(NSA,'ln'));etree.SubElement(ln,Q(NSA,'noFill'))
 return ch
# data generated separately, retained with editable workbook data
D={p.stem:np.genfromtxt(p,delimiter=',',names=True) for p in DATA.glob('*.csv')}
metrics=json.loads((DATA/'metrics.json').read_text())
# Cover technical field (original numerical drawing, no borrowed figure).
xx=np.linspace(-2,2,360);yy=np.linspace(-2,2,300);X,Y=np.meshgrid(xx,yy)
Z=np.abs(np.exp(-1j*np.pi*X)+.8*np.exp(1j*(.8*np.pi*X+.7*np.pi*Y)))**2/3.24
from matplotlib.colors import LinearSegmentedColormap
cmap=LinearSegmentedColormap.from_list('cityu',['#FFFFFF','#F8EDF2','#DBA3BB','#9A2350'])
fig,ax=plt.subplots(figsize=(5,4.6),dpi=210);ax.imshow(Z,origin='lower',extent=[-2,2,-2,2],cmap=cmap,vmin=0,vmax=1,alpha=.9);ax.contour(X,Y,Z,levels=[.2,.5,.8],colors='#9A2350',linewidths=.5,alpha=.3);ax.set_axis_off();fig.subplots_adjust(0,0,1,1);fig.savefig(AS/'cover_field.png',transparent=False);plt.close(fig)
# 01
s=prs.slides.add_slide(prs.slide_layouts[6]);s.background.fill.solid();s.background.fill.fore_color.rgb=rgb(WHITE)
s.shapes.add_picture(str(LOGO),Inches(.65),Inches(.38),width=Inches(1.48))
label(s,'EE6603  ·  ACADEMIC PRESENTATION',.68,1.68)
txt(s,'Movable\nAntennas',.64,2.13,7.1,1.75,46,INK,True)
txt(s,'Communication, Channel Acquisition\nand ISAC',.68,4.14,7.1,1.04,25,BURG)
line(s,.68,5.47,7.1,5.47,LINE,1)
txt(s,'Jinrui Hong  ·  Peide Li  ·  Zhanwen Zhang',.68,5.72,7.5,.42,18,INK,True)
txt(s,'City University of Hong Kong\nWireless Communication  |  2026',.68,6.27,7.5,.64,16,GRAY)
s.shapes.add_picture(str(AS/'cover_field.png'),Inches(8.25),Inches(1.78),width=Inches(4.42),height=Inches(4.42))
line(s,8.55,6.42,12.5,6.42,BURG,1);txt(s,'SPATIAL ADAPTABILITY',8.55,6.56,4,.25,11,BURG,True)
note(s,'封面：替换题目、姓名、课程、日期；保留右侧技术示意，也可以换成自己的系统图。主标题46 pt，副标题25 pt，作者18 pt。','右侧为自制双径干涉强度图，仅作为技术视觉引导。','CityUHK logo: official January 2025 PPT artwork mirrored with provenance; see assets/logo_provenance.json.')
# 02
s=base('From spatial fading to a complete adaptive system','OVERVIEW')
txt(s,'When does moving an antenna improve the performance that users actually receive?',.65,1.78,11.8,.8,25,INK,True)
for i,(n,t,b) in enumerate([('01','Communication','Choose positions to improve channel strength, spatial separability or interference.'),('02','Channel acquisition','Infer the channel over a region from a limited set of complex measurements.'),('03','Sensing / ISAC','Shape the array geometry while meeting rate and sensing requirements.')]):
 x=.72+4.08*i;txt(s,n,x,2.95,.6,.6,29,BURG,True);txt(s,t,x,3.7,3.7,.5,22,INK,True);txt(s,b,x,4.4,3.48,1.25,20)
 if i<2:arrow(s,x+3.54,3.21,x+3.91,3.21,BURG)
rect(s,.65,6.02,12.0,.48,LIGHT);txt(s,'Scope: small movement region  ·  narrowband far-field model  ·  explicit training and motion cost',.8,6.13,11.7,.3,16,GRAY)
caption(s,'Roadmap adapted to the existing EE6603 survey. References [1]–[8] are listed at the end.')
note(s,'研究问题与路线图：替换顶端问题与三段研究内容；每段保留完整的一句话，避免只留关键词。','三类任务组成综述框架；不同论文的系统假设可能不同。','[1] Zhu et al., tutorial, arXiv:2502.17905v1.')
# 03
s=base('A small displacement can change the received power','MOTIVATION')
label(s,'ANALYTICAL TWO-PATH EXAMPLE',.7,1.74)
a=D['two_path'];chart(s,[('Two-path power',a['x_over_lambda'],a['normalized_power'],BURG)],.55,2.12,7.55,3.94,'Position  x / λ','Normalized received power',(-2,2),(0,1.05),False)
eq(s,r'h(\xi)=e^{-j\pi\xi}+0.8e^{j0.8\pi\xi}',8.25,2.03,4.25,.9,20)
txt(s,'Same environment.\nDifferent relative phase.',8.4,3.25,4.0,.86,23,INK,True)
txt(s,'The paths add constructively at some positions and destructively at others.\n\nA single constant-amplitude path has constant power.',8.4,4.26,4.05,1.6,18)
takeaway(s,'Position changes phase relationships; the benefit depends on multipath.',6.12)
caption(s,'Fig. 1. Exact two-path response; ξ = x/λ, fixed far-field paths. Power is normalized by 3.24. Self-generated.')
note(s,'大图+解释：图占左侧约60%，右侧先放简洁模型，再放物理解释。图轴15 pt、图注13.5 pt。右键图表可编辑数据。','解析教学例；并非论文实测增益，最大3.24、最小0.04。','[2] Zhu, Ma & Zhang, arXiv:2210.05325v2; analytical curve generated by data/generate_data.py.')
# 04
s=base('Make antenna position an explicit design variable','SYSTEM MODEL')
label(s,'NARROWBAND LINK',.7,1.74)
# geometry
rect(s,.85,2.30,5.35,3.34,LIGHT,LINE)
txt(s,'Movement region  C',1.05,2.5,4.6,.4,18,GRAY,True)
for y0 in [3.3,4.05,4.8]:
 arrow(s,.75,y0,3.8,y0-.4,TEAL,1.4)
dot(s,4.35,4.05,.11,BURG);txt(s,'r = [x, y]ᵀ',4.48,3.8,1.5,.7,19,BURG,True)
line(s,4.35,4.05,4.35,4.75,BURG,1.4);line(s,4.15,4.75,4.55,4.75,BURG,1.4)
arrow(s,1.27,5.28,2.32,5.28,GRAY);arrow(s,1.27,5.28,1.27,4.35,GRAY);txt(s,'x',2.36,5.15,.3,.3,17,GRAY);txt(s,'y',1.12,4.0,.3,.3,17,GRAY)
txt(s,'Fixed path directions across the region',1.05,5.82,5.6,.6,16,GRAY)
eq(s,r'y=h(\mathbf{r})s+z',6.75,1.94,5.42,1.0,30,num=1)
table(s,['Symbol','Meaning'],[['r ∈ C','Antenna position [m]'],['h(r)','Complex baseband channel'],['s','Transmit symbol; E|s|² = P'],['z','CN(0, σ²) receiver noise'] ],6.85,3.25,[1.38,4.13],.57,17)
caption(s,'Fig. 2. Illustrative single movable receive antenna. Narrowband, isotropic element; path gains stay fixed locally.')
note(s,'系统图+公式+符号表：左侧原生矢量图，右侧30 pt主公式，下面17 pt符号表。替换天线、链路与假设。','在课程输入输出模型上显式增加位置变量；这里是单天线接收示例。','EE6603 Lecture 2, p.14; [2].')
# 05
s=base('Separate propagation geometry from complex path gains','CHANNEL MODEL')
label(s,'FIELD-RESPONSE REPRESENTATION',.7,1.78)
rect(s,.8,2.27,11.7,1.67,LIGHT)
eq(s,r'h(\mathbf{r})=\sum_{\ell=1}^{L}\alpha_{\ell}\exp\!\left(-j\frac{2\pi}{\lambda}\mathbf{u}_{\ell}^{T}\mathbf{r}\right)',1.0,2.54,10.8,1.1,30,num=2)
for x,t,b in [(1.0,'Complex gain  αℓ','Amplitude and initial phase\nof propagation path ℓ.'),(5.1,'Direction  uℓ','Direction-cosine vector\nfor a fixed far-field path.'),(9.0,'Position  r','The controllable phase\nvariable in region C.')]:
 line(s,x,4.34,x+.5,4.34,BURG,2);txt(s,t,x,4.57,3.35,.5,21,INK,True);txt(s,b,x,5.23,3.35,1.0,19)
caption(s,'Model assumptions: narrowband  ·  far-field paths  ·  fixed gains and directions in C  ·  coupling excluded. [2]')
note(s,'主公式页：保留居中30 pt公式、右对齐编号、三个符号解释组。不要把条件塞进公式框。','接收相位使用负号约定；不同约定下应同步修改所有相位。模型未涵盖近场、方向变化与互耦。','[2] Modeling and Performance Analysis for Movable Antenna Enabled Wireless Communications.')
# 06
s=base('Two paths explain the wavelength-scale variation','DERIVATION')
label(s,'WORKED DERIVATION',.7,1.76)
for y,latex,num in [(2.13,r'h(\xi)=e^{-j\pi\xi}+0.8e^{j0.8\pi\xi}',3),(3.39,r'|h(\xi)|^2=1+0.8^2+2(0.8)\cos(1.8\pi\xi)',4),(4.66,r'=1.64+1.60\cos(1.8\pi\xi)',5)]:
 eq(s,latex,.65,y,8.0,1.04,26,num=num,align='left')
line(s,9.22,2.05,9.22,5.93,LINE,1)
for y,t,b in [(2.15,'01  Add complex fields','Use the phase convention\nfrom the channel model.'),(3.63,'02  Expand the magnitude','The cross term contains\nthe relative phase.'),(5.1,'03  Spatial scale','Spatial period: 1/0.9 ≈ 1.11 λ.')]:
 txt(s,t,9.55,y,3.1,.4,18,BURG,True);txt(s,b,9.55,y+.48,3.1,.8,17)
caption(s,'ξ = x/λ. Exact algebra for the teaching example in Fig. 1; the coefficient 1.8π is a phase difference.')
note(s,'分步推导：公式26 pt，左侧统一起点，右侧逐行解释。最多三条主要等式；长推导分成两页。','该式是精确双径展开；cos交叉项来自复场相乘。','Self-derived from slide 3; [2] for field-response context.')
# 07
s=base('Optimize the channel under physical constraints','PROBLEM FORMULATION')
label(s,'ILLUSTRATIVE SINGLE-LINK PROBLEM',.7,1.76)
rect(s,.7,2.25,7.6,3.47,LIGHT)
eq(s,r'\max_{\mathbf{r}\in\mathcal{C}}\quad R(\mathbf{r})=\log_2\!\left(1+\frac{P|h(\mathbf{r})|^2}{\sigma^2}\right)',.9,2.85,7.0,1.45,26)
eq(s,r'\mathbf{r}\in\mathcal{C},\quad \|\mathbf{r}_m-\mathbf{r}_n\|_2\ge d_{\min}',.9,4.5,7.0,.9,23)
txt(s,'Objective',8.77,2.35,3.7,.4,20,BURG,True);txt(s,'Increase the link spectral efficiency at a fixed power budget.',8.77,2.91,3.65,1.0,20)
txt(s,'Feasibility',8.77,4.3,3.7,.4,20,BURG,True);txt(s,'Bound the movement region.\nFor arrays, enforce minimum element spacing.',8.77,4.85,3.65,1.1,20)
takeaway(s,'Position optimization is nonconvex; report a clear baseline and solution guarantee.',6.13)
caption(s,'Minimum-spacing constraint applies to a multi-element extension (m ≠ n). Rate unit: bit/s/Hz. [2, 3]')
note(s,'优化问题页：左侧给出目标与约束，右侧分别解释指标和可行域。目标26 pt，约束23 pt。','单天线例子不需要最小间距约束；下行是多天线扩展。别把数值最优解写成全局理论保证。','[2,3].')
# 08
s=base('Alternating updates couple geometry and beamforming','METHOD')
label(s,'GENERIC ITERATIVE DESIGN',.7,1.76)
for i,(t,b) in enumerate([('Initialize','Feasible antenna positions\nand transmit variables'),('Update signal design','Optimize the signal design\nfor fixed antenna positions'),('Update geometry','Improve positions with\nfeasibility checks')]):
 x=.7+i*4.07;rect(s,x,2.25,3.65,2.02,LIGHT,LINE);label(s,'0'+str(i+1),x+.2,2.46,1);txt(s,t,x+.2,2.86,3.22,.45,20,INK,True);txt(s,b,x+.2,3.42,3.22,.79,17)
 if i<2:arrow(s,x+3.7,3.04,x+4.0,3.04,BURG,1.7)
line(s,10.55,4.37,10.55,4.64,BURG,1.4);line(s,10.55,4.64,6.6,4.64,BURG,1.4);arrow(s,6.6,4.64,6.6,4.08,BURG,1.4)
txt(s,'Repeat until objective change is below ε or the iteration budget is reached.',.9,5.02,11.8,.55,21,INK,True)
eq(s,r'\left|f^{(t+1)}-f^{(t)}\right|\le\varepsilon',.9,5.68,5.6,.7,24,align='left')
txt(s,'Report initialization, feasibility and tolerance.\nState whether the guarantee is local or global.',7.4,5.54,5.0,.92,17,GRAY)
caption(s,'Illustrative algorithm structure; use the actual update rules and convergence conditions from the chosen paper. [3, 4]')
note(s,'算法流程+停止条件：原生形状可重新排列。每个步骤保留动作和固定变量。伪代码可替换底部公式。','这里是通用AO结构，并非声称某一论文所有步骤有闭式解。','[3,4].')
# 09
s=base('A fair comparison needs explicit assumptions','EXPERIMENTAL SETUP')
label(s,'REPRODUCIBLE TEACHING SIMULATION',.7,1.76)
table(s,['Parameter','Value / convention'],[['Channel','L = 3 fixed far-field plane waves'],['Path gains','Independent CN(0, 1/L)'],['Direction cosines','Independent uniform on [−1, 1]'],['Movement interval','x/λ ∈ [−1, 1]; grid step 0.005'],['Trials / seed','500 independent channels / 2026'],['Metric','Mean log₂(1 + ρ|h(x)|²), bit/s/Hz']],.7,2.2,[2.9,5.0],.57,17)
txt(s,'Three baselines',8.95,2.28,3.9,.45,21,BURG,True)
for y,t,b in [(3.0,'Fixed','Always use x = 0.'),(4.1,'5-position selection','Choose the best of five positions.'),(5.2,'Grid-search oracle','Choose the best of 401 positions.')]:
 txt(s,t,8.95,y,3.55,.4,19,INK,True);txt(s,b,8.95,y+.46,3.55,.6,17,GRAY)
caption(s,'Perfect CSI is assumed for selection. Training, motion cost and hardware impairments are excluded from this experiment.')
note(s,'实验设置表：替换参数、范围、随机种子与数据规模。读者应能根据本页理解并复现下一页曲线。','该结果来自本模板自己的Monte Carlo仿真，不是论文结果。完整条件和脚本在data。','data/generate_data.py; [2] supplies general model context.')
# 10
s=base('Position selection increases gross spectral efficiency','NUMERICAL RESULTS')
a=D['mean_rate_vs_snr'];series=[('Fixed position',a['snr_db'],a['fixed_mean'],GRAY),('5-position selection',a['snr_db'],a['five_position_mean'],TEAL),('Grid-search oracle',a['snr_db'],a['grid_oracle_mean'],BURG)]
chart(s,series,.5,1.94,8.25,4.52,'Average SNR  ρ (dB)','Spectral efficiency (bit/s/Hz)',(-5,20),(0,10),True,True)
fixed=float(a['fixed_mean'][3]);oracle=float(a['grid_oracle_mean'][3]);gain=oracle-fixed
label(s,'AT 10 dB',9.03,2.13,3.5);txt(s,f'+{gain:.2f}',9.03,2.61,3.3,.9,43,BURG,True);txt(s,'bit/s/Hz vs fixed',9.07,3.55,3.5,.4,18,GRAY)
txt(s,'The best grid position avoids spatial fades under this model.\n\nThe oracle requires channel knowledge across all candidate positions.',9.03,4.25,3.65,1.65,19)
caption(s,'Fig. 3. Self-generated Monte Carlo example; 500 channels, L = 3, x ∈ [−λ, λ]. Mean gross rates; setup on slide 9.')
note(s,'单主图结果页：左侧图表、右侧一个定量发现和两句解释。把参数放前页，图注保留数据来源。图表含可编辑工作簿。','展示模型内平均gross rate，不包含测量/移动耗时。不能将示例增益描述成论文测量结论。', 'Reproducible data: data/mean_rate_vs_snr.csv; data/generate_data.py.')
# 11
s=base('Spatial CSI must generalize beyond measured positions','CHANNEL ACQUISITION')
label(s,'ILLUSTRATIVE SPARSE MODEL',.7,1.76)
eq(s,r'\mathbf{y}=\mathbf{\Phi}\mathbf{a}+\mathbf{n}',.75,2.23,7.25,.9,29,num=6)
eq(s,r'\widehat{\mathbf{a}}=\operatorname{argmin}_{\mathbf{a}}\ \|\mathbf{y}-\mathbf{\Phi}\mathbf{a}\|_2^2+\eta\|\mathbf{a}\|_1',.75,3.55,7.2,1.15,23)
txt(s,'Φ includes known pilot amplitudes and spatial phases.\na contains angular-domain channel coefficients.',.9,5.08,7.15,1.0,19)
line(s,8.47,2.15,8.47,6.1,LINE)
for i,(t,b) in enumerate([('Measure','Complex channel observations'),('Estimate','Sparse angular coefficients'),('Predict','Channel at unsampled positions')]):
 y=2.2+i*1.22;rect(s,8.95,y,3.55,.84,LIGHT);txt(s,t,9.1,y+.12,3.2,.32,18,BURG,True);txt(s,b,9.1,y+.53,3.2,.55,16)
 if i<2:arrow(s,10.7,y+.93,10.7,y+1.13,BURG)
caption(s,'Sparsity, measurement diversity, SNR and coherence are conditions—not guarantees. Power-only samples are insufficient here. [5]')
note(s,'方法公式+流程：左侧测量方程与重构目标，右侧从测量到预测的流程。可替换成神经网络、LS或Bayesian方法。','LASSO仅为说明性目标；不是声称所引论文使用同一精确目标。这里需要复数CSI，功率曲线不能替代。','[5] Xiao et al., arXiv:2312.06969v1.')
# 12
s=base('Training and motion can erase the gross-rate gain','SYSTEM COST')
a=D['net_rate_vs_overhead'];chart(s,[('Adaptive link (gross 5.0)',a['overhead_ms'],a['optimized_net_rate'],BURG),('Fixed reference (3.2)',a['overhead_ms'],a['fixed_rate'],GRAY)],.5,2.08,7.7,4.12,'Total adaptation overhead  τ (ms)','Net rate (bit/s/Hz)',(0,80),(0,5.5))
eq(s,r'R_{\mathrm{net}}=\left[1-\frac{\tau}{T_c}\right]_+R_{\mathrm{phy}}',8.2,2.13,4.4,1.23,25)
eq(s,r'\tau=T_{\mathrm{est}}+T_{\mathrm{opt}}+T_{\mathrm{move}}',8.2,3.72,4.4,.75,20)
txt(s,'Break-even: 36 ms',8.45,4.89,4.0,.45,23,BURG,True)
txt(s,'With a 100 ms coherence interval, adaptation must take less than 36 ms.',8.45,5.46,4.0,.86,18)
caption(s,'Fig. 4. Separate bookkeeping example: T꜀ = 100 ms; gross rates are illustrative constants, unrelated to Fig. 3. [6]')
note(s,'曲线+边界条件：给出成本模型、图和交点解释。替换硬件测量时间时要保持单位一致。','简化模型假设估计、优化、移动不重叠且消耗同一相干区间。[z]+ = max(z,0)。固定参考的基线开销已包含在给定3.2中。','Self-generated bookkeeping example; [6] for prototype context, not these numbers.')
# 13
s=base('Aperture improves resolution but may create ambiguity','SENSING')
a=D['directional_similarity'];chart(s,[('Compact uniform',a['theta_deg'],a['compact_db'],GRAY),('Sparse uniform',a['theta_deg'],a['sparse_db'],TEAL),('Nonuniform example',a['theta_deg'],a['irregular_db'],BURG)],.5,1.99,8.0,4.46,'Angle from broadside  θ (deg)','Steering similarity (dB)',(-60,60),(-35,0))
eq(s,r'B(\theta)=\frac{|\mathbf{a}(0)^H\mathbf{a}(\theta)|^2}{N^2}',8.55,2.03,4.0,1.1,24)
txt(s,'Same N = 6\nDifferent geometry',8.72,3.45,3.8,.9,23,INK,True)
txt(s,'Sparse uniform spacing creates peaks near ±38.7°.\n\nA narrow main lobe does not guarantee unambiguous sensing.',8.72,4.45,3.8,1.65,18)
caption(s,'Fig. 5. Analytical steering-vector similarity at broadside. Layouts and source data are retained in data/. [7]')
note(s,'多曲线对比页：同一坐标系放三条曲线，正文解释主要差别。保持线色在图例与文字中一致。','这不是CRB或实测MSE；所有阵列都未声称优化。单位阵元方向图、固定远场窄带、theta从broadside量起。','Analytical example from data/generate_data.py; [7] for movable-array sensing context.')
# 14
s=base('ISAC couples rate and sensing through geometry','ISAC')
# native topology
rect(s,.8,2.2,5.1,3.8,LIGHT,LINE);txt(s,'Shared antenna geometry',1.05,2.38,4.5,.42,20,INK,True)
for xx in [1.45,1.9,2.5,3.2]:dot(s,xx,4.72,.085,BURG)
line(s,1.25,4.94,3.43,4.94,BURG,1.2)
dot(s,5.0,3.35,.10,TEAL);txt(s,'User',4.56,2.88,.9,.35,17,TEAL,True);arrow(s,3.0,4.5,4.85,3.48,TEAL,1.5)
star=s.shapes.add_shape(MSO_SHAPE.DIAMOND,Inches(3.1),Inches(3.35),Inches(.22),Inches(.22));star.fill.solid();star.fill.fore_color.rgb=rgb(BURG);star.line.fill.background();txt(s,'Target',2.61,2.88,1.2,.32,17,BURG,True);arrow(s,2.1,4.5,3.14,3.60,BURG,1.4)
txt(s,'Communication and sensing\nmay use separate resource blocks.',1.04,5.25,4.6,.7,17,GRAY)
label(s,'ILLUSTRATIVE CONSTRAINED DESIGN',6.5,1.84,6)
eq(s,r'\max_{\mathbf{R},\mathbf{W}}\quad \min_k\ \mathbb{E}\!\left[\log_2(1+\gamma_k)\right]',6.45,2.57,6.0,1.05,25)
eq(s,r'\operatorname{s.t.}\quad \operatorname{CRB}_{\theta}(\mathbf{R})\le\epsilon_{\theta}',6.45,3.96,6.0,.85,25)
txt(s,'Also enforce transmit-power, movement-region\nand minimum-spacing constraints.',6.75,5.15,5.7,.8,19)
caption(s,'Fig. 6. Shared geometry, rate objective and sensing constraint. Statistical-CSI perspective; notation varies by paper. [8]')
note(s,'双任务系统图+受限优化：左侧原生矢量图，右侧清楚写目标、阈值与剩余约束。','示例对应共享几何的ISAC设计思路；引文研究含statistical CSI与分开的通感时间/频率资源。CRB不是估计MSE。','[8] Ma, Zhu & Zhang, arXiv:2501.07318v2.')
# 15
s=base('Spatial adaptability pays when its cost is controlled','TAKEAWAYS')
for y,n,t,b in [(2.0,'01','Geometry is a design variable.','Position changes multipath phase and array response within a feasible region.'),(3.28,'02','CSI and control determine the usable gain.','Spatial prediction, coherent operation and motion time belong in the evaluation.'),(4.56,'03','Communication and sensing need joint evidence.','Compare rate, sensing accuracy and ambiguity under the same geometry assumptions.')]:
 txt(s,n,.75,y,.65,.6,30,BURG,True);txt(s,t,1.7,y,10.7,.48,24,INK,True);txt(s,b,1.72,y+.64,10.5,.65,19)
line(s,.75,6.25,12.4,6.25,LINE);txt(s,'Discussion: Which channel conditions and hardware timescales make adaptation worthwhile?',.8,6.46,11.8,.4,19,BURG,True)
note(s,'结论页：三条结论各自带原因或限定条件。末行留一个可讨论的研究问题，比只有Thank you更适合学术报告。','结论综合模型、信息获取与系统开销；没有普遍保证所有环境均有收益。','[1]–[8].')
# references
refs=[
('[1]','L. Zhu et al.','A Tutorial on Movable Antennas for Wireless Networks','arXiv:2502.17905v1, 2025','https://arxiv.org/abs/2502.17905v1'),
('[2]','L. Zhu, W. Ma and R. Zhang','Modeling and Performance Analysis for Movable Antenna Enabled Wireless Communications','arXiv:2210.05325v2, 2024','https://arxiv.org/abs/2210.05325v2'),
('[3]','W. Ma, L. Zhu and R. Zhang','MIMO Capacity Characterization for Movable Antenna Systems','arXiv:2210.05396v1, 2022','https://arxiv.org/abs/2210.05396v1'),
('[4]','L. Zhu et al.','Movable-Antenna Enhanced Multiuser Communication via Antenna Position Optimization','arXiv:2302.06978v2, 2024','https://arxiv.org/abs/2302.06978v2'),
('[5]','Z. Xiao et al.','Channel Estimation for Movable Antenna Communication Systems:\nA Framework Based on Compressed Sensing','arXiv:2312.06969v1, 2023','https://arxiv.org/abs/2312.06969v1'),
('[6]','Z. Dong et al.','Movable Antenna for Wireless Communications: Prototyping and Experimental Results','arXiv:2408.08588v1, 2024','https://arxiv.org/abs/2408.08588v1'),
('[7]','W. Ma, L. Zhu and R. Zhang','Movable Antenna Enhanced Wireless Sensing Via Antenna Position Optimization','arXiv:2405.01215v1, 2024','https://arxiv.org/abs/2405.01215v1'),
('[8]','W. Ma, L. Zhu and R. Zhang','Movable Antenna Enhanced Integrated Sensing and Communication Via Antenna Position Optimization','arXiv:2501.07318v2, 2025','https://arxiv.org/abs/2501.07318v2')]
for page in range(2):
 s=base('References — '+('communication and channel modeling' if page==0 else 'acquisition, sensing and prototypes'),'REFERENCES')
 for j,(n,author,title,ver,url) in enumerate(refs[page*4:page*4+4]):
  y=1.83+j*1.13;txt(s,n,.7,y,.58,.4,18,BURG,True);txt(s,author,1.4,y,11.1,.35,17,INK,True);sh=txt(s,title,1.4,y+.36,11.0,.62,16,INK)
  for p in sh.text_frame.paragraphs:
   for r in p.runs:r.hyperlink.address=url
  txt(s,ver+'  ·  '+url,1.4,y+.94,11.0,.22,11.5,GRAY)
 caption(s,'Numbered citations use fixed arXiv versions already recorded in the repository’s survey source notes.',y=6.65)
 note(s,'参考文献页：17 pt标题，12.5 pt版本与链接。每页四篇，点击论文题目可打开来源。替换时同时更新正文编号。','固定版本便于复核。自制数据不应被标成论文实验结果。','Local Presentation/Survey_Sources_and_Notes.md; arXiv links printed on slide.')
# 18 divider
s=base('Appendix and reusable academic layouts','APPENDIX')
label(s,'COPY THE SLIDE THAT MATCHES YOUR EVIDENCE',.8,2.09)
txt(s,'Derive. Compare.\nExplain the result.',.77,2.77,10.7,1.55,40,INK,True)
line(s,.8,4.85,12.5,4.85,LINE)
for x,n,t in [(.82,'A1','Proof + notation'),(4.96,'A2','Evidence + tables'),(9.1,'A3','Bilingual + sizing')]:txt(s,n,x,5.32,3.5,.5,22,BURG,True);txt(s,t,x,6.0,3.5,.55,20,GRAY)
note(s,'附录分隔页：可复制成任意章节页。以下为备用学术版式，不必全部塞进十分钟报告。','建议主报告择取9–12页；本套24页是可复用模板库。','Original layout design.')
# 19
s=base('A local CRB makes the role of aperture explicit','APPENDIX  /  PROPOSITION')
label(s,'SINGLE-SOURCE ANGLE ESTIMATION',.7,1.76)
rect(s,.75,2.17,11.75,1.77,LIGHT)
eq(s,r'\operatorname{CRB}(\theta)=\frac{\sigma^2}{2K|\beta|^2(2\pi/\lambda)^2\cos^2\theta\ S_x}',.95,2.34,7.6,1.14,30,num=7)
eq(s,r'S_x=\sum_{n=1}^{N}(x_n-\mu_x)^2',9.0,2.4,3.1,1.14,20)
txt(s,'Proof sketch',.85,4.06,3.2,.4,21,BURG,True)
txt(s,'Differentiate the steering vector with respect to θ.\nProject out the unknown complex amplitude.\nInvert the resulting scalar Fisher information.',.85,4.68,7.2,1.5,19)
line(s,8.58,4.04,8.58,6.24,LINE)
txt(s,'Conditions',8.92,4.06,3.4,.4,21,BURG,True);txt(s,'K known unit pilots; one far-field source.\nWhite Gaussian noise; unknown β.\nLocal bound, measured in rad².',8.92,4.68,3.55,1.5,18)
caption(s,'μₓ is the mean element position. A smaller local bound does not exclude global angular ambiguity. [7]')
note(s,'命题/公式+证明提纲：大公式27 pt，下面用三步说明证明逻辑。右下独立列出成立条件。','该CRB含未知复幅度作为nuisance parameter。不是引用论文某条未核验公式；单独自推模型说明。theta从broadside计算。','Illustrative single-source CRB; [7] supplies broader sensing context.')
# 20
s=base('Related work differs in objective, information and cost','APPENDIX  /  LITERATURE MATRIX')
table(s,['Study','Design objective','Information / scope','Question to ask'],[
('[2] Channel model','Link gain','Local plane-wave model','Does the model fit the region?'),
('[3] MIMO capacity','Spatial multiplexing','Matrix channel / transmit Q','How are streams separated?'),
('[4] Multiuser link','Power / interference','User channels and combining','Which links must be known?'),
('[5] Acquisition','Channel recovery','Sparse angular structure','How many complex probes?'),
('[6] Prototype','Feasible operation','Measured hardware system','What is the motion budget?'),
('[8] ISAC','Rate subject to CRB','Statistical CSI / shared array','Is ambiguity also checked?')],.65,2.05,[2.35,2.35,3.65,3.7],.66,15)
takeaway(s,'Compare assumptions before comparing reported gains.',6.39)
note(s,'相关工作矩阵：四列分别放研究、目标、信息条件、你的评述。正文15.5 pt，仅适合比较表，口头重点讲1–2行。','定性对比；没有把不同论文、不同系统下的数值放在一起排序。具体设定请回看固定版本。','[2]–[6], [8].')
# 21
s=base('A distribution reveals reliability beyond the mean','APPENDIX  /  TWO-PANEL RESULTS')
a=D['rate_cdf_10db'];b=D['mean_rate_vs_snr']
label(s,'(a) RATE DISTRIBUTION AT 10 dB',.75,1.79,6);label(s,'(b) MEAN RATE ACROSS SNR',7.0,1.79,6)
chart(s,[('Fixed',a['fixed_rate'],a['probability'],GRAY),('5 positions',a['five_position_rate'],a['probability'],TEAL),('Oracle',a['grid_oracle_rate'],a['probability'],BURG)],.48,2.19,6.13,3.92,'Rate (bit/s/Hz)','Empirical CDF',(0,9),(0,1))
chart(s,[('Fixed',b['snr_db'],b['fixed_mean'],GRAY),('5 positions',b['snr_db'],b['five_position_mean'],TEAL),('Oracle',b['snr_db'],b['grid_oracle_mean'],BURG)],6.76,2.19,6.13,3.92,'Average SNR (dB)','Mean rate (bit/s/Hz)',(-5,20),(0,10),True,True)
takeaway(s,'Use a distribution and an average to expose different aspects of the same experiment.',6.12)
caption(s,'Fig. A1. Same 500 seeded channels as Fig. 3. Empirical CDF and mean rate; perfect selection CSI, no overhead.')
note(s,'双图结果页：两个面板宽度一致，(a)(b)面板标识，底部共享结论。使用同一颜色表示同一基线。','ECDF每列独立排序；CDF来自10dB各信道实现。均值图与主结果完全相同，便于一页比较。','data/rate_cdf_10db.csv; data/mean_rate_vs_snr.csv.')
# 22
s=base('Selection quality and observation cost belong together','APPENDIX  /  BASELINE TABLE')
a=D['mean_rate_vs_snr'];vals=[float(a[k][3]) for k in ['fixed_mean','five_position_mean','grid_oracle_mean']]
table(s,['Method','Candidate positions','Mean rate at 10 dB','Selection information'],[
('Fixed', '1',f'{vals[0]:.3f} bit/s/Hz','No spatial search'),
('5-position selection','5',f'{vals[1]:.3f} bit/s/Hz','Perfect CSI at 5 positions'),
('Grid-search oracle','401',f'{vals[2]:.3f} bit/s/Hz','Perfect CSI at all grid positions')],.75,2.15,[3.0,2.45,2.6,3.75],.87,17)
txt(s,'What this comparison establishes',.85,5.56,5.7,.4,20,BURG,True);txt(s,'More candidate positions can improve gross rate.',.85,6.02,5.65,.5,17)
txt(s,'What to add in a hardware study',7.35,5.56,5.0,.4,20,BURG,True);txt(s,'Probe time, movement time, CSI error and energy.',7.35,6.02,5.0,.5,17)
caption(s,'Table A1. Actual output of the self-generated simulation; means over 500 realizations, with fixed seed 2026.',y=6.69)
note(s,'基线/消融表：三线表风格；单位放列名或数据里。列出基线信息条件，避免只比较最好的一行。','这些数值是仿真gross rate；候选数不等于实测pilot数，信道测量时间未建模。', 'data/metrics.json; data/generate_data.py.')
# 23 bilingual
s=base('空间可调性：把位置引入信道设计','APPENDIX  /  BILINGUAL LAYOUT')
label(s,'从物理机制到可验证结论',.7,1.8)
txt(s,'研究问题',.8,2.33,5.2,.5,24,BURG,True,font=CN)
txt(s,'在有限移动区域内，如何利用多径相位变化，改善接收功率或空间可分性？',.8,3.03,5.05,1.1,21,font=CN)
eq(s,r'R(\mathbf{r})=\log_2\!\left(1+\frac{P|h(\mathbf{r})|^2}{\sigma^2}\right)',.8,4.4,5.2,1.08,25)
txt(s,'结论需要同时说明信道条件、基线与移动开销。',.8,5.88,5.05,.65,20,GRAY,font=CN)
a=D['two_path'];chart(s,[('Two-path example',a['x_over_lambda'],a['normalized_power'],BURG)],6.43,2.24,6.13,3.94,'Position  x / λ','Normalized power',(-2,2),(0,1.05),False)
caption(s,'图 A2. 双径解析示例；固定远场路径，归一化功率；用于说明版式与物理机制。',x=6.7,y=6.37,w=5.8)
note(s,'中文/双语页：中文字型Noto Sans CJK SC，正文21 pt；英文与符号用Arial/Cambria Math。左侧论述，右侧图表；可直接替换成中文报告。','仅是前面解析例子的中文表述，不额外宣称测量结果。','Fig. 1 teaching example; [2].')
# 24 specifications hidden
s=base('Template guide — preserve the academic hierarchy','TEMPLATE GUIDE  /  HIDDEN IN SLIDESHOW')
s._element.set('show','0')
label(s,'REAL SIZES, NOT PLACEHOLDER LABELS',.7,1.8)
txt(s,'Main claim / slide title  ·  28 pt',.8,2.36,11.5,.54,28,INK,True)
eq(s,r'R=\log_2\!\left(1+\frac{P|h|^2}{\sigma^2}\right)',.8,3.19,7.1,1.12,30,align='left')
txt(s,'Hero equation 30 pt\nDerivation 24–26 pt\nSymbol definitions 17–19 pt',8.8,3.2,3.5,1.5,18,GRAY)
txt(s,'Body text 20 pt: state the assumption, explain the mechanism, then read the evidence.',.8,4.8,11.6,.78,20)
txt(s,'Caption 14 pt: identify the metric, conditions, data origin and figure number. [reference]',.8,5.9,11.6,.42,14,GRAY)
caption(s,'Copy slides 3–14 or 19–23; replace content in place. Detailed Chinese replacement instructions are in every slide’s Notes.',y=6.63)
note(s,'隐藏的字号实样页：放映时默认跳过，编辑时可见。标题28 pt、主公式30 pt、正文20 pt、图注14 pt。复制需要的示例页后换文字、公式和数据；不要只改颜色。','页1–15为完整示例库，16–17文献；18附录分隔；19–23备用版式；24隐藏规格。原十分钟报告建议择取9–12页。','Original design. Logo provenance in assets/logo_provenance.json.')
for slide in prs.slides:
 for sh in slide.shapes:
  sp=sh._element.find(Q('http://schemas.openxmlformats.org/presentationml/2006/main','spPr'))
  if sp is not None:
   for tag in ['effectLst','effectDag']:
    for old in sp.findall(Q(NSA,tag)):sp.remove(old)
   etree.SubElement(sp,Q(NSA,'effectLst'))
  style=sh._element.find(Q('http://schemas.openxmlformats.org/presentationml/2006/main','style'))
  if style is not None:
   ef=style.find(Q(NSA,'effectRef'))
   if ef is not None:ef.set('idx','0')
# set the document theme to readable sans-serif defaults
for part in prs.part.package.iter_parts():
 if str(part.partname).startswith('/ppt/theme/'):
  try:
   root=etree.fromstring(part.blob)
   for n in root.findall('.//'+Q(NSA,'latin')):n.set('typeface',FONT)
   for n in root.findall('.//'+Q(NSA,'ea')):n.set('typeface',CN)
   part._blob=etree.tostring(root)
  except Exception:pass
name='CityUHK_Wireless_Academic_Template'
prs.save(OUT/(name+'.pptx'))
(OUT/'slide_index.json').write_text(json.dumps(slide_meta,ensure_ascii=False,indent=2))
print(json.dumps({'file':str(OUT/(name+'.pptx')),'slides':len(prs.slides),'gain_10db':gain,'mean_rates_10db':vals}))
