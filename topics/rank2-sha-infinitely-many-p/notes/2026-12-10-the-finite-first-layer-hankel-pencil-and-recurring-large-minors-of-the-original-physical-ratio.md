# The finite first-layer Hankel pencil and recurring large minors of the original physical ratio

Let $\mathcal F$ be the actual bounded ratio for the two degree-ninety sections of $E_{225}/E_{5625}$ on the integer subgrid for a good prime $p>3$. Write $\mu$ for its Amice measure on $\mathbf Z_p$, $\lambda$ for the exponential parameter with $v_p(\lambda)=\tau=1+v_pL$, and $e_m=v_{\mathfrak p}J_m(L)$. We retain the fixed coefficient marking outside the exceptional set. Suppose that the whole usual primary group is infinite and that $\delta=\operatorname{ord}_T\bar{\mathcal F}(T)<p-1$ is finite. In particular $\delta\ge2$. Put
$$
 m_j=\overline{\mu(j+p\mathbf Z_p)},\qquad
 M_s=\sum_{j\in\mathbf F_p}m_j j^s\quad (s\ge1),\qquad M_0=\sum_j m_j.
$$
These are moments of the physical quotient, with residue values in the marked coefficient field. The reduction of $\mathcal F$ modulo $T^p$ is $\sum_jm_j(1+T)^j$, since $(1+T)^p=1\bmod T^p$ in the residue field. Triangular change from binomial to power moments gives $M_s=0$ for $0\le s<\delta$ and $M_\delta\ne0$.

For every positive $a$ with $2a<p$ define the $a$-square polynomial matrix over the residue field
$$
       K_a(Z)_{ij}=\frac{M_{i+j+2}-Z M_{i+j+1}}{i+j+1},
                 \qquad 0\le i,j<a.                                  \tag{1}
$$
If $\det K_a(Z)\ne0$ then, at every sufficiently large integer $H$, the original grid has sizes
$$
       m_H=a p^H+O_{p,a}(1),\qquad
       e_{m_H}\le \tau m_H^2+O_{p,L,a}(m_H\log(2m_H)).                \tag{2}
$$
When $r=p-\chi_K(p)$ divides $L$, the leading coefficient $\tau$ in (2) is also the lower limit at these sizes. This implication makes no assumption on a single largest angular coefficient.

There are two unconditional choices within the stated first-layer hypothesis:
$$
                             a=\delta-1,\qquad a=\delta.              \tag{3}
$$
For these choices we allow $2a\ge p$ using the divided entries described below. In particular the two scales occur on the physical inert branch whenever the [primitive theta quotient estimate, (7)](../results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md) applies. There the nonzero first primitive value on the admitted rays gives, for fixed sufficiently small $\eta>0$ and all sufficiently large primes, $\delta\le(5/8+\eta)(p-1)<p-1$. The reference in that height estimate is $B$, with $D_B(0)$ a unit. On the physical row $D_V$ is also a unit; passing from $D_U/D_B$ to $D_U/D_V$ multiplies by $D_B/D_V$, and the fixed target normalization is a unit outside the fixed exceptional set. This preserves the residual order $\delta$. It does not identify the remaining coefficients of the two ratios.

## The exact residues on a block of repeated sizes

Use the [double-primitive functional and coordinate](2026-12-10-smith-invariants-and-a-sharp-lower-limit-from-the-first-cyclotomic-layer-of-the-original-hankel-ratio.md)
$$
 \nu(P)=\int I^2P(t)\,d\mu(t),\qquad
 y(t)=\frac{\exp(\lambda t)-1}{\lambda},\qquad c_n=\nu(y^n).
$$
The two lower moments of $\mu$ vanish. Write $H_\ell=\sum_{j=1}^\ell j^{-1}$ and $H_0=0$. With the primitive based at zero the inverse $t(v)=\log(1+\lambda v)/\lambda$ gives
$$
   c_n=\sum_{\ell\ge0}\frac{(-\lambda)^\ell}{n+\ell+1}
          \int(t+H_\ell/\lambda)y(t)^{n+\ell+1}\,d\mu(t).            \tag{4}
$$
Indeed $dt/dv=(1+\lambda v)^{-1}$ and the coefficient of $v^\ell$ in $t(v)/(1+\lambda v)$ is $(-1)^{\ell-1}\lambda^{\ell-1}H_\ell$. This is the one-disk specialization of [the common-size moment expansion, (3)](2026-12-10-a-logarithmic-average-in-the-common-matrix-size-for-the-original-hankel-numerator-ideals.md).

Put $q=p^H$. For $0\le n\le2aq-2$, first suppose $2a<p$. For large $H$ the entries $q c_n$ are integral. Modulo the maximal ideal the only surviving positions are
$$
  n=uq-1:\ \frac{M_{u+1}}u,\qquad
  n=uq-2:\ -\frac{M_u}u,\qquad 1\le u\le 2a .                       \tag{5}
