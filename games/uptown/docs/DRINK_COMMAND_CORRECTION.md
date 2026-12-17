# DRINK Command Correction

The Turbo BASIC command selector contains:

```basic
CASE ",DRINK","IMBIBE"
```

The leading comma is part of the first string literal, so normal input `DRINK` cannot match it. The surrounding response text and the `IMBIBE` synonym make the intended command clear.

The Python port therefore recognizes **DRINK** and **IMBIBE**. This is treated as a source typo correction, not a gameplay redesign. The archived `UPTOWN_ORIGINAL_TURBO_BASIC.BAS` remains unchanged.
