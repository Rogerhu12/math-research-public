# R1556. A single logarithmic angular height cannot become radial at a positive radius

**Status: proved, only for the explicit height class below.** This is an obstruction to a genuine infinite-angular ansatz, not to general radial-metric disks or closed flexible surfaces.

Let $I\subset(0,\infty)$ be a connected interval, let $e:I\to(0,\infty)$ be $C^1$, and put
$$
g=e(r)\,dr^2+r^2\,dq^2,\qquad q\in\mathbb R/(2\pi\mathbb Z).
$$
Fix a nonzero constant $A$ and an integer $m\ge1$. Suppose a $C^2$ isometric immersion has vertical coordinate
$$
Z(r,q)=z(r)+A\log(1-b(r)\cos(mq)),
\qquad z,b\in C^2(I),\quad |b|<1.                 \tag{1}
$$
Then either $b$ is nowhere zero on $I$, or $b\equiv0$ on $I$. The conclusion also holds up to any finite positive endpoint where the functions have the stated regularity and $e$ remains positive.

In particular a nonradial disk of the form (1) cannot meet a constant-height planar collar, or even become angle-independent on a single regular material circle. It cannot supply the proposed flat-mouth disk by choosing a smooth compactly supported $b$. No angular truncation, analyticity assumption or bound on the radial derivatives of $b'/b$ is used. A changing logarithmic coefficient, several independent angular functions, a changing angular phase and general infinite spectra are outside this assertion.

## 1. A necessary equation without a planar-projection hypothesis

For any Euclidean isometric immersion, the height satisfies
$$
\det_g\operatorname{Hess}_g Z
   =K_g(1-|dZ|_g^2).
$$
Indeed $\operatorname{Hess}_gZ=N_z\,II$ and $1-|dZ|_g^2=N_z^2$. The identity remains necessary where $N_z=0$; no division by the vertical normal is made. Here $K_g=e'/(2re^2)$. Writing $t=e'/(2e)$, it reduces to
$$
P-tD=0,
\quad
P=Z_{rr}(Z_{qq}+rZ_r/e)-(Z_{rq}-Z_q/r)^2,
\quad
D=r+Z_rZ_{qq}-Z_q^2/r.                         \tag{2}
$$
Thus the proof does not require positive turning, a graphical projection or an elliptic branch.

