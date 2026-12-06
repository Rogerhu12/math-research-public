# Both full-index half-integer gaps for the discriminant-108 angle

Let $\alpha=(-1114+3\sqrt{3})/1693$, $j\ge1$, $t$ odd, and $x=j(j\alpha-t/2)$. For any $b\in[.695,.705]$,

$$|x+b|>.093,\qquad |x-b|>.038.$$

In particular these comparisons permit either sign choice in a half-turn first phase once that phase and its remainder have been enclosed on the same geometric field.

Put $N=1693t^2+4456jt+2932j^2$. The minimal polynomial gives $N=4\cdot1693x^2/j^2-4\sqrt{108}\,x$. Since $t$ is odd, $N\equiv1\pmod4$. Its reduction mod $9$ equals $(t+5j)^2$, so the only possibilities mod $9$ are $0,1,4,7$.

Suppose $j\ge200$. The first forbidden distance would give $-.798\le x\le-.602$, hence $25<N<37$. Among the integers in this interval congruent to $1$ mod $4$, the values $29$ and $33$ have residues $2$ and $6$ mod $9$. The second forbidden distance would put $.657\le x\le.743$, giving $-31<N<-27$, with no integer congruent to $1$ mod $4$. The integer checker evaluates both pairs of strict comparisons, including the finite $4\cdot1693x^2/200^2$ correction.

For $1\le j<200$, any possible violation has $|2j\alpha-t|<1.6/j$. Four odd candidates near $\lfloor2j\alpha\rfloor$ therefore suffice for each $j$, with both neighbors retained even at $j=1$. The checker uses $2^{160}$-directed division and integer square root and compares $796$ complete intervals. The closest values for the two sign choices in this finite range occur at $(j,t)=(7,-9)$ and $(100,-131)$, respectively. The two positive norm values framing the large-index comparison are represented by $(j,t)=(355,-465)$ and $(10,-13)$.

[Directed arithmetic](2026-12-06-e68bc6c3-amplitude-discriminant108-both-halfturn-signs.mjs) · [finite receipt](2026-12-06-e68bc6c3-amplitude-discriminant108-both-halfturn-signs-receipt.json). The result concerns this arithmetic angle and the stated interval of first-phase values. Applying it to a complete optical symbol requires a proven first phase within that interval, a bound on the remainder, and the matching sign and Fourier normalization.

## All four quarter phases in a smaller first-phase window

For $b\in[.69885,.70050]$, every integer $t$, every $j\ge1$, and either sign, put $z=j(j\alpha-t/4)$. Then $|z\pm b|>.00012$, improving to $>.003$ for every $j\ge200$. This covers all four Maslov sectors. The half-turn conclusion above has the larger constant on its own residue class.

Here $N=1693t^2+8912jt+11728j^2=16\cdot1693 z^2/j^2-16\sqrt{108}\,z$. If $j\ge1024$ and $|z\pm b|\le.003$, then $.69585\le |z|\le.70350$. Direct directed rational comparisons put the positive or negative integer $N$ strictly between $115$ and $117$ or between $-117$ and $-115$. Both remaining integers are excluded modulo $144$. Indeed, $N\equiv13t^2\pmod {16}$ excludes $-116$. If $N=116$, then $t\equiv2\pmod4$ and its half-turn norm $N/4=29$ contradicts the square condition modulo $9$.

For the two finite ranges the checker compares complete Q160 intervals for $j\alpha$. It includes ten integers around $4j\alpha$ at every $j$, which includes every possible violation. In $1\le j\le199$ the closest pair occurs at $j=18,t=-47$. In $200\le j\le1023$ it occurs at $j=902,t=-2363$. The smaller four-sector bound depends on the narrower first-phase interval; at $j=18$ the dangerous center $-j(j\alpha-t/4)$ is approximately $.6987280656$ and belongs to the larger $[.695,.705]$ window.

## Alternative first phases and sign convention

Write $z=j(j\alpha-t/4)$ with $j>0$. In the table, $+$ means $|z+b|$ and $-$ means $|z-b|$. The sector is $t\bmod4$. A lower bound $\delta$ in the column gives, for **every** integer $t$ in that residue class,

$$\left|1-e^{2\pi i(j\alpha+\sigma b/j-t/4)}\right|\ge 4\delta/j.$$

Here $\sigma$ is the sign printed in the table. Thus a convention $1+\zeta e^{i(2\pi j\alpha+\beta/j)}$ uses $\sigma b=\beta/(2\pi)$ and $e^{2\pi i t/4}=-\overline\zeta$. A signed negative Fourier index is reduced by conjugation, which exchanges $t$ and $-t$. No numerical subprincipal coefficient or sign is inferred by this normalization.

| Sector | Sign | All $j$, $.69885\le b\le.70050$ | All $j$, $.706\le b\le.711$ | $j\ge1024$, $.706\le b\le.711$ |
|---:|:---:|---:|---:|---:|
| 0 | + | 0.02527 | 0.02461 | 0.03242 |
| 0 | - | 0.06930 | 0.05880 | 0.05880 |
| 1 | + | 0.00012 | 0.00235 | 0.00235 |
| 1 | - | 0.05473 | 0.04681 | 0.06240 |
| 2 | + | 0.09744 | 0.10459 | 0.10459 |
| 2 | - | 0.04230 | 0.04945 | 0.05638 |
| 3 | + | 0.00306 | 0.00235 | 0.00235 |
| 3 | - | 0.05396 | 0.06111 | 0.06240 |

For the independent high-index table, precompute the represented residues of $N=1693t^2+8912jt+11728j^2$ modulo $144$ for each sector. Given a proposed distance $d$, enclose the relevant signed interval for $z$, multiply it by $-16\sqrt{108}$, and add the interval $[0,16\cdot1693\max|z|^2/1024^2]$. Every integer in this closed interval must avoid that sector's represented norm residues. The checker searches only in exact integer hundred-thousandths and verifies each printed high-index threshold. In the finite head it includes all eleven integer lifts from $\lfloor4j\alpha\rfloor-5$ through $\lfloor4j\alpha\rfloor+5$. Its receipt gives the minimizing finite pair in each sector and the finite and high prices separately. These are conditional alternatives for a normalized complete phase; a computed partial phase does not choose the row.
