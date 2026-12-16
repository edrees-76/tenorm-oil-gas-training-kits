#!/bin/sh
# full_v2.md and the 3 tab parts -> docx (pandoc markdown reader; images embedded)
cd /mnt/project-files/merged
F=markdown-superscript-subscript-smart-tex_math_dollars-raw_tex-example_lists-citations+lists_without_preceding_blankline
pandoc full_v2.md -f $F -t docx -o build/full_v2.docx
for k in 1 2 3; do pandoc build/tab${k}_v2.md -f $F -t docx -o build/tab${k}_v2.docx; done