Work first where $b\ne0$. Put
$$
M=m^2,\quad
x=\frac{rz'}A+\frac{rb'}b,\quad y=\frac{rb'}b,\quad
B=1-b^2,\quad R=\frac{r^2}{A^2},
$$
and denote three derivative combinations by
$$
X=rx'-x,\qquad L=-ry'+y+y^2,\qquad T=\frac{re'}{2e}.
$$
All these quantities exist with the assumed regularity. Substitute (1) into (2), set $c=\cos(mq)$ and $d=1-bc$, and multiply by $e d^4$. The constant term at $d=0$ cancels algebraically. After division by $eA^2/r^2$, the remaining coefficients of $d,d^2,d^3,d^4$ are respectively
$$
\begin{aligned}
&MBL-My^2+y^3/e-2MBy+TMBy,\\
&MBX-(M+y/e)L-xy^2/e+M(B+4y+y^2)-TM(Bx+y+B),\\
&-(M+y/e)X+xL/e-2M(1+y)+TM(x+2),\\
&xX/e+M-T(R+M).
\end{aligned}                                                   \tag{3}
$$
They all vanish: since $m\ge1$ and $b\ne0$, the variable $d$ ranges over a nondegenerate interval as $q$ runs around the circle. This uses the exact logarithm, whose angular series is infinite for nonzero $b$, rather than any retained finite set of its coefficients.

## 2. A polynomial bound on the logarithmic derivative

Multiplying (3) by $e$, consistency of the four linear equations for $(X,L,T)$ requires the determinant of their augmented matrix to vanish:
$$
\mathcal K=
\begin{pmatrix}
0&eMB&eMBy&eMy^2-y^3+2eMBy\\
eMB&-eM-y&-eM(Bx+y+B)&xy^2-eM(B+4y+y^2)\\
-eM-y&x&eM(x+2)&2eM(1+y)\\
x&0&-e(R+M)&-eM
\end{pmatrix},
\qquad \det\mathcal K=0.                         \tag{4}
$$
This is only a necessary determinant equation. No minor is divided out, so a lower-rank derivative system is included.

Write $x=y+\delta$, where $\delta=rz'/A$. The determinant is a polynomial in $y$ of degree at most five, with coefficients polynomial in $(\delta,B,R,e,M)$. The apparent degree-six terms cancel. The coefficient of degree five at $B=1$ is
$$
[y^5]\det\mathcal K\big|_{x=y+\delta,\;B=1}=eR.    \tag{5}
$$
For a short direct verification of (5), at $B=1$ replace row 2 by row 2 plus row 1, then row 3 by row 3 plus the new row 2, and row 4 by row 4 plus the new row 3. The resulting matrix is
$$
\begin{pmatrix}
0&eM&eMy&-y^3+eMy^2+2eMy\\
eM&-y&-eM(y+\delta+1)&\delta y^2-2eMy-eM\\
-y&\delta&eM&\delta y^2+eM\\
\delta&\delta&-eR&\delta y^2
\end{pmatrix}.
$$
Its degree-five contributions involving $\delta eM$ cancel, leaving $eR$. Direct expansion of (4) also gives the degree-five coefficient before specializing $B$:
$$
e\big[R-(1-B)M(Me+1)\big].                       \tag{6}
$$

Let $r_*>0$ be a zero of $b$. In a compact neighborhood of $r_*$, the quantities $\delta,e,R$ are bounded, $e$ and $R$ have positive lower bounds, and $B\to1$ as $r\to r_*$. Thus (6) stays bounded away from zero after shrinking the neighborhood. All other coefficients of the degree-at-most-five polynomial remain uniformly bounded there. The elementary polynomial root bound applied to (4) now gives a constant $C_0$ such that
$$
|y(r)|\le C_0\qquad\hbox{whenever }b(r)\ne0
$$
in that neighborhood. Since its radii are bounded away from zero,
$$
|b'(r)|\le C|b(r)|.                              \tag{7}
$$
Continuity extends (7) to the zeros of $b$: a zero is either approached by nonzero points or belongs to the interior of the zero set, where its derivative is already zero.

With $b(r_*)=0$, integration of (7) in either direction and Gronwall's elementary inequality imply that $b$ vanishes throughout a neighborhood of $r_*$. Its zero set in $I$ is therefore both open and closed. Connectedness proves the assertion. At a finite positive endpoint the same one-sided argument first gives an interior zero interval. At the polar point $r=0$, the coefficient $eR$ tends to zero, so this argument does not assert polar uniqueness. It is the positive-radius flat collar that is excluded.

## 3. Scope and the completed original symbolic budget

[R817](R817-finite-angular-spectrum-rigidity-and-tilt-transfer-bound.md) treats a fixed finite angular height spectrum. Formula (1) has an actual infinite spectrum and is outside that finite-degree hypothesis. The proof above excludes this one additional, much more constrained infinite-spectrum parameterization. It does not exclude the free infinite-angular Darboux problem, R1511's qualitative construction, a changed physical core, or a family with genuine frequency refinement.

The literal source is [logheight_exact_reduction.py](../scripts/logheight_exact_reduction.py), 4713 bytes, Git blob c9be0d98225af8120005d0d715caf498c576403a. Its original native run 48484513693, job 148939955548, was triggered by a36f7c1ee5b40eb876b792faed55a4bef13ac72e through .github/workflows/larger-6b811939-logheight-symbolic.yml. SymPy 1.14.0 verifies the exact denominator cancellation, all four displayed equations, the augmented determinant and every three-row minor. The original fixed tangency checks for m=1,2,3 also returned naturally. Their polynomial gcd being one is not a proof that the simultaneous multivariate zero set is empty and is not used above.

The complete original JSON is 27407 bytes, SHA-256 99ceb7e0c872449783af24ce23f08482b59659d5070cd311f81c6c7b3d535289. The source, every exact expression and complete return are in artifact 16372525422, ZIP SHA-256 32980e089336d2d0e9269759d717e5e3e2a53869c3641959ca4ff481a6f9227c. The original calculation took 2.34169032 seconds; it was not rerun for this proof. Its actual pull read a36f7c1ee5b40eb876b792faed55a4bef13ac72e at 2026-12-10 06:05:24 UTC, with all three governing README differences empty.

The root terminal failed during preparation with a disconnected exec server and a 45-second recovery timeout. The literal source and workflow were preserved as small UTF-8 commits while it was unavailable. The terminal recovered for a fresh partial clone/pull at 43bb4cd0ea50b2002837e688ef7e3da5809b6577, 2026-12-10 06:13:05.167270 UTC; all three governing README blobs were unchanged. It disconnected again before the publication process could start. The authorized native ordinary-git publisher records its next actual pull below and in HANDOFF. No numerical arrays or reproducible output files are stored in Git. This result is an intermediate obstruction; the complete closed common-metric movie remains open.

Publication rule read: 2026-12-10 06:20:55 UTC at 61e557bb23a5f8708876f91d7a55ea2f83ea6928, native 48486501814. Every non-fast-forward refusal is followed immediately by pull--rebase, the three-rule comparison and an ordinary push retry.
