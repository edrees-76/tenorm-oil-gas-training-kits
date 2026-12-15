#!/bin/sh
# full.md -> full.docx (pandoc markdown reader; images embedded)
cd /mnt/project-files/merged
pandoc full.md -f markdown-superscript-subscript-smart-tex_math_dollars-raw_tex-example_lists+lists_without_preceding_blankline -t docx -o build/full.docx
