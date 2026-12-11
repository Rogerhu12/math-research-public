# The exact nine-parameter volume coefficient and the macroscopic labels of the two fitted physical spheres

**Status: proved for the signed endpoint volumes, initial diameters and four marked points.** For every original angular mode-two sphere below and every real $3\times3$ boost matrix $S$, the entire signed-volume change reduces to one constant matrix coefficient times a strictly positive meridian integral. This includes the two actual Gaussian-bump mothers and the full matrices used in the numerical angular fits of R1824. Each has strictly different signed endpoint volumes, with the second larger, and material change modulo the full Euclidean group exceeding $.2$ times its own initial diameter.

| Actual R1824 word | Strict lower bound on the full Euclidean material change | Strict upper bound on $D_0$ | Strict lower bound after division by $D_0$ |
|---|---:|---:|---:|
| 0 | .66294752982893 | 3.312801232989 | .20011690506130 |
| 2 | .66331266463009 | 3.315060515057 | .20009066549988 |

These are the two original fitted Gaussian-bump inputs with a $(1,3)$ entry approximately $.0004$. R1808 instead concerns the polynomial mother at $.004$ and a different exact finite matrix. The inequalities in this result were computed on the two fitted inputs themselves.

## A common linear change of the two ambient frames

Write the unboosted true positions as $X+Y$ and $X-Y$, where
$$
 X=(r\cos q,r\sin q,z),\qquad
 Y=(a\cos^3q,-a\sin^3q,b\cos2q),\qquad
 a=e r h,\quad z'=Lr^2 .
