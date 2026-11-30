# Scripts

- **look.py**: the calculation script for *Expressionalism Toolkit*. It reads the blocks a runner writes with the Runner Prompts, checks them, works out every Worksheet figure in exact arithmetic, and lays out the tables of the output. It makes no judgment. Python 3.8 or later, standard library only.
- **metrics_checks.py**: the fixture checks reported in *Metrics Checks*. It needs look.py in the same folder.

Usage:

```text
python3 look.py RUN.txt              check, compute and lay out a run
python3 look.py RUN.txt --final      the complete run, with Block 4
python3 look.py --example            print the Mill Road input blocks
python3 look.py --selftest           run look.py's built-in checks
python3 metrics_checks.py            run the fixture checks
```

Where a script and the Toolkit differ, the Toolkit governs.
