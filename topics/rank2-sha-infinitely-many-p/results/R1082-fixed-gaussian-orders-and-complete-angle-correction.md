# Removing the lower 137-level section and retaining the split Gaussian angles

**会话核验：2026-11-30。** 接续 [原完整 Rankin 读者](R1082-complete-rankin-reader-and-quadratic-correction.md) 与 [真实高 toric 相位](R1082-actual-high-toric-directions-and-phases.md)。所有 137 低层项只在原 f-new 投影之后删除；同一个有限 L 标记上的 Gaussian 两端及内角全部保留。

Use the notation and normalizations of the two Rankin pairings, including $q\partial_q=D$, $f$ of weight $p+3$ and its actual level $M$. Here $a=v_2(M)=6$: the $2$-part of $E_{274}$ is that of $E_2$, because $137$ is a square over $\mathbf Q_2$. The curve $y^2=x^3-4x$ has conductor $64$. Alternatively use the Gaussian character of $E_1$ times the quadratic character of $\sqrt2$: its inertia character on $\mathbf Z_2[i]^\times$ has conductor $(1+i)^4$. The norm of a unit in $1+(1+i)^4\mathbf Z_2[i]=1+4\mathbf Z_2[i]$ is $1\bmod8$; at $1+(1+i)^3=-1+2i$ the norm is $5\bmod8$ and the primary-unit character is already trivial there. The different exponent of $\mathbf Q_2(i)/\mathbf Q_2$ is $2$, giving $6$. Raising the odd Gaussian character to exponent $p+2\equiv1\bmod4$ preserves its finite inertia. Write $t=8\cdot137^2$.

**The exact selected local degree.** The cusp-at-infinity formula gives $H_L=(V_t-V_{t/137}/137)G_L/((1-1/137)G_L(0))$ and $H_I=(V_{2t}-V_{2t/137}/137)G_I/((1-1/137)G_I(0))$. In both of the original pairings the second terms of the displayed numerators are modular at a level dividing $M/137$, including after taking the Rankin--Cohen bracket. Their Petersson products with the newform $f$ are exactly zero. Thus projection onto $f$ replaces $H_L,H_I$ by the single old translates $G_L(tz),G_I(2tz)$ with the displayed nonzero rational scalars. The earlier calculation for the whole $H_K$ remains a calculation of the whole bracket, and the removal here is made only after the true $137^2$-new projection.

Let $\vartheta(z)=\sum_{x\in\mathbf Z}q^{x^2}$. Then $2G_L(z)=\vartheta(z)\vartheta(2z)$ and $4G_I(z)=\vartheta(z)^2$. These factors have no zeros in the upper half-plane by the Jacobi triple product. The selected left test, before multiplication by its fixed scalar, has an exact formula as a single weighted four-square series:
$$
 [A_L,G_L(tz)/G_L(0)]_1
 =\frac12\sum_{a,b\in\mathbf Z[\sqrt{-2}]}
   a^{p-1}\{p tN b-N a\}\,q^{Na+tNb}.                         \tag{5}
$$
The term with $a=0$ is zero. This follows by differentiating the two positive binary sums, including $b=0$. Equivalently this bracket is $-H^{p+1}D(A_L/H^p)$ with $H=G_L(tz)/G_L(0)$, a fixed modular unit on the open curve in its weight-one trivialization.

Let $i^2=j^2=-1$, $u=j+ij$, so $u^2=-2$ and $iu=-ui$. Set $\delta=274u$. Formula (5) uses the actual order $\mathbf Z[u]\oplus \mathbf Z[u]\delta i$ of the Hamilton algebra; multiplication is closed since $(\delta i)^2=-t$ and conjugation by $\delta i$ induces the nontrivial involution on $\mathbf Z[u]$. Writing $a=x+u y$, $b=z+u w$ gives
$$
          a+b\delta i=A+u B,\qquad A=x-548iw,\quad B=y+274iz .
$$
Thus the two new coordinates range independently over the orders of conductors $548$ and $274$ in $\mathbf Z[i]$, with $Na+tNb=N A+2N B$. Both coefficient lattices and all multiplicities are retained. The degree-zero weights on the left are equivalently the product of the two Gaussian binary theta sums with these conductors, the second evaluated at $2z$. The ones on the right are the square of the conductor-$548$ theta sum, up to their fixed constants. For the standard two-dimensional unitary realization $g=\bigl(\begin{smallmatrix}a&-b'\,\\ \bar b'&\bar a\end{smallmatrix}\bigr)$ with $Nb'=tNb$, the $X^pY$ diagonal matrix coefficient of $\operatorname{Sym}^{p+1}(g)$ is $a^{p-1}(Na-p tNb)$. The choices of conjugates in the off-diagonals do not affect this formula. Thus (5) uses the negative of that matrix coefficient before any analytic spectral expansion.

