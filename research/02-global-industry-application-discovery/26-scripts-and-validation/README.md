# Reproduction and source handling

Run at the Phase 02 directory in a disposable copy with Python 3.10 or later and PyMuPDF. Curl is used only for missing UN or Census files. No API key or paid service is needed. The bundled public data snapshots support offline recalculation. The report and validation scripts regenerate derived documents. Review local edits first.

```sh
python3 -B 26-scripts-and-validation/inventory.py
python3 -B 26-scripts-and-validation/analyze.py
python3 -B 26-scripts-and-validation/publish.py
python3 -B 26-scripts-and-validation/check.py
```

The source register lists the exact WDI requests. WB corresponds to internet.json. WDI1–4 correspond to the four files named after their indicator codes. Replace a snapshot only after checking release dates, schema, missing countries and definitions. OUTSIDE marks a year outside the extraction for those four indicators. The Census workbook is read as XML with no macro execution. Source rows hold the original partial markers. The UN PDF supplies scope references. Printed and PDF page numbers differ. Inspect the matching class heading if a page contains several references.

Screening notes contain a division, decision, constraint and ordered sequence of class factors. The first letter codes direct (b), conditional (c), limited (l), physical limitation (f), supporting (s), no additional value (n) or unresolved (u). Class reasons follow the same official order. Never reorder, change editions or insert a class without manually checking every affected alignment. The Python lists are authored judgments and examples, not synthetic interviews. Chart and dictionary regeneration reads the authoritative CSVs. The progress register and index are local editorial records.

Keep original attribution and file notices. This local research copy grants no additional redistribution rights. Consult each publisher before external distribution. No third-party source is represented as endorsing NexUP.
