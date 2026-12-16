#!/usr/bin/env python3
"""merge_tabs_v2.py OUT T1 T2 T3 : join tab docx exports with page breaks (docxcompose)."""
import sys
from docx import Document
from docx.enum.text import WD_BREAK
from docxcompose.composer import Composer
out,*ins=sys.argv[1:]
master=Document(ins[0]); c=Composer(master)
for f in ins[1:]:
    master.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    c.append(Document(f))
c.save(out); print('saved',out)