$$
Here $e=.332$, $r=1/G_0>0$, $h=\exp(-2\int_0^xP)>0$, $L>0$, and $b=e h(G'_0/G_0+P/2)/L$. The amplitude $e$ is included in both $a$ and $b$. The material sphere closes with $r\to0$ and $b$ bounded at each tip. The original mode-two construction has the same metric at its two endpoints. The identities below for the volume require just the stated positions, symmetries and pole behavior.

For a finite real matrix $S$ set
$$
 C=(I+SS^\top)^{1/2},\quad D=(I+S^\top S)^{1/2},\quad
 A=C+S,\quad A'=D+S^\top,\quad B=C-S,\quad B'=S^\top-D .
$$
The two physical maps are $F_+=AX+BY$ and $F_-=A'X+B'Y$. The positive square roots obey $CS=SD$ by the singular value decomposition. Consequently
$$
 A^\top A=A'^\top A',\qquad B^\top B=B'^\top B',\qquad
 A^\top B-A'^\top B'=2I.
$$
The least singular value of $A$ is positive: $A=C(I+C^{-1}S)$ and the singular values of $C^{-1}S$ are strictly less than one. Along the path $tS$ the determinant stays positive; likewise $\det A'>0$. Thus $R=A'A^{-1}$ is a proper rotation. Applying $R^\top$ to the entire second map gives a common outside factor $A$. Put
$$
 H=(A^\top A)^{-1},\qquad T=A^{-1}B,\qquad T'=A^{-1}R^\top B'.
$$
The third identity gives $T-T'=2H$, and $B^\top B=B'^\top B'$ gives $T^\top H^{-1}T=(T-2H)^\top H^{-1}(T-2H)$. Expansion gives $T+T^\top=2H$ and hence $T'=-T^\top$. We therefore compare $X+TY$ and $X-T^\top Y$ and multiply the signed difference by $\det A$.

## The surviving mixed-volume term

Take the orientation $dq\wedge dx$, initially outward at the east waist. With this choice the algebraic volume is $\mathcal V(F)=\int F_1\,dF_2\wedge dF_3$, equivalently one third of the scalar triple-product integral. It transforms by $\det A$ under a constant linear map $A$. On a closed parameter surface the trilinear integral $\int f\,dg\wedge dh$ of scalar functions is alternating, by integration by parts. This remains valid with the two poles treated in regular charts. Expansion in the entries of $T$ consequently gives
$$
 \mathcal V(X+TY)=v_0+L_1:T+L_2:\operatorname{cof}T+v_3\det T .
$$
Indeed the terms using one $Y$ coordinate are linear in $T$. With two $Y$ coordinates, alternation forms precisely the two-by-two minors. The cubic term is $\mathcal V(Y)\det T$.

Reflection in each of the three coordinate planes acts on both $X$ and $Y$ by the same diagonal sign matrix $J$. These three reflections are realized on the material sphere by $q\mapsto\pi-q$, $q\mapsto-q$, and $x\mapsto-x$, respectively. Each reverses its orientation, using the evenness of $r,h$ and oddness of $z,b$ in the last case. The ambient and material signs therefore cancel, and the polynomial is invariant under $T\mapsto JTJ$. Comparing the homogeneous terms gives diagonal matrices $L_1,L_2$; in the quadratic term one uses $\operatorname{cof}(JTJ)=J(\operatorname{cof}T)J$. The quarter turn of material angle takes $Y$ to minus its proper quarter rotation about the vertical axis. This time material orientation is preserved and the ambient map is improper, so $v_3=\mathcal V(Y)=0$. The diagonal of $\operatorname{cof}T$ equals that of $\operatorname{cof}(-T^\top)$ in three dimensions. The quadratic terms agree.

The first diagonal entry of $L_1$ is $\int Y_1\,dX_2\wedge dX_3=(3\pi/4)\int a r z'\,dx$, since $\int_0^{2\pi}\cos^4 q\,dq=3\pi/4$. The second entry is $\int X_1\,dY_2\wedge dX_3=-(3\pi/4)\int a r z'\,dx$. The third is $\int X_1\,dX_2\wedge dY_3=(\pi/2)\int (r^2b)'\,dx=0$ by the two pole limits. It follows that
$$
 \boxed{\displaystyle
 \mathcal V(F_+)-\mathcal V(F_-)
 =\frac{3\pi eL}{2}\,\det A\,(H_{11}-H_{22})
      \int_{-\infty}^{\infty}r(x)^4 h(x)\,dx.}
$$
The integral is finite by the exponential polar decay and strictly positive already on a waist neighborhood. At $S=s e_1e_1^\top$ the matrix coefficient is $-2s$. This recovers R1796, including its sign. At $S=b e_1e_3^\top$ it vanishes exactly; the full matrix matters for the fitted inputs.

For the two original final arrays let $A_i=Ae_i$. The coefficient equals
$$
 \frac{|A_2\times A_3|^2-|A_3\times A_1|^2}{\det A}.
$$
Enclose $C$ by the first four terms of the square-root series in $SS^\top$, counting the identity as the first term. If $\delta=\|S\|_F^2<1$, the remainder in operator norm is at most $\delta^4/(1-\delta)$. All stored matrix entries are taken as exact binary numbers. The two native enclosures of the coefficient are $-5.7086818422\,10^{-8}\pm5.65\,10^{-19}$ and $-5.670753440723\,10^{-8}\pm4.18\,10^{-21}$. Both are strictly negative. Whenever the two maps are embedded with their common outward orientation, the signed volumes are their geometric enclosed volumes. Different enclosed volumes then imply positive image discrepancy up to the full Euclidean group: a sequence with Hausdorff error tending to zero has bounded translations, hence a convergent subsequence of rigid motions taking one compact image onto the other.

## Directed material amplitude on the two actual initial spheres

At the equator $r=h=1$ and $z=b=0$. The two opposite pairs at $q=0,\pi$ and at $q=\pi/2,3\pi/2$ are exactly antipodal in each boosted map. For any orthogonal map and translation, the larger error on an antipodal pair is at least the absolute difference of the two vector lengths, by subtraction of the two errors and the triangle inequality. Taking the larger of these two lower bounds gives the marked column in the table. The same central inversion $(x,q)\mapsto(-x,q+\pi)$ holds on the entire surface, so the initial diameter is twice the maximum true norm.

The diameter producer restores each original material profile, including its original normalization parameters, two polynomial corrections and seven Gaussian-bump controls. In particular all six smooth exponential bumps change the compactified profile between the waist and both poles. It propagates the original system $G_0''=(P^2-P_x/2)G_0$, $z'=L/G_0^2$, $(\log h)'=-2P$ with fourth-order interval Taylor steps using both center coefficients and a full-cell derivative remainder. Each cell first bounds $G_0,G_0',z,\log h$ by the integral equation on the complete step and checks $G_0>0$. The exact mathematical $P_x$ is the $x$ derivative of the analytic profile. For these size estimates the producer also encloses the machine-polynomial coefficients used in its evaluation. The final Riccati trap $.56\le G'_0/G_0\le.58$ covers the entire tail from $|x|=16$ through both tips.

For the angular bound set $s_H=(S_{11}+S_{22})/2,\ s_Z=S_{33}$. With the identity as zeroth approximation to $C$, keep all of $\operatorname{diag}(s_H,s_H,s_Z)$ in front of the minus-end map. Its squared result is convex in $\cos2q$, by the nonnegative quadratic coefficient $\tfrac34(1-s_H)^2a^2+(1-s_Z)^2 b^2$. Thus its maximum is bounded using only the two extreme cosine values. The actual $(1,3)$ entry of $S$ times the opposite height contributes explicitly to the square and cross terms. The remaining horizontal anisotropy, other off-diagonal entries and $C-I$ are charged using their interval Frobenius norms times the maximum unboosted endpoint norm. That last norm itself has the same two-angle reduction. The producer covers 10240 closed meridian cells on $[0,5]$, 2560 on $[5,10]$, 1536 on $[10,16]$ and the complete limiting polar interval. These bounds give the table. The strict absolute margins above $.2D_0$ are greater than $.00038728323$ and $.00030056161$, respectively.

The measurements here concern the two ends. The two original position fits and the longitudinal retractions on those inputs still have visible intermediate metric error. The full temporal metric and global tube obligations concern those actual intermediate maps.
