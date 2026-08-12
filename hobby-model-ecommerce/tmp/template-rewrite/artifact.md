# Template execution contract

## Reference

- Authoritative source: `C:\Users\nguye\Downloads\B2306680_TranThiThuyQuynh_CT216H_NLCS.docx`
- Read only working copy: `G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\template-rewrite\reference-template.docx`
- SHA 256: `18a0adc37b8db6c3379d04e7dfd95014e9f5de50cdbf1b25b8383341eaf19c8f`
- Source pages: 33
- Source sections: 3
- Render evidence: `template-reference-render`
- Style evidence: `template-style-evidence.json`
- Package inventory: `package-inventory.json`

## Page system

- Paper: A4 portrait, 8.27 by 11.69 inches.
- Margins: left 1.38 inches, right 0.79 inches, top 1.18 inches, bottom 1.18 inches.
- Header distance: 0.50 inch. Footer distance: 0.50 inch.
- Section 1 contains two unnumbered covers and uses different first page furniture.
- Section 2 contains preliminary matter, begins on a new page, and uses lower Roman page numbers.
- Section 3 contains the report chapters, begins on a new page, and restarts Arabic page numbering at one.
- Running header begins after the covers. It contains the course label and report topic in small italic Times New Roman above a thin black rule.
- Page number is centred in the footer.

## Typography

- Typeface: Times New Roman throughout, with Segoe UI Symbol used only for the decorative book symbol on the covers.
- Body: approximately 13 points, justified, one and one half line spacing, first line indent approximately one centimetre.
- Heading 1: 14 points, bold, 12 points before and after, one point two line spacing. Chapter headings begin on a new page.
- Heading 2: 13 points, bold, six points before and after.
- Heading 3: body size with bold hierarchy and compact spacing.
- Captions: 9 points, italic, centred, ten points after.
- All text, rules, table borders, and captions are black. Tables have no coloured fill.

## Lists and tables

- Lists use the source numbering and bullet conventions with a hanging indent and aligned wrapped lines.
- Tables use black single line borders, compact Times New Roman text, vertically centred cells, and no coloured shading.
- Figure captions follow the pattern `Figure chapter-number. Title` and remain paired with the image.

## Components

- Cover one: university heading, decorative symbol, university logo, programme block, project title, student block, date, and rectangular border.
- Cover two: the same institutional block plus department, lecturer and student columns, date, and rectangular border.
- Preliminary pages: acknowledgments, abstract, table of contents, and list of figures.
- Main report: five chapters followed by references.
- Figures are centred and scaled within the printable width.

## Content flow for the ELITE PC rewrite

1. Two covers.
2. Acknowledgments.
3. Abstract.
4. Table of contents.
5. List of figures.
6. Chapter 1. Introduction.
7. Chapter 2. Requirements specification.
8. Chapter 3. System design.
9. Chapter 4. Solution implementation, result and testing.
10. Chapter 5. Conclusion.
11. References.

## Slot map

- Cover institutional names, logo, decorative mark, programme wording, border, alignment, and date placement: preserve.
- Cover project title: replace with the ELITE PC project title.
- Cover student name and identifier: replace with Nguyen Minh Tri and B2307067.
- Cover class: replace with 2023 to 2027, cohort K49.
- Cover lecturer: preserve Ph.D. Tran Cong An.
- Running header topic: replace with ELITE PC E Commerce and PC Builder.
- All content after the second cover: rewrite for the ELITE PC system while retaining source derived page geometry, hierarchy, header, footer, figure treatment, and chapter structure.
- Source assignment management screenshots, diagrams, citations, bibliography, and prose: remove.
- ELITE PC PowerDesigner diagrams, interface screenshots, tables, test evidence, and references: insert.

## Package preservation

- Preserve the logo media, cover border drawing, cover paragraph geometry, theme, font table, and cover relationships from the source.
- Preserve the source page dimensions and three section pattern.
- Body media, body relationships, content fields, and bibliography may be replaced because the report topic is completely different.
- Package part size and hash inventory is recorded in `package-inventory.json`.

## Fidelity gates

- The two covers must remain visually recognisable as the source form and retain the original logo, border, hierarchy, and positioning.
- Body pages must use the same A4 margins, Times New Roman hierarchy, running header rule, centred page number, and black only treatment.
- Preliminary numbering must be Roman and the main body must restart at Arabic page one.
- Table of contents and figure list must contain only ELITE PC entries.
- No source author name, student identifier, assignment management topic, source screenshots, or source bibliography may remain.
- Every page must render without clipping, overlap, broken tables, missing images, or unintended blank pages.
