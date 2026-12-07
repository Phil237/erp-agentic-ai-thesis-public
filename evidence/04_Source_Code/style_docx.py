#!/usr/bin/env python3
"""Post-process pandoc docx: bordered, repeating-header tables in thesis style."""
import sys
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import RGBColor


def borders(tbl):
    tblPr = tbl._tbl.tblPr
    for old in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(old)
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), "666666")
        b.append(e)
    tblPr.append(b)


def header(tbl):
    if not tbl.rows:
        return
    tr = tbl.rows[0]._tr
    trPr = tr.get_or_add_trPr()
    h = OxmlElement("w:tblHeader")
    h.set(qn("w:val"), "true")
    trPr.append(h)
    for cell in tbl.rows[0].cells:
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:fill"), "EEEEEE")
        cell._tc.get_or_add_tcPr().append(shd)


for path in sys.argv[1:]:
    d = Document(path)
    n = 0
    for tbl in d.tables:
        borders(tbl)
        header(tbl)
        n += 1
    d.save(path)
    print(f"{path}: {n} tables styled")
