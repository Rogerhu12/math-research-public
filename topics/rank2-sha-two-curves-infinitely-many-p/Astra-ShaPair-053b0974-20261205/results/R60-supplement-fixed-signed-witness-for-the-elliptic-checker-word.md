# A fixed signed witness for the same supersingular elliptic word at thin checker primes

Let $d=137,219$ and retain all the old quartic maps, their Gaussian coefficients and transports for $\mathscr D=-311$. For a supersingular checker prime $r$, the elliptic word on those marked reductions evaluates a constituent point $P$ by
$$
                 w_{r,p,R}(P)=\log_{\zeta}e_p([H_f]P,R),\qquad
                 H_f=\frac{(-r)^f-1}{p}.                                  \tag{1}
$$
Here $p\mid r+1$, $R$ is any nonzero vector in $E_d[p]^{\operatorname{Fr}_r=+1}$, $\zeta$ is any generator of $\mu_p$, and the constituent points are taken over $\mathbf F_{r^{2f}}$ with $p\nmid f$. Indeed $\operatorname{Fr}_r^2=[-r]$, so $[H_f]P\in E_d[p]$. Increasing $f$ by a fixed factor prime to $p$ multiplies (1) by a unit modulo $p$. The value assigned to a marked constituent includes its original test map, Gaussian endomorphisms and quartic transport, as well as the chosen real rephasing multiplier. Old sums may equivalently be taken first by elliptic addition.

There is one fixed auxiliary packet $(p_0,q_0)$, independent of subsequent $(p,r)$, and, on each curve, two signed differences of its actual partial fibres such that the following holds. Among the R57 pairs with $r\le X$ and $p>X^{0.667}$, omit at most $O(X^{0.999})$ checker primes $r$. For every remaining pair, on both curves and for every allowed real rephasing multiplier, one of these two differences has nonzero value in (1). All allowable evaluation vectors $R$ and bases $\zeta$ work. The word is consequently nonconstant already on the reductions of a fixed finite set of original $q_0$-neighbours, even allowing separate constants for each old parent.

## Two actual signed differences

Fix a single sufficiently large R57 pair $(p_0,q_0)$ for the two curves. Its order-$p_0$ Gaussian ring-class field $L_0/K$, $K=\mathbf Q(i)$, is common. Choose one reflection $c$ and one generator $s_0$. For each $d$ let $y_0$ be its actual fixed-curve quartic partial fibre and choose the real rephasing $y'_0=[\gamma_0]s_0^{k_0}y_0$ on the free lattice, with fixed denominators cleared. Use the R57 analytic nonvanishings and the R59 fixed-curve Gross–Zagier comparison. They give $y'_0\ne0$ on the free norm-zero line. Form the points
$$
              P^-=(s_0-s_0^{-1})y'_0,\qquad
              P^+=(s_0+s_0^{-1}-2)y'_0 .                                 \tag{2}
$$
Both are non-torsion: in the nontrivial cyclotomic factor neither $\zeta_{p_0}-\zeta_{p_0}^{-1}$ nor $\zeta_{p_0}+\zeta_{p_0}^{-1}-2$ vanishes. They are respectively odd and even under $c$. Replacing free classes by integral representatives using $1\pm c$ only adds fixed factors or torsion; all fixed denominators and torsion orders can be cleared in advance. Every difference in (2) has coefficient sum zero at each old parent separately. The rotations merely select equal-size partial fibres of the same $q_0$-neighbour orbit at that parent. One can take $p_0$ prime to the degree of the fixed old ray field so these rotations fix all old data.

For a new allowed rephasing $\gamma$, put $\eta=\gamma/\gamma_0\in K^\times$. The two words $[\eta]P^-$ and $[\eta]P^+$ then involve precisely the original constituents with multiplier $\gamma$, since the fixed rotation $s_0^{k_0}$ is simply a relabelling of the $q_0$ fibres. They require no change of elliptic map. Use the first if $\eta+\bar\eta\ne0$ and the second otherwise. Write $\Xi$ for the chosen difference and $V=(1-c)\Xi$. Its free class is, respectively,
$$
          [\eta+\bar\eta]P^-\qquad\text{or}\qquad [\eta-\bar\eta]P^+.      \tag{3}
$$
In both cases $V$ is a fixed non-torsion odd point. R59 used only a finite list of $\gamma$ for the real rephasing, so the two curves and all these choices give finitely many such $V$. Clear their fixed denominators once. All primes dividing those denominators, or the torsion corrections, are excluded from the study prime. The fixed rotations needed in a moving packet permute its labels and do not alter the value function on marked constituents.

## Simultaneous nonzero reduction

Every unramified rational $r$ inert in $K$ has reflection Frobenius in the dihedral field $L_0/\mathbf Q$. Since $p_0$ is odd, all reflections are conjugate. Choose one place with arithmetic Frobenius exactly $c$ in $L_0$; this same place works for the two curves and for the whole list (3). The reductions of these points belong to $\mathbf F_{r^2}$, and $\operatorname{Fr}_rV=-V$. If the individual marked points preceding the partial traces require a larger field, take a fixed normal field containing the finitely many $q_0$ constituents. Enlarge $f$ by its fixed degree, excluding the finitely many prime factors from $p$. This does not affect detection in (1).

Write $h_r=(r+1)/p\le 2X^{0.333}$. For one fixed $V\in E_d(L_0)$, every good $r$ for which $[h_r]V$ reduces to $O$ at the chosen place divides the norm of the denominator ideal of $x([h_r]V)$. For $h\ge1$ the logarithm of that norm is $O_V(h^2)$, by the comparison of the $x$-height with the canonical height and $\widehat h([h]V)=h^2\widehat h(V)$. The point has infinite order, so every denominator here is defined. Counting rational prime divisors by their logarithms, the number of exceptional $r$ is at most
$$
                  O\!\left(\sum_{1\le h\le2X^{0.333}}h^2\right)
                       =O(X^{0.999}).                                     \tag{4}
$$
This upper bound also covers divisibility at any place, and summing over the fixed list changes only its constant. The R57 supply $\gg X/\log X$ therefore remains. Removing this $o(X/\log X)$ set before the same R57 multiplicity argument also preserves its positive lower logarithmic density conclusion for study primes carrying polynomially many surviving checkers.

For the remaining pairs, $[h_r]V\ne0$ belongs to the Frobenius $-1$ line in $E_d[p]$. The two eigenspaces are distinct lines and the Weil pairing between them is perfect. Thus its pairing with every nonzero $R$ in the $+1$ line is nontrivial. With $p\nmid f$, $H_f/h_r\equiv -f\bmod p$ is a unit. The negative projection of $[H_f]\Xi$ is $[H_f]V/2$, because Frobenius at the chosen place acts by $c$. The positive projection pairs trivially with $R$, so (1), summed over the signed constituents for $\Xi$, is nonzero. A function constant at each old parent would give zero on either signed difference in (2).

The fixed witness is an actual $q_0$-neighbour difference, with $p_0$ fixed. It does not follow that the order-$p$ angular derivative of a moving $q$-neighbour star has nonzero pairing with the same word. Detecting the exhibited finite vector by those moving derivatives, for infinitely many study primes, remains an additional requirement.