# Source Corrections

## `ROOMBOJECT` typo

The original initialization includes:

```basic
LET ROOMBOJECT$(6,6)="EMPTYSAW"
```

Later code unambiguously uses `ROOMOBJECT$(6,6)` when `REVEAL SAW` succeeds. The Python port initializes that intended slot as `EMPTYSAW`. The archived BASIC source is not modified.
