# R3220 — An exact norm-$p$ denominator on every faithful Stickelberger shell and an archimedean regulator bound for the fixed Heegner points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-an-exact-norm-p-denominator-on-every-faithful-stickelberger-shell-and-an-archimedean-regulator-bound-for-the-fixed-heegner-points.md)。以下保留全部证明正文。

# An exact norm-$p$ denominator on every faithful Stickelberger shell and an archimedean regulator bound for the fixed Heegner points

Let $A=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, $N=p^b$, $G=(\mathbf Z/N)^\times$. Keep the fixed old torsion labels, the actual $A$-point $X_b$ before the tame projector, and the genuine $K$-Galois orbit $S_j$ of characters of exact conductor $p^j$ from the [occupied-shell bound](../notes/2026-12-13-every-integral-lift-of-the-fixed-curve-stickelberger-division-has-large-fourier-mass-on-each-genuinely-occupied-conductor-shell.md). For $\chi\in S_j$, its order is $n_j=(p-1)p^{j-1}$, its field of values is $F=\mathbf Q(\mu_{n_j})\supset K$, and $d=[F:K]=|S_j|$. Let $H_\nu=\|e_\nu X_b\|^2>0$ on this complex orbit for the canonical height on the fixed elliptic curve. Denote the absolute root discriminant of $F$ by $\mathrm{rd}(F)$. The old normalizations are fixed.

The scalar $\Theta_N(\chi)$ of the actual Stickelberger operator has exactly **one prime of norm $p$ in its reduced denominator** in $F$, with exponent one. This holds at every individual conductor $p^j$, with no increase in its denominator norm when the wild conductor grows. The selected prime lies over the tame embedding giving the tautological residual character. In particular the absolute ramification index accounts for the fractional normalized valuation.

There is a constant $c_A>0$ independent of $p,b,j$ such that
$$
 \left(\prod_{\nu\in S_j}H_\nu\right)^{1/d}
         \ \ge\ c_A\,\frac{\mathrm{rd}(F)}{d\,|G|^2}.                  \tag{1}
$$
If $\Theta_N X_b$ belongs to the global abelian point lattice modulo torsion, then the right side of (1) can be multiplied by $p^{1/d}$. In particular this stronger assertion holds whenever the weighted fixed-curve sum is globally divisible by $[p^b]$ in the same abelian field. It quantifies exactly the shell denominator entering this global height estimate. The cost of the actual small-point test on the same spectrum was an individual component of size $O(4^{\omega(p-1)}|G|^{-2})$ times the height of that point. Formula (1) controls a geometric mean and does not force all the component heights to exceed that threshold.

## The exact denominator

Projection from $G$ to conductor $p^j$ leaves the scalar of a nontrivial character unchanged. In the sum of the coefficients $a/N$ over the lifts of a unit $a_0\bmod p^j$, the term besides $a_0/p^j$ is independent of $a_0$. Evaluate at the exact conductor. There is no denominator outside $p$. At any prime of $F$ over $p$, write $\gamma=1+p$, $m=p^{j-1}$, $\zeta=\chi(\gamma)$, and choose the local embedding of the tame Teichmüller values. Using $\widetilde a$ for the least positive representative of $a\bmod p^j$ gives the congruence
$$
 \sum_{a\bmod p^j}^{*}\widetilde a\,\chi(a)^{-1}
  \equiv
 \left(\sum_{t\in\mu_{p-1}}t\,\chi(t)^{-1}\right)
          \sum_{i=0}^{m-1}(\gamma/\zeta)^i
                          \pmod {p^j\mathcal O_{F,\mathfrak P}}.         \tag{2}