**The constant in the quadratic correction.** Let $B=A_L-(E_1+E_2)/2$ now denote the level-eight modular form of the preceding Rankin proof (distinct from the coordinate $B$ in (5)). Set $e=((\gamma^{p-1}-1)/p)\bmod p$ as there. In the whole level-eight space,
$$
                          \overline{B/p}=e\,\overline{G_L}^{\,p}.        \tag{6}
$$
The explicit prime-to-$p$ and $p^j$ coefficient formulas give equality at every positive index: the coefficient of $G_L^p$ at $p^j n$ is $j r_L(n)$ for $p\nmid n$, $j\ge1$. A discrepancy would have pure constant expansion in weight $p$. On an irreducible ordinary Igusa curve of tame level at least three (extend by fixed prime-to-$p$ auxiliary level if needed), division by the tautological differential to the $p$th power gives a function with constant expansion at the chosen cusp, hence a constant function. Its $\mathbf F_p^\times$-character has exponent $p$, which is nontrivial. Therefore the constant is zero. Equivalently this is the usual weight congruence modulo $p-1$ for identical nonzero expansions of tame-level forms. In particular $-L(1-p,\chi_L)/(4p)\equiv e/2\bmod p$ and for any lift $\tilde e\in\mathbf Z_p$ the form
$$
      B_2=(B-p\tilde eG_L^p)/p^2
$$
is an integral weight-$p$ form. The bracket identity
$$
     [B,H]_1/p^2=\tilde eG_L^{p-1}[G_L,H]_1+[B_2,H]_1
$$
is integral before reduction. Cartier of the previously obtained whole quadratic term divided by $H$, with the logarithmic differential $dq/q$, is $e[G_L,H]_1/H$. This includes the constant and every $p$-multiple.

**Two finite normalizers in the same marked functional.** In the archimedean $L$ frame put $Z=X+iY,\ \bar Z=X-iY,\ m=p+1$, and write
$$
            C_j=\Phi_L(Z^{m-j}\bar Z^j).
$$
Keep the two-sided marked local vector used to obtain the single extremum $\Phi_L(X^pY)$, including the middle-shell translate at the split prime $137$. In the untwisted convention the rational element $i$ acts as $+1$ on the finite functional. At $2$ this was the previously proved normalizer sign, at $137$ it is the middle-shell Weyl sign and at other primes it preserves the sphere. Since $iZ=-iZ$ and $i\bar Z=i\bar Z$, we have $C_j=0$ for $j$ odd. There is a second relation from $u$ itself. It is a unit of the local split torus at $137$, integral invertible at every odd good prime, and is the uniformizer of $L_2$. On the genuine finite toric test its value at $2$ is $-1$ for either of the archimedean matching characters, since $(u/\bar u)^{\pm(p-1)/2}=-1$. The untwisted high matrix acts by $u Z=u\bar Z,\ u\bar Z=u Z$, with normalized degree-$m$ factor $u^m/2^{m/2}=1$. It follows that
$$
                            C_{m-j}=-C_j.
$$
These identities apply on the same finite vector; the determinant character must be removed everywhere before using these stated signs.

Since $X=(Z+\bar Z)/2,\ Y=(Z-\bar Z)/(2i)$, the exact formula is
$$
        2^m i\,\Phi_L(X^pY)
         =2C_0+\sum_{\substack{2\le j\le p-1\\j\ {\rm even}}}
               \left(\binom pj-\binom p{j-1}\right) C_j .              \tag{7}
$$
All $C_j$ belong to the same good integral dual polynomial lattice after using the primitive marked high generator. Every interior coefficient in (7) is a multiple of $p$, with quotient $(-1)^{j-1}(1/j+1/(j-1))\bmod p$. The previous comparison and vanishing of the original scalar $L$-period show $\Phi_L(X^pY)\in p\mathcal O$. Hence the *single* highest Gaussian coefficient $C_0$ on this precise $L$-marked finite vector is itself in $p\mathcal O$. This does not assert it vanishes after division by $p$. Equation (7) specifies that divided endpoint and all of the integral interior coefficients required for the original first carry. The ring-class orders in (5) describe entire theta sums; they supply no individual nonvanishing of this prescribed expression.