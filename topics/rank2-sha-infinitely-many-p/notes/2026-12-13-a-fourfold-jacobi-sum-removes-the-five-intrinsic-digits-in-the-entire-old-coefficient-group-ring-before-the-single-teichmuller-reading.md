# A fourfold Jacobi sum removes the five intrinsic digits in the entire old coefficient group ring before the single Teichmüller reading

Use the original curve, fixed old field $F$, translates $V$, simple-pole dual function $J$, and genuine first-layer integer from the [cubic-jet and trace formula](2026-12-13-one-logarithmic-height-integer-over-a-fixed-old-field-tests-the-original-four-digits-by-first-layer-tame-jets-and-a-single-trace.md). Put $e=p-1$, $D_p=\mathbf F_p^\times$ and work over the marked ordinary $\pi\mid p$. There is an actual table $\mathbf N\in F[D_p]$: in the expanded trace giving $N_p$, replace the complete phase $\omega(\prod j_\nu^{r_\nu})$ by $[\prod j_\nu^{r_\nu}]$. All other factors, including $s$ and the outer trace with $J(T)$, stay as in that formula. Its coefficients have a common fixed global denominator, and evaluation at the tautological Teichmüller character gives $N_p$.

For $1\le r\le4$ define the integral Jacobi tables and their product by
$$
   \mathbf Q_r=\sum_{x\in\mathbf F_p\setminus\{0,1\}}[x^r(1-x)],
               \qquad \mathbf Q=\prod_{r=1}^4\mathbf Q_r .
$$
Use $\iota[h]=[h^{-1}]$ and set
$$
   \mathbf W=\pi^{-5}([2]^{60}-1)\,\mathbf Q^\iota\,\mathbf N.          \tag{1}
$$
**Every coefficient of $\mathbf W$ is integral up to the same fixed old denominator.** This holds at all places of $F$, before any character is selected. For the marked place and shift for which $\partial^{p-1}G(V)$ is a unit,
$$
 \min\{v_\pi(\mathbf W(\omega)),4\}
        =\min\{v_\pi(\partial^{p-1}G(O)/(p-1)!),4\}.                 \tag{2}
$$
Thus one can replace each $\omega(h)$ in $\sum_h W_h\omega(h)$ by its single centered rational representative modulo $p^4$, rather than modulo $p^9$. The resulting number is integral up to the fixed denominator, belongs to the fixed field $F$, and still satisfies (2). Its house is at most $p^{21/2+o(1)}$. In particular any marked valuation below four suffices for finiteness of the entire usual primary of $A/\mathbf Q$. The construction makes no premise about the other embeddings of the primitive Teichmüller value.

## All finite characters in the integral table

Complete at any place of $F$ above $\pi$. For $\chi=\omega^k$ of order greater than five write $x=k/e$, $0<k<e$, and let $\{\,\cdot\,\}$ denote fractional part. For either source $f=G$ or its fixed shifted difference, set
$$
      A_r(T)=\sum_{j\in D_p}\omega(j)^{kr}\partial^r f([j]T).
$$
The local tame inertia $[j]$ acts on this quantity by $\omega(j)^{-kr}$. Its values are integral, and consequently their normalized valuation is at least $\{-rx\}$. Indeed $t(T)$, with $t=-x_A/y_A$ on the curve, is a uniformizer of tame degree $e$, and inertia acts on its initial class by $j$. An integral eigenvalue of the character $\omega^{-kr}$ can first occur at degree $[-kr]_e$. The scalar $s$ in the old trace satisfies $v_\pi(s)\ge1$ for *every* choice of place and shift: it is the tame average of an integral function vanishing at $O$. The unit-leading property of the chosen shift is needed only for (2).

Use the displayed polynomial $B$ in the cubic-jet formula. Its pure-order-one monomial has valuation at least $5(1-x)$. Each replacement of two first derivatives by a second derivative costs at most one valuation digit, since $\{-2x\}\ge2(1-x)-1$; a third derivative costs at most two. Its accompanying power of $s$ pays exactly for those losses in every monomial. Thus $v_\pi(B)\ge5(1-x)$. The complementary $J$-sum transforms under inertia by $\omega^{5k}$ and is integral, giving at least $\{5x\}$. We obtain
$$
                  v_\pi(\mathbf N(\omega^k))\ge5-\lfloor5x\rfloor.   \tag{3}
$$

For clarity, adjoin a primitive $p$th root $\zeta$ and put $\tau(\chi)=\sum_{j\ne0}\chi(j)\zeta^j$. Its valuation for $\chi=\omega^k\ne1$ equals $\{-x\}$: expand $\zeta^j=(1+(\zeta-1))^j$. For $0\le n<[-k]_e$ the coefficient at $(\zeta-1)^n$ is divisible by $p$ by finite-field power sums, and the coefficient at $n=[-k]_e$ is a unit by its nonzero leading polynomial term. Here $v_\pi(\zeta-1)=1/e$. For characters of order greater than five, the elementary Gauss–Jacobi product identities telescope to
$$
       \mathbf Q^\iota(\chi)=\tau(\chi^{-1})^5/\tau(\chi^{-5}),
       \qquad v_\pi(\mathbf Q^\iota(\omega^k))=\lfloor5x\rfloor.       \tag{4}
$$
No partial product character is trivial under this order condition. For smaller orders the factor $[2]^{60}-1$ kills the specialization exactly. Hence every specialization of the numerator of (1) is divisible by $\pi^5$, by (3) and (4). All $e$ characters lie in the completion and $e$ is a unit; inverse Fourier transformation proves the same divisibility for every actual coefficient. At the other finite places $\pi$ is a unit. This proves the integral assertion everywhere.

At $k=1$, (4) has valuation zero for $p>6$, and $[2]^{60}-1$ is a marked unit outside the finite divisors of $2^{60}-1$. Equation (2) now follows from the exact five-digit calibration in the preceding result. The single replacement modulo $p^4$ preserves the indicated reading since all coefficients are integral there.

## The cost after division and one replacement

At every complex embedding and nondeleted character the four Jacobi factors have product of absolute value $p^2$, by the elementary absolute value $\sqrt p$ of each nontrivial Gauss sum. For the estimates write $B_\chi(T)$ for the derivative polynomial before the outer $J$-sum. The fixed simple-pole bounds yield $\max_\chi |B_\chi(T)|\le p^{6+o(1)}$ as in the cubic-jet formula. The mean square of the last sum $\sum_{j\in D_p}\chi(j)^{-5}J([j]T)$ is at most
$$
        5\sum_{j\in D_p}|J([j]T)|^2\ll_A p\log p
$$
by Parseval, the bounded multiplicity of the fifth-power map on the character group, and the simple-pole disk count. Thus the root-mean-square of $\mathbf N(\chi)$ is at most $p^{13/2+o(1)}$. In (1) the division by $|\pi|^5=p^{5/2}$ and the Jacobi product together save one half power. Deleted characters contribute zero. Plancherel followed by Cauchy–Schwarz yields
$$
               \sum_{h\in D_p}|W_h|\le p^{13/2+o(1)}
$$
at every archimedean embedding. Multiplying this bound by $p^4$ gives the claimed old-field house for the single-replacement value. The old denominators remain fixed throughout. The normalized marked threshold is four, so this archimedean estimate alone does not force a strict valuation at infinitely many different study primes.