$$
Here $t$ in the first factor is the tautological Teichmüller lift in $\mathbf Z_p$; the unique unit in its congruence class is used as tame label. In the tame cyclotomic field $p$ splits completely, and the primitive tame character gives exactly one place where the first sum is $p-1$; at the other places it vanishes. In $F$ each place of the tame field is totally ramified of degree $\varphi(m)$ after adjoining the wild roots (degree one for $j=1$). At the selected place, $v_p(\gamma^m-1)=j$. For $j>1$, $v_p(\gamma/\zeta-1)=1/\varphi(m)$ by primitivity. For $j=1$ the valuation of that denominator is one as well. Thus dividing the left side of (2) by $p^j$ gives valuation $-1/\varphi(m)$ at just that place, and integral values at all others. The residue degree is one, proving the assertion. With inverse Fourier convention the prime is relabeled by inversion.

## Integral point traces and the height lattice

Fix a representative $\chi$ in the required $K$-orbit. Let $\mathfrak D=\mathfrak D_{F/K}$ be the relative different. For $u\in\mathfrak D^{-1}$ one has the integral operator
$$
        B(u)=\sum_{t\in G}\operatorname{Tr}_{F/K}
                                  \big(u\chi(t)^{-1}\big)[t].
$$
It acts on the fixed curve with its actual $\mathcal O_K$ endomorphisms. After scalar extension in the connected CM type its eigenvalues on $S_j$ are $|G|\,\sigma(u)$, for the embeddings of $F$ over that type, and zero on the other characters. Hence $B(u)X_b$ is nontorsion for every nonzero $u$, and
$$
                   \widehat h\big(B(u)X_b\big)=
                         |G|^2\sum_{\sigma:F\hookrightarrow\mathbf C
                                      \text{ over the CM type}}
                              |\sigma u|^2 H_{\sigma\chi}.               \tag{3}
$$
All these points belong to the maximal abelian extension of the fixed old base: the point fields are abelian ratio fields and all the coefficients of the actual endomorphisms lie in $K$. The theorem of [Baker, *Lower bounds for the canonical height on elliptic curves over abelian extensions*](https://doi.org/10.1155/S1073792803212083) gives a uniform positive lower bound on the left of (3).

If $Y=\Theta_N X_b$ is globally integral modulo torsion, we may also take the sums $B(u)X_b+B(v)Y$ for every $u,v\in\mathfrak D^{-1}$. Formula (3) then holds with coefficients ranging over the larger lattice
$$
 \mathfrak D^{-1}\big(\mathcal O_F+\Theta_N(\chi)\mathcal O_F\big)
                           =\mathfrak D^{-1}\mathfrak P^{-1}.
$$
The equality follows from (2) at the unique denominator prime and integrality elsewhere. The corresponding values are genuine abelian points modulo torsion and remain nontorsion for any nonzero coefficients in that lattice.

Finally embed $F$ in $\mathbf C^d$ at the extensions of the CM type. The covolume of $\mathfrak D^{-1}$ is
$$
        2^{-d}\sqrt{|\mathrm{disc}(F)|}\,
                  \frac{|\mathrm{disc}(K)|^d}{|\mathrm{disc}(F)|}.
$$
This follows from the usual complex covolume and the relative discriminant formula. Multiplying the coordinates by $\sqrt{H_{\sigma\chi}}$ multiplies covolume by $\prod H_{\sigma\chi}$. For a real lattice of dimension $2d$, Minkowski applied to a ball gives a nonzero point of squared Euclidean length at most $C d$ times the $1/d$ power of its covolume, with absolute $C$. Apply this to (3), and use $|\mathrm{disc}(F)|^{1/(2d)}=\mathrm{rd}(F)$ and the fixed discriminant of $K$. The resulting inequality is (1). Passing to $\mathfrak D^{-1}\mathfrak P^{-1}$ divides the covolume by $p$, which proves the stated enhancement.

For fixed $p$ the ratio $\mathrm{rd}(F)/d$ stays between positive constants as $j$ grows, by the cyclotomic discriminant formula. The gain from integrality on an individual shell is $p^{1/d}$ in this estimate, including at arbitrarily deep wild conductor. An argument using only orbit saturation and this height lower bound would still need control of the distribution of the individual $H_\nu$.
