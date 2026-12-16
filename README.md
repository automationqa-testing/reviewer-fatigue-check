# reviewer-fatigue-check (TDL-90)

A change that touches no function must show Reviewer Fatigue as 0.0 (score 100), not N/A.

1. Scan `main`. This first scan is the baseline, so Reviewer Fatigue has no value yet.
2. Add a commit that changes only a comment outside any function.
3. Scan `main` again. Check Reviewer Fatigue.

README-only change for scan 2: no function was edited.
