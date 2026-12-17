# DRINK Command Correction

## Original source

The Turbo BASIC evaluator contains the selector:

```basic
CASE ",DRINK","IMBIBE"
```

Because the comma is inside the quoted string, the first literal is `,DRINK`, not `DRINK`.

## Effect

Normal player input is uppercased to `DRINK`. It therefore does not appear capable of matching the literal `,DRINK` in the supplied source. `IMBIBE` remains reachable.

## Python correction

The Python port uses:

```python
if verb in {"DRINK", "IMBIBE"}:
    print("Andrea says that you are not thirsty.")
```

This preserves the original response and treats the leading comma as an apparent typographical error.

## Scope

No additional drinking mechanics were added. This is only a command-token correction.
