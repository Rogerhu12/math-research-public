# A surviving true circular sector excludes the returned early-cut clock from exact thick attachment

The directed preflight in run **47266342655**, job **144817770199**, gives a strict curvature obstruction for the long polar clock selected in 47257977559 and used in 47261679455. The statement is conditional on exact \(C^2\) attachment to the original smooth shoulder at its returned early cut. It covers a specified box of radial polynomial coefficients, independently of every proposed outer-annulus position or positive core.

## Exact statement and scope

Write the polar metric as \(q(r)^{-2}(dr^2+r^2du^2)\), with poleward arclength \(ds=-dr/q\), \(p=r/q\), and \(y=(r^2-c)/(1-c)\). Here \(c=5404319552844595/36028797018963968\). The central polynomial is the exact dyadic definition reconstructed from the saved receiver, whose nonzero power coefficients in \(y\) are

| Power | Exact coefficient |
| --- | --- |
| 0 | \(81535286606679711005992289262633/162259276829213363391578010288128\) |
| 1 | \(131024366039589785669487679284183/162259276829213363391578010288128\) |
| 5 | \(-7528576972188103/36028797018963968\) |
| 6 | \(8021769865776989/72057594037927936\) |
| 7 | \(2013621513971341/144115188075855872\) |

Allow every one of the nine coefficients, including the zero coefficients, to change independently by at most \(2^{-32}\). Keep \(c\) fixed and retain the two poles with
\[
H\ge 1387619792306495/1125899906842624.
\]
For any such clock which attaches exactly in \(C^2\) to the true shoulder at the stated cut, every exact \(C^2\) isometric immersion extending that shoulder has a point where
\[
D|\kappa|>10.0358>10.
\]
Consequently it cannot have reach at least \(D/10\). This conclusion concerns the exact isometric class with the same true shoulder. It neither supplies a quantitative lower bound for a single \(10^{-6}\) Gram approximation nor proves that an unverified numerical shoulder-to-clock interface belongs to this coefficient box.

## Why the old circle remains forced

The [true-shoulder analysis](../results/R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md) gives \(9<\varrho<9.94\), original angular halfwidth \(.09\varrho\), and, before this early cut, \(q_-=\sqrt{p''/p}\le .46\), \(|p'|<.042\). With \(s_{\rm cut}\le .100501\), its consumed halfwidth divided by \(\varrho\) is at most
\[
\frac{.46(.100501)}{\sqrt{1-(9.94\cdot .042)^2}}
\le\frac{60063968178941211285}{1180591620717411303424}
<.051.
\]
The [mass-coordinate propagation theorem](../results/R938-a-mass-coordinate-carries-an-exact-circular-sector-of-any-C2-immersion-through-negative-curvature.md) therefore continues a nonempty exact circular sector into the new negative-curvature prefix while the total normalized consumption is below .09. On that sector the actual meridian principal curvature has magnitude
\[
n=\frac{p''}{\sqrt{\varrho^{-2}-p'^2}}\ge9p''.
\]

The program enclosures are elementary rational polynomial bounds. For \(x=r^2\),
\[
K=4\{q(q_x+xq_{xx})-xq_x^2\},\qquad
p'=2xq_x/q-1,\qquad p''=-Kr/q.
\]
Exact Bernstein bounds on each radial cell enclose the central polynomial and its curvature. The independent coefficient box is added to the bounds of \(q,q_x,q_{xx}\) and to the full nonlinear expression for \(K\). Each cell must certify \(q>0\), \(K<0\), and \(1-(9.94p')^2>0\). The upper increment of normalized consumption is
\[
\Delta(J/\varrho)\le
\frac{\Delta r}{q_{\min}}
\sqrt{\frac{-K_{\min}}{1-(9.94\,|p'|_{\max})^2}}.
\]
The square root and increments are rounded upward to rationals with denominator \(2^{72}\); their accumulated sum remains a rigorous upper bound.

## Returned strict witness

The 57 consecutive radial cells from the rim reach
\[
r\in[8135/8192,\;1017/1024].
\]
The full prefix gives
\[
J/\varrho\le
128594712863311626539/2361183241434822606848
<.054462<.09.
\]
Thus the available circle has not been consumed. On the witness cell the directed bounds, shown here rounded conservatively, are
\[
p''>.45238915149,\qquad
n>4.07150236347,\qquad
Dn>10.0358783754.
\]
The saved floating displays are .45238915149689446, 4.0715023634720495 and 10.035878375405519. All decisions used the rational bounds, whose complete fractions are in the returned interval object.

The central finite receiver differs from its stored shoulder \(p,p',p''\) by \((-4.2178023\,10^{-17},-9.2882382\,10^{-17},2.9071555\,10^{-15})\). These differences check the finite reconstruction only. A directed comparison of the smooth shoulder's scalar radius and the receiver-generation map is still needed to put that particular smooth joining clock in the above box. The proof does not require a Fourier tail bound for the shoulder's spatial second fundamental form.

## Actual work and returned records

The corrected source is blob `92347a8d65d8802ae03146113ebe7b714e8add6b`, published in `8049c2a6adf587d878c8b1e3f91b9920c548a039`. The configuration is blob `63f399e789080262f76df61a3578922b64c9e659`; trigger `2f41c9befa62327e2bfab591cccdd8ce3cdf7c0f`. The existing full-annulus entry remains `9a4e489af490b475580f320496812b3796ef8c7c`.

The preflight took 118,308,581 ns. The entry took 1,486,014,764 ns, included in the outer 1,871,442,658 ns. **Zero** new core-pose trials and **zero** new annulus fitting steps ran after this strict witness. No previous 4-by-562 screening, 50 mirror fits, shoulder PDE or polar fitting steps were repeated.

| Object | Bytes | SHA-256 |
| --- | ---: | --- |
| surviving-circular-sector-rational-intervals.json | 280683 | `05d95a01d56074d68ab562021c761a84074d4a4d2ed171579ffe3e3b132b7888` |
| summary.json | 7401 | `f8eebfda18aa52dae921590b658cd4fe38d23b0682d22f49663feeae2b2b0737` |

Artifact **15809106447** has 99,130 bytes and SHA-256 `05ab39c4b4acee1d73799f82bba4101533e0542a993d4e6ab437b3bc812656b9`.

The preceding attempt 47265451153/job144814822943 failed while converting an unrounded accumulated rational to text: Python's 4,300-digit limit was exceeded. Its 2,688,105,014 ns outer time includes 1,865,240,221 ns inside the entry; it is not zero scientific work. It returned no completed interval certificate and ran no new core or annulus fit. Its summary is 591 bytes / `9c068d8ace343e28646ea423dabae91dddbeb3b6bcc3826229515cc3801ce940`; artifact 15808039184 is 1,016 bytes / `2c19624216ff1c96cbd6bbea993b5f1169700f0d285a5b08ecd2c1d2ee27eb6b`. The correction bounds every increment upward on a common dyadic denominator instead of allowing irrelevant denominator growth.

The retained noncircular exact positive core remains valid. Continued construction changes the outer radial input or retains the original shoulder until its already proved circular-sector exhaustion. The prior early-cut position `979243e7` is not used for further unchanged-clock fitting.
