# Exact homogeneous arithmetic constant of the selected threefold rotation

Put $\alpha=(-1114+3\sqrt3)/1693$ and $\|x\|=\min_{m\in\mathbb Z}|x-m|$. The minimum over every integer $n\ge1$ of $n\|n\alpha\|$ occurs only at $n=142$. It lies strictly between $.09615035354015$ and $.09615035354016$, with nearest integer $-93$.

For $P(X)=1693X^2+2228X+733$ the discriminant is 108. For the integer nearest to $n\alpha$, put $d=n|m-n\alpha|$. Irrationality of both roots gives
$$
1\le |1693m^2+2228mn+733n^2|\le d\big(\sqrt{108}+1693d/n^2\big).
$$
For $n\ge1693$ the right side is less than one if $d\le .0962$. The [integer checker](2026-12-06-e68bc6c3-amplitude-A1693-constant-check.mjs) tests the $1692$ smaller denominators, enclosing $\sqrt3$ by its adjacent multiples of $10^{-50}$. It verifies the nearest integer separately at each denominator and gives a strict $.105$ lower bound for every other finite row. The [short receipt](2026-12-06-e68bc6c3-amplitude-A1693-constant-receipt.json) records the resulting intervals.

Consequently $|e^{2\pi i n\alpha}-1|\ge 4\|n\alpha\|>.3846014141606/|n|$ for $n\ne0$. These constants refer to the specified algebraic target. Verifying its realization and the size of a conjugacy for a concrete characteristic map requires separate estimates.
