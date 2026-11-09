#!/usr/bin/env python3
"""Rebuild both bilingual study editions from LaTeX and original question PDFs."""
from pathlib import Path
import argparse
import subprocess
import tempfile
import fitz

ROOT = Path(__file__).resolve().parent
MATERIALS = ROOT.parent
ORIGINALS = MATERIALS / '03_additional_examples'
OUTPUT = MATERIALS / '04_bilingual_solutions'
EDITIONS = {
 '01-03': [
  ('L1', 'Lecture_01/6603_Lecture1_additional examples.pdf', ['Q1-Q2','Q3-Q7']),
  ('L2', 'Lecture_02/6603_Lecture2_additional examples.pdf', ['Q1-Q2','Q3','Q4(1-3)','Q5','Q6']),
  ('L3', 'Lecture_03/6603_Lecture3_additional examples.pdf', ['Q1-Q2','Q3-Q4','Q5-Q6']),
 ],
 '05-06': [
  ('L5-1', 'Lecture_05/6603_Lecture5_additional examples_1.pdf', ['Q1-Q2','Q3-Q5']),
  ('L5-2', 'Lecture_05/6603_Lecture5_additional examples_2.pdf', ['Q1-Q2','Q3-Q4','Q5','Q6-Q8']),
  ('L6', 'Lecture_06/6603_Lecture6_additional examples.pdf', ['Q1','Q2','Q3']),
 ]}

def build(edition):
    source = ROOT / f'Lecture_{edition}'
    work = ROOT / 'work'
    work.mkdir(exist_ok=True)
    OUTPUT.mkdir(exist_ok=True)
    count = sum(len(pages) for _,_,pages in EDITIONS[edition])
    with tempfile.TemporaryDirectory(prefix=edition+'-',dir=work) as tmp:
        tmp = Path(tmp)
        for _ in range(2):
            result = subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error',
                                     f'-output-directory={tmp}',str(source/'main.tex')],
                                    cwd=source,capture_output=True,text=True)
            if result.returncode:
                raise RuntimeError(result.stdout[-7000:])
        log = (tmp/'main.log').read_text()
        if any(x in log for x in ['Missing character:','Overfull \\hbox','Overfull \\vbox']):
            (work/f'{edition}_typesetting.log').write_text(log)
            raise RuntimeError(f'Inspect {edition}_typesetting.log for overflow or missing glyphs')
        doc = fitz.open(tmp/'main.pdf')
        main_pages = len(doc)
        toc = doc.get_toc()+[[1,'Original questions / 手写原题附录',main_pages+1]]
        index = 0
        for group,relative,descriptions in EDITIONS[edition]:
            with fitz.open(ORIGINALS/relative) as original:
                assert len(original)==len(descriptions)
                toc.append([2,f'{group}: original questions',len(doc)+1])
                for i,p in enumerate(original):
                    index+=1
                    w,h=p.rect.width,p.rect.height
                    q=doc.new_page(width=w,height=h+36)
                    q.show_pdf_page(fitz.Rect(0,18,w,h+18),original,i,rotate=p.rotation)
                    q.insert_text((14,12),f'ORIGINAL QUESTIONS | {group} | {descriptions[i]} | source page {i+1}/{len(original)}',fontsize=8,fontname='helv',color=(.1,.21,.29))
                    q.insert_text((14,h+30),Path(relative).name,fontsize=7,fontname='helv',color=(.3,.38,.43))
                    q.insert_text((w-190,h+30),f'Appendix {index}/{count} | PDF page {len(doc)}',fontsize=7,fontname='helv',color=(.3,.38,.43))
                    toc.append([3,f'{group}: {descriptions[i]} (original)',len(doc)])
        doc.set_toc(toc)
        doc.set_page_labels([{'startpage':0,'prefix':'','style':'D','firstpagenum':1}])
        doc.set_metadata({'title':f'Wireless Communication - Lectures {edition} Bilingual Exercises',
                          'author':'Study edition','subject':'English and Chinese questions and worked solutions',
                          'creator':'XeLaTeX and PyMuPDF'})
        staged=tmp/'complete.pdf'
        doc.save(staged,garbage=4,deflate=True)
        total=len(doc)
        doc.close()
        filename=f'Lectures_{edition}_Bilingual.pdf'
        staged.replace(OUTPUT/filename)
        print(f'{filename}: {main_pages} study pages + {count} original pages = {total} pages')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--edition',choices=list(EDITIONS))
    args=parser.parse_args()
    for edition in ([args.edition] if args.edition else EDITIONS):build(edition)
