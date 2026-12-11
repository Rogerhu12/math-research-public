# R2085 A moving partition for the early turns of a thinner belt

The two ends can use different departure bends on **nonoverlapping material intervals**, with a larger flat centre slab in the core. Here are the equations and the finite searches. The polar matching and the eight-label formula are those of R2077. The numerical checks alone imply neither a tube nor an isometric motion of the intervening faces.

## Extending the central slab

Use
$$
 h=\sqrt{1-q^2},\quad u=\arccos(-q^2)/(2\sqrt{1+q^2}),\quad U=d/2-u,\quad
 P=\arccos q,\quad\psi=\pi-P,
$$
$$
 C=h(w+qu),\quad C_s=h(w-qu),\quad
 A=U+qC/h,\quad B=U-qC/h,\quad Y=U-q C_s/h .
$$
The lower height $C_s$ of the short upper arm's first interior centre can be **negative**. Run its line straight for length a so that
$$
 Z=Y-qa,\qquad W=C_s+ha\ge C .
$$
The full rectangle $|x|\le U+qz/h,\ |y|\le U-qz/h$ then extends through $|z|\le C$. At the positive end of this range continue the x wall with slope $-\cot\beta$. The y wall stays on the same line up to W. The reverse bend carries its centre on a radius-two arc through
$$
       (Z+2(h-\sin t),W+2(q-\cos t)),\qquad P\le t\le r,
$$
ending at $(M,V)$. Continue with slope $-\cot j$. Let H be the top height of these interior centres, so the pole height is $1+H$.

Take $Q=.882,\ d=6.73,\ w=.114$. At $q=Q$ use $\beta=.824,\ j=r=2.418,\ a=a_*=1.835$. Determine $m_*,L$ by R2077. For $0\le q\le Q$ take
$$
 m=.4+(m_*-.4)(q/Q)^2,\quad b=L-\psi-m,\quad
 \cos\beta=(A-m)/b,\quad H=C+b\sin\beta .
$$
Let
$$
 \Delta=C_s+(L-P-Y)\cot(P/2)-H,\qquad
 a=a_* \min(1,\max(0,1-\Delta/\Delta(0))).
$$
In the short arm run straight a, bend from P up to r, come down to j, run straight e and bend down to zero followed by plateau n. At most one of the first two angle changes is nonzero. Write
$$
 T=L-a+P-2r,\quad G=T-M,\quad J=H-V .
$$
The common height and length equations are
$$
 \tan(j/2)=G/J,\quad e=(J^2+G^2)/(2G),\quad n=T-e.
$$
When $\Delta\le0$ take $r=P$. Otherwise take $r=j$ by solving $V+G\cot(r/2)=H$. At P the residual is exactly $\Delta$, independent of a, and its derivative in r is $-G/(1-\cos r)$, strictly negative while G stays positive.

## Endpoint data

Use Python 3.11, NumPy 2.2.6 and SciPy 1.15.3 with the R1839 loader and [these three sources](../notes/r2085-147.json). Run braid.py and slab.py separately in that directory. In runs 48819543527 and 48819922470, jobs 150104336914 and 150105701842, the first candidate in each search reached the belt placement check but failed it before any result row was saved. The helper had the diagonal position error stated in R2077. The corrected run 48820796378, job 150108751894, reconstructed those lost first rows and finished all nine unused searches. Results follow with SHA-256 for untracked data.

* braid.json, `68f9d47c604088e9ce421e20630499cf4eff3488771311c6d1d9d62c02d9f991`. With $C_s>0$, divide the long initial turn and short reversal each into two parts, alternating who bends and who goes straight over four intervals. Solve for the two straight lengths before the last two positive bends. The six differential evolutions, seeds 2081 through 2086, populations 280, ran 200 generations each. All six had positive design margins. The last had sampled marker $2.02643$, approximate $d=4.55548,\ q=.70613,\ w=.63436$. At resolutions 32 and 82 the largest sampled distance of two inward centres plus two was below 9.973 for all six.
* slab.json, `ee37a851b2cf8fbbc86d925cfa0a21d25c12a1ebd196af6fe994a36335c26fb9`. Use the single stagger of R2077 with $W>C$ and allow negative $C_s$. The enclosure for the diameter includes all four upper rectangles at heights $C,W,V,H$ and their lower copies. Five differential evolutions, seeds 2078 through 2082, populations 252, ran 190 generations each. All five scored above 2.094 on the marked test and below 7.907 on that enclosure before adding two. At resolutions 42 and 96 the sampled centre diameter plus two stayed below 9.879.

At both resolutions all eleven poses gave sampled minimum distances of the two unit tangent-ball centres to the surface samples above $.9999999$. Among sampled pairs closer than twice the test radius, the largest excess of the other chord above the short-chord intrinsic bound was below $10^{-12}$. The test radius used one tenth the sampled centre diameter plus .2, capped at one. These samples are only on the arms and belt.

## The full inclination scan

Run [stagger.py](../notes/r2085-148.json) with the same Python and NumPy. Run 48821890144, job 150112678789, returned stagger.json with SHA-256 `f3bc1c30f7f47e4619641908adbdb5e0c3fc96a9cbb7c5fe31f0bf28a40bab4a`. It used eight triples of initial m, exponent on $q/Q$, and exponent on the nonnegative part of $\Delta/\Delta(0)$, at 20001 uniformly spaced inclinations each. The sixth triple $(.4,1,1.5)$ had a short-arm positive bend extending .00481 into the designated reverse window. The other seven had positive sampled separation at all strictly negative residuals. For the specified first triple, the minimum long initial bend clearance $a_*-\psi+\beta$ exceeded .0081, the minimum $H-V$ exceeded .0635, and the last short turn began at least .096 beyond the terminal reversal end. The narrowest y section during any reverse exceeded .383. In this computation a literal 100 in a conditional minimum denotes an inactive test.

Even if these figures are confirmed between samples, leaving a cylindrical approach to the first spherical corner would violate R2081. At the initial endpoint this gives $p>1.82,\ B<1.63$ with both adjacent sides straight at the exchange, whereas the pole distance above 9.7 requires $\rho>.97$. The high corner needs a genuine change of shape.