$$
To see the uniformity in $n,\ell$, the numerator coefficient of the $\ell$-th integral has valuation at least $\min(\ell\tau,(\ell-1)\tau-\lfloor\log_p\ell\rfloor)$ for $\ell\ge1$. For $\ell\le q$ the valuation of $n+\ell+1$ is at most $H+1$ for this entire range (and for $a<p$ below). Thus, after multiplying by $q$, all sufficiently large fixed $\ell$ up to $q$ vanish in the residue field. For $\ell>q$ the denominator valuation is at most $\log_p((2a+2)\ell)$ and the exponential coefficient decay again discards the whole tail. For the finitely many remaining $\ell$, when $q\nmid n+\ell+1$ there is a positive extra power from $q/(n+\ell+1)$. Otherwise the exponent is $uq$ and $y(t)^{uq}$ converges uniformly to the Teichmüller $u$-th power on units and to zero off them. For $\ell=0$ its reduced integral with the prefactor $t$ is $M_{u+1}$; for $\ell=1$ the reduced integrand is the negative of this unit power, with sum $-M_u$. All larger $\ell$ vanish. This proves (5), with (5) understood only at indices in range.

For $a<p$ and $2a\ge p$ there is just one additional multiplier with positive valuation among $1\le u\le2a$, namely $u=p$. If $\delta\ge3$, retain in that case the two actual coefficient limits
$$
        \overline{p^{-1}\!\int t\,\omega(\bar t)\,d\mu(t)},\qquad
        \overline{p^{-1}\!\int(-\lambda t-1)\omega(\bar t)\,d\mu(t)}
                                                                         \tag{6}
$$
in place of the two fractions in (5), with $\omega(0)=0$. The numerators are divisible by $p$ because $M_1=M_2=0$ (the good coefficient ring is unramified). At $\ell=2$, after division by $p$, the potentially marginal term is proportional to $\lambda H_2\int\omega(\bar t)\,d\mu/p$, whose reduction is zero because $M_1=0$. For $\ell\ge3$ the bound $(\ell-1)\tau-\lfloor\log_p\ell\rfloor\ge2$ suffices for fixed $\ell$. The uniform tail argument above is unchanged. Uniform convergence at these finitely many fixed $u,\ell$ can be taken modulo $p^2$ before dividing. Thus the whole matrix still has precisely two diagonals per block, with the divided values (6) in the exceptional positions. No equality of divided moments of two different reference quotients is needed.

## Rank after reordering the residue classes

Consider the $aq$-square matrix $(q c_{i+j})$. Order the rows by residue $s$ first, writing $i=Iq+s$ with $0\le I<a$. Order the columns by $t$ first in $j=Jq+q-1-t$, $0\le J<a$. For the closest residue blocks one has
$$
               i+j=(I+J+1)q-1+s-t .
$$
For $s=t$ the block is the constant term $K_0$ of (1); for $t=s+1$ the block is the linear coefficient $K_1$. In the extended range use (6) for the corresponding entries of $K_0,K_1$ when $I+J+1=p$. There is only one wraparound corner, at $s=q-1,t=0$, with multiplier $I+J+2$. It affects at most $a$ rows. Discarding this perturbation leaves the block-triangular Toeplitz matrix of $K_0+ZK_1$ on the truncated polynomial module $(k[Z]/Z^q)^a$, up to reversing the ordering (or taking transposes). Here $k$ is the residue field. Consequently the true residual rank is
$$
             q\,\operatorname{rank}_{k(Z)}(K_0+ZK_1)+O_a(1).          \tag{7}
$$
In fact the polynomial Smith factors are fixed while $q$ grows. Each nonzero factor contributes $q-O_a(1)$ upon reduction modulo $Z^q$, by its finite order at zero; the degrees of their product are at most $a$. Unimodular matrix changes remain invertible, and the wraparound has rank at most $a$.

If the rank over $k(Z)$ is $a$, pick a nonzero residual minor of size $m=aq-O_a(1)$. Its row and column lists inside $0,\ldots,aq-1$ each omit only $O_a(1)$ indices. For the same minor of $(c_{i+j})$, its valuation is $-Hm$. The two triangular differences on the true integer grid produce entries $\lambda^{i+j+2}c_{i+j}$. These are integral combinations on a finite rectangle of the original analytic grid and have the indicated minor of valuation
$$
   \tau\left(2m+\sum_{\text{selected rows}} i+
                     \sum_{\text{selected columns}} j\right)-Hm
                         =\tau m^2+O_{p,L,a}(m\log(2m)).
$$
Cauchy–Binet bounds the analytic determinantal minimum from above by this quantity. The same upper bound holds for the original tail by shifting the integer arguments to infinity, including the vanishing split inner-ball error in the [native comparison](2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md). This proves (2).

Finally in the constant matrix for $a=\delta-1$ all entries with $i+j<\delta-2$ are zero, and the anti-diagonal $i+j=\delta-2$ is constantly $M_\delta/(\delta-1)\ne0$. Thus the constant determinant of the pencil is nonzero. In the linear coefficient matrix for $a=\delta$ it is the anti-diagonal $i+j=\delta-1$ with entry $-M_\delta/\delta$ which gives a nonzero determinant. This is the top coefficient of the pencil determinant up to the indicated sign. The exceptional entries (6), when present, lie strictly beyond each of these anti-diagonals. If $\delta=2$ the two choices never require the extension for $p>3$. This proves (3).

For $a<\delta-1$ even the first row of (1) vanishes. For example the bounded Amice transform $T^\delta$ has residual order $\delta$, is nonzero at the first primitive character, and has a zero of order at least two at the origin whenever $2\le\delta<p-1$. Taking $\delta$ near $p/2$ meets the stated numerical residual-order bound while exhibiting this entire initial range of singular pencils. Thus that bound, and the rank obtained merely from the first surviving anti-diagonal, do not prove that the good values of $a$ fill most of a multiplicative $p$-interval. The deeper digits of the actual physical matrix or other independent minors can carry information lost in (5).
