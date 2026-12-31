# Known Issues — LEGO-Block-Creator

The inventory persistence issue tracked in [#2](https://github.com/willtheorangeguy/LEGO-Block-Creator/issues/2)
is covered by `test_restart` in `tests/test_main.py`.

## 2. The copyright command names a company that is not the copyright holder

**Severity:** Low  
**Where:** `main.py` -> the `copyright` / `license` command; module header; `LICENSE.md`

**What:** The command prints `Copyright (C) 2018-2023 Dog Face Development Co.` and refers the user to `LICENSE.md`. The module's own header reads `Copyright (C) 2016-2026 @willtheorangeguy`, and `LICENSE.md` is MIT in willtheorangeguy's name. Three different attributions, two different date ranges. The same phantom company appears in `ProgramVer`'s version window, where it is likewise placeholder text.

**Why it matters:** This is the one command whose entire job is stating the copyright accurately, and it states someone else's. It is also the output a user is most likely to quote or screenshot when asking about licensing. The stale end date (2023) compounds it -- a copyright notice that stopped being maintained is a small signal that nobody has looked at this in a while, on the one line where that matters.

**Suggested fix:** Print the same holder and range as the module header and `LICENSE.md`, or better, read the year from `datetime` and the holder from package metadata so the three cannot drift apart again.


---

## Also, across every repository

**`.bandit` is present on disk but untracked in git.** Verified in PyWorkout, treklogger,
skyscanner-cli, booking-cli, piggy, and aibot — the config file exists locally in each but
`git ls-files` does not know about it, so none of it reached GitHub.

The August 2026 security sweep therefore looks complete locally and landed nowhere. Worth
checking across all 44 repositories it covered.
