# The actual split Heegner polynomial and its mixed Bockstein lift

**已证明（原 bad-prime 假设下）。** 在同一真实分裂环类圆上，先在整点格作逐项除法，得到含前三个原导数及一个被 $p^b$ 乘过的三次项的全域类。它给同一系数列的四条 Bockstein 关系。下述为原未发表依赖的重新撰写全文。

Use $E=389{\rm a}1$, $K=\mathbf Q(\sqrt{-7})$, the bad ordinary full-image prime and the original two marked blocks. Set $q=p^b$, $b\ge1$, $p>5$. Use [the integral division of the entire original split derivative](R1084-integral-division-of-the-entire-rank-two-split-frobenius-class.md), with the original old coefficient labels $G$, ring fields $L=K[R]$, $C=K[r]$, and the old negative-sign integrals $P$ and $P'$ on $P_R$ and $P_{Rr}$. The rational split prime $r$ splits completely in $L$. Keep the Frobenius lifts and inverse conjugate tame orientations of [the second derivative on this same circle](R1084-second-heegner-derivative-on-the-same-split-ring-circle.md). Smaller old label quotients are taken only by genuine corestriction.

Write $h=r-1$ and let $\tau$ generate its physical circle. Require $q^4\mid h$: lift $1+qJ$ modulo $q^2$, $\operatorname{tr}J=0$ and $\det J$ a unit, to a determinant-one matrix through the extra finite depth. Smoothness of $\mathrm{SL}_2$ and the same finite Kummer and ratio-radical prescription give this refinement. Choose old depths to pay covariance and label wraps through $q^4$, including the old quotient orders. For the arithmetic Frobenius matrix $F$ put $d=(a_r-2)/q^2$. Since $\det(F-1)=1-a_r+r$, we get $d\equiv-\det J\bmod q$, a unit. Both horizontal old labels are trivial, so $N_rP'=(a_r-2)P$ on the full array. Write $D_i=\sum_{j<h}\binom ji\tau^j$, $0\le j<h$ in the sum.

## Actual division before passing to coefficients

Work first in $M_{LC}[G][X]/X^4$, where $M_{LC}=E(LC)\otimes\mathbf Z_p$. For $U_X=1+qX$ the complete point polynomial is
$$
 \mathcal Q(X)=q^{-2}\sum_{j<h}U_X^j\tau^jP'
       =dP+XT+X^2D_2P'+qX^3D_3P'.                          \tag{1}
$$
Here $T=D_1P'/q$ exists integrally coefficientwise: reduction of the entire high derivative is globally zero, its restriction is the Kummer of $D_1P'$, and $E(LC)[p]=0$. The quadratic term is retained without division inside a residual group. For finite representatives of the old point tensors keep the numerator modulo $q^4$ and reduce the quotient modulo $q^2$. An error in $q^4$ changes (1) only by $q^2$.

Before division the new-generator identity is
$$\tau\sum_{j<h}U_X^j\tau^jP'
 =U_X^{-1}\left(\sum_{j<h}U_X^j\tau^jP'+(U_X^h-1)P'\right).$$
All nonconstant coefficients of $U_X^h-1$ through degree three are divisible by $q^4$ since $2,3$ are units. Thus $\tau\mathcal Q=U_X^{-1}\mathcal Q\bmod q^2$. At an old circle of size $h_0$ and label $S$ retain $[i+1]_S=1+S[i]_S$ and $[h_0]_S=(h_0/\operatorname{ord}S)N_{\langle S\rangle}$. The omitted face is the genuine $a_\ell$ times its lower-conductor array and the wrap is the displayed multiple of the complete orbit. Both vanish through $q^4$ by choice of old depths. The old inert prime has trivial new Artin, being generated there by a rational integer. The sum in (1) commutes with the two errors. Old covariance therefore remains valid after division through $q^2$.

Let $\chi:G_K\to\mathbf Z/q$ be the actual new exponent, $\chi(\tau)=1$. On $S=(\mathbf Z/q^2)[G][X]/X^4$ twist the old label action by $g\mapsto U_X^{\chi(g)}$; this is well defined since $U_X^q=1\bmod q^2$. The elliptic action is unchanged. The finite Kummer of (1) is invariant on $LC$ under this full twisted action. Inflation-restriction gives its unique global class $\mathcal Z$: there are no invariant elliptic $p$-torsion coefficients over $LC$, including after the finite free label extension. This is an actual descent over the original two-conductor fields.

## The four simultaneous connecting relations

The reduction of $\mathcal Z$ modulo $q$ is $d w+X\xi+X^2\eta+0X^3$: after restriction these are the Kummers of $dP,T,D_2P'$, respectively; uniqueness gives the specified old class, full divided first derivative and full second derivative. Their finite and singular coordinates at the chosen split place are exactly $(P_\lambda,0),(U_r,JP_\lambda),(0,J^{-1}U_r)$ before the scalar $d$ in the first slot. At the conjugate place transport the points, invert labels and use the extra sign on tame inertia.

Let $\beta$ be the connecting map in the untwisted sequence given by multiplication by $q$ and reduction from $q^2$ to $q$ on the same elliptic lattice and old labels. For the differential $dz(g,h)=gz(h)-z(gh)+z(g)$ the twist contributes $X\chi\cup$ to the connecting map. The obstruction vanishes by (1), giving the four coefficient equalities
$$
 \beta(dw)=0,\quad \beta(\xi)+\chi\cup(dw)=0,\quad
 \beta(\eta)+\chi\cup\xi=0,\quad \chi\cup\eta=0.               \tag{2}
$$
The actual term $qX^3 D_3P'$ contributes to the last null-homotopy; an untwisted third derivative is not required.

For character comparisons specialize the **original finite sum** at $X=t\in\mathbf Z_p$. Terms of degree at least four have a factor $q^2$ after (1)'s division, so they do not affect the quotient at the stated precision. This avoids evaluating a truncated abstract polynomial algebra at a nonnilpotent $t$. Alternatively prescribe the character by $(1+q)^t$, first using that actual weight in the numerator. Its parameter $((1+q)^t-1)/q$ is $t\bmod q$. On the true specialized point eigenspace the corresponding group generator minus one acts by $(1+q)^{-t}-1$ in the inverse-label convention or $(1+q)^t-1$ for direct labels. Dividing **that integer scalar** by $q$ gives $-t$ for inverse labels and $+t$ for direct labels. The residual specialized point is $dw+t\xi+t^2\eta$. Thus the first character difference of a sum with coefficients $c_t$ has $\xi$ coefficient $\pm\sum c_t t^2$ after the restriction on which these actual eigenspaces are compared. It is the scalar computation on that restriction; no uniqueness of division of a general class downstairs or injection on WC restrictions is used. The relations provide no separate proof of usual capitulation.
