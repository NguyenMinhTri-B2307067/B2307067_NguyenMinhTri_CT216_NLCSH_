# Template distillation: Mẫu luận văn/niên luận CTU

## Source and integrity

- Original: `C:\Users\nguye\Downloads\[]MauLuanVan-NienLuan.doc`
- Working conversion: `tmp/report-doc/template.docx`
- Original SHA-256: `81DAFD22F4974F8EECB6B509620CA116EECD66E7B366185A0321C1BCAB75A9E6`
- The original `.doc` is read-only for this task. All work is performed on copies.

## Layout contract

- Paper: A4 portrait, 210 × 297 mm.
- Cover pages: bordered frame, centered hierarchy, separate outer and inner covers.
- Main content: top 3 cm, bottom 3 cm, left 3.5 cm, right 2 cm.
- Body type: Times New Roman, 13 pt, Unicode, 1.2 line spacing.
- Main chapters start on new pages.
- Page number centered in the footer; preliminary pages use lower-case Roman numerals and main content uses Arabic numerals.

## Required document sequence

1. Outer cover.
2. Inner cover with supervisor and student blocks.
3. Acknowledgements.
4. Vietnamese abstract.
5. English abstract.
6. Table of contents.
7. List of figures.
8. List of tables.
9. Introduction.
10. Chapter 1 — Requirements specification.
11. Chapter 2 — Solution design and theoretical basis.
12. Chapter 3 — Implementation and achieved results.
13. Chapter 4 — Evaluation and testing.
14. Conclusion and future work.
15. References.
16. Appendix — installation and usage guidance.

## Reusable design decisions

- School and faculty hierarchy is centered and bold on covers.
- Report title is uppercase and bold, with generous vertical spacing.
- Chapter headings use a three-level numbered hierarchy and are eligible for automatic TOC generation.
- Figures and tables are centered, captioned and numbered by chapter.
- Tables use thin black borders, gray header fill, 11–12 pt text, and repeat headers when spanning pages.
- Diagrams use a restrained blue-gray palette for readability while retaining the formal black-and-white academic appearance.

## Content slots and assumptions

- Project title: `XÂY DỰNG HỆ THỐNG THƯƠNG MẠI ĐIỆN TỬ LINH KIỆN MÁY TÍNH VÀ HỖ TRỢ XÂY DỰNG CẤU HÌNH PC`.
- Product name: `ELITE PC`.
- Student name is provisionally `Nguyễn Minh Trí`, derived from the project configuration. It remains editable.
- Student ID, cohort and supervisor are not available in the repository; they are represented as clearly marked placeholders.
- Current implementation evidence is taken from the local source code, migrations, routes, seeded database and automated test output.
- Sensitive values such as application keys, Reverb secrets and full bank account numbers must not appear in the report.

## Template mapping

- Existing outer-cover geometry is reproduced on page 1.
- Existing inner-cover geometry is reproduced on page 2.
- The instructional pages in the source template are not included in the final report; their rules are applied to the final body.
- Existing styles are normalized into semantic Word styles (`Title`, `Heading 1`–`Heading 3`, `Normal`, `Caption`) while preserving visual equivalence.

