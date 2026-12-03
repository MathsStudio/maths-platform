
## Slide hold rule (added 3 Dec 2026)
- A slide must never change until every animation on it has finished (answer digits, decimal point, carries, labels), then a pause of about 1.5 s.
- Implemented in p6sync.py `_result_digits` (called last in `retime`): when one sentence states the result ("3.45 plus 2.8 is 6.25"), 1.5 s is added after that sentence, the answer digits appear one by one (ones first) just before the pause, and the decimal point appears with the ones digit (p5d.py v_dcol).
- Figures on "Let's remember" and "Let's learn" slides must use the same numbers the voice reads (p6v.py `_o(T,n, R1=..., R2=...)`); check narration numbers against figure numbers for every new topic (scanov2.py).
- Applies to P7, S1, S2, S3 and every later build; run the frame check on the first 10-25 s of each lesson.
