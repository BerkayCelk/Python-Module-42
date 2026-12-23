# 42 Python Modules 00 to 10

My solutions to the Python modules of the 42 curriculum, modules 00 to 10. Each folder is one module and follows its subject: same exercise directories, same file names, same function signatures.

I am a mechanical engineering student and I wanted a Python base I can build on for robotics work later. These modules are short, one concept per exercise, so I used them as a checklist: functions and types first, then classes, exceptions, files, imports, Pydantic and decorators.

**Status: all 11 modules are here and run, but nobody has graded them.** I wrote modules 00 to 04 myself between April and July 2026, and had done parts of 5, 6 and 9. The rest (all of 7, 8 and 10, plus the missing exercises in 5, 6 and 9) was written on 23 December 2026 by Antigravity, a coding agent, from the subject PDFs; I set the targets and checked the results against the subjects. 42's moulinette has not run on this repo.

## The modules

| Folder | Subject title | What it covers |
| --- | --- | --- |
| `Python Module 00` | Growing Code | functions, `input`/`print`, type hints, recursion |
| `Python Module 01` | Code Cultivation | classes, inheritance, static and class methods, nested classes |
| `Python Module 02` | Garden Guardian | exceptions |
| `Python Module 03` | Data Quest | lists, tuples, dicts, sets, `collections` |
| `Python Module 4` | Data Archivist | files, `sys.argv`, stdin/stdout/stderr |
| `Python Module 5` | Code Nexus | abstract classes, polymorphism |
| `Python Module 6` | The Codex | imports, packages, `__init__.py`, circular imports |
| `Python Module 7` | DataDeck | abstract factory, capabilities, strategy |
| `Python Module 8` | The Matrix | virtualenv, requirements, Poetry, environment variables |
| `Python Module 9` | Cosmic Data | Pydantic v2 models and validators |
| `Python Module 10` | FuncMage | lambdas, higher-order functions, scoping, `functools`, decorators |

## What is where

87 `.py` files sit inside the module folders. Folder names are the ones I used in April, so keep the spaces: ` Python Module 00 ` has a space on both sides, and the folders from 4 to 10 are not zero padded (`Python Module 4`, not `Python Module 04`).

` Python Module 00 /main.py` is the helper test script that came with the subject, not my code. `python0.pdf` in module 00 and `python5.pdf` in module 5 are the subjects themselves.

## Running one

```bash
cd "Python Module 6"
python3 ft_alembic_0.py
```

Module 09 needs Pydantic v2 (`pip install pydantic`). Module 08 carries its own dependency files: `Python Module 8/ex1/requirements.txt` (pandas, numpy, matplotlib, requests) and `Python Module 8/ex2/requirements.txt` (python-dotenv, with `.env.example` to copy).

Two scripts in module 06 are supposed to crash. `ft_alembic_4.py` raises an AttributeError because `create_earth` is not exported, and `ft_kaboom_1.py` raises an ImportError from a circular import. The subject asks for exactly that output.

## What is still rough

- `Python Module 02/ex0/ft_first_exception.py` crashes with a NameError: the function is defined as `test_tempereture` and called as `test_tempreture`, while the subject asks for `test_temperature`.
- In module 04, `ex0`, `ex1` and `ex2` read `sys.argv[1]` before checking `len(sys.argv)`, so running them with no argument gives an IndexError instead of the usage line. The usage text also has copy-paste names: `ft_ancient_text.py` in ex1 and `fv_ancient_text.py` in ex2.
- flake8 reports about 100 items. Most are tabs and whitespace on blank lines in files written in spring; one is the undefined name above (F821) and three are f-strings with no placeholder (F541).
- mypy has not been run over the whole repo since the December changes.
