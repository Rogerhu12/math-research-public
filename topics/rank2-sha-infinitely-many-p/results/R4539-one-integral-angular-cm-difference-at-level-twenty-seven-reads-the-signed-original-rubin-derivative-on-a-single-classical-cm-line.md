# R4539 — One integral angular CM difference at level twenty-seven reads the signed original Rubin derivative on a single classical CM line

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-integral-angular-cm-difference-at-level-twenty-seven-reads-the-signed-original-rubin-derivative-on-a-single-classical-cm-line.md)。以下保留全部证明正文。

# One integral angular CM difference at level twenty-seven reads the signed original Rubin derivative on a single classical CM line

Let $p$ be sufficiently large and inert in $K=\mathbf Q(\sqrt{-3})$, set $\delta=\sqrt{-3}$, $s=p+1$, and use the marked $W_q(n)$ for $q=19,37$ of the [global norm-one formula](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md). Write $D$ for the conductor-$27$ Fermat CM character, $f_0=\theta(D)$, and $A$ for the Hasse invariant. The generator $\gamma$ and bounded series $B_q$ have the same marking as the norm-one formula. Let $e_{\rm CM}$ be the characteristic-zero Hecke projection at weight $p+3$ and level $27$ onto $g_p=\theta(D^{p+2})$, with $a_1(g_p)=1$.

There exists $J_{q,p}\in S_{p+3}(\Gamma_0(27),\mathbf Z)$ such that $c_{q,p}=a_1(e_{\rm CM}J_{q,p})$ belongs to $\mathbf Q\cap\mathbf Z_p$ and
$$
 c_{q,p}\equiv \frac{72q}{\delta^2}\frac{\log_p\gamma}{p}\,B_q'(0)
 \pmod p .                                                              \tag{1}
$$
Thus a $p$-unit $c_{q,p}$ suffices for finiteness of the whole usual $p$-primary group of the original fixed Fermat cubic. We use the known [rank-one weight-$p+3$ block](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md) and the [rank-two weight-$3p-1$ block with its passive calibration](../notes/2026-12-14-a-holomorphic-rankin-cohen-trace-at-level-twenty-seven-and-a-passive-calibration-of-two-on-its-ramified-hecke-block.md). The new source uses the antisymmetric cubic color and difference of the two CM powers. It reads $B_q'(0)$ directly. The real color and the inverse-weight first orbit $U_{q,p}$ in the earlier calculations have their own normalizations.

## The integral angular form

For $\beta=a+bJ$ put $x=Na,y=Nb$ and $w(\beta)=2\phi(\beta_3^{-1})e_q(\beta)$ as in the norm-one formula, assigning zero to the zero matrix and the axis kernels. Sum over all raw pairs $x+y=qm$, and set coefficients to zero for $m\not\equiv1\bmod3$. Define
$$
 \begin{split}
 d_p(a)&=(a^s-\bar a^s)/(p\delta),\\
 a_m(J_{q,p})&=\sum_\beta w(\beta)d_p(a),\\
 a_m(H_{q,p})&=\sum_\beta w(\beta)d_p(a)P_r(x,y),\qquad r=p-2,\\
 P_r(x,y)&=\sum_{j=0}^r(-1)^j \binom{s+r}{r-j}\binom rj x^j y^{r-j}.
 \end{split}                                                             \tag{2}
$$
Every $d_p(a)$ is a rational integer. Differences of conjugate Eisenstein integers belong to $\delta\mathbf Z$, and in the inert residue field $a^s=\bar a^s=Na$, including at nonunits. As $w$ is integral this proves integrality at every finite place for both expansions.

These are classical cusp forms of trivial character and level $27$, of weights $p+3$ and $3p-1$. Start with the normalized theta series of $C(a_+)a^s$ and the passive series of $\bar C(b_+)$, for $C=\chi,\bar\chi$, and also use the series with $\bar a^s$. Each is normalized by $1/6$. Apply the bilinear operator for $\phi$ at $3$ ($-1/2$ times the full product plus $3/2$ times each of the two $9\mid$ extractions). Extraction acts on the entire theta coefficient, including its CM power. Use ordinary products for $J$ and order-$r$ Rankin–Cohen brackets for $H$. These have levels dividing $27q$. The nebentypes cancel. The infinity polynomials are $a^s,\bar a^s$ or $a^sP_r,\bar a^sP_r$.

Apply the unnormalized trace from $27q$ to $27$ separately to each branch, using the two-chart hyperbolic Weil model of the weight-$3p-1$ calibration. The trace for an individual cubic character gives $C(a_+/b_+)$ on the nonzero upper chart and the character of the perpendicular lower line when the upper row vanishes. Indeed the projective-line sum of a nontrivial character is zero at an invertible two-column matrix, while in rank one it gives $q$ times the character of the image. Partial Fourier inversion gives the two charts by the product of reciprocal cubic Gauss sums. On the upper chart the kernel slope is $t=-b_+/a_+$, so $C=\bar\chi$ gives $\nu(t)$ with the chosen marking. The zero matrix has weight zero, also at $q\mid m$. To clear the allowed denominator $\bar\lambda$ in both coordinates multiply the positive and conjugate harmonics by $\bar\lambda^s$ and $\lambda^s$, respectively, and the degree-$r$ norm polynomial by $q^r$. Perform this clearing separately before subtracting. For the $9\mid$ terms the same operation applies after the appropriate coordinate is dilated by three. Taking the character difference divided by $\delta$ and then the CM-power difference divided by $p\delta$ gives (2), with the factor $72$ for $2\phi$ and the raw measure. The final filter $m\equiv1\bmod3$ uses the level-$27$ translations by $j/3$.

## Two divisions and one native moment

On a primitive pair with $p\mid x+y$ both norm coordinates are units. Put $z=a/\bar a$. Since $z^{p+1}\equiv1\bmod p$, one has $\log_p(z^{p+1})\equiv z^{p+1}-1\bmod p^2$, giving
$$
 d_p(a)\equiv \frac{s x}{p\delta}\log_p(a/\bar a)\pmod p.                \tag{3}
$$
This is the first division by $p$. When $p\mid a$ one instead has $d_p(a)\in p^{s-1}\mathbf Z_p$.

Independently, for $M=x+y$ Vandermonde gives $P_r(M-y,y)=B_0y^r+O(M)$ with integral coefficients and $B_0=\binom{3p-3}{p-2}\equiv-p\bmod p^2$. It follows that $T_pH_{q,p}\in pV$ for the full weight-$3p-1$ lattice $V$, since the correction between $T_p$ and extraction is a multiple of $p^{3p-2}$. At $m=p^{2t}$, $t\ge1$, the bracket divided by $p$ equals $-y^r\bmod p$ throughout the shell. Here $y^r\equiv y^{-1}$ on primitive pairs and $x/y\equiv-1$. Thus
$$
 \frac{a_{p^{2t}}(H_{q,p})}{p}
 \equiv \frac{s}{p\delta}\sum_{\beta}^{*}w(\beta)\log_p(a/\bar a)
 =-\frac{s}{2p\delta}\log_p\frac{W_q(p^{2t})}{W_q(p^{2t-2})}
 \pmod p .                                                               \tag{4}
$$
Exchanging $a,b$ inverts the kernel ratio, including on the perpendicular-row chart. The old $e_q$ changes sign and $\phi$ stays fixed. This gives the sign and the factor $1/2$. Removing the nonprimitive pairs divides both coordinates by the rational $p$ and preserves the argument and the weights. The bracket on this shell supplies the second factor $p$, beyond the one already removed in $d_p$.

The all-depth comparison gives for $t=1$ the residue $-144(\log_p\gamma)/(p\delta^2) B_q'(0)$ in (4), since $s\equiv1\bmod p$. At $t=2$ the residue is zero. Put $C_p=-72(\log_p\gamma)/(p\delta^2)B_q'(0)$. On the marked weight-$3p-1$ block, $T^2=pv$ and $v\equiv2\bmod p$ for $T=T_p$. Apply the full Cartier relation $(T-T^3)V\bmod p\subset\mathbf F_p A^3 f_0$ to $TH_{q,p}/p$. The first coefficient of $(T^2-T^4)H_{q,p}/p$ is the difference of (4) at the two depths, modulo $p$. On the marked block this operator is $v(1-pv)e_0 H_{q,p}$, and the Cartier line is already marked. Hence $e_0 H_{q,p}\equiv C_p A^3 f_0\bmod p$.

## Lowering to the unique rational CM form

Modulo $p$ one has $P_r(x,y)=-(x+y)^{p-2}$, since $\binom{2p-1}{i}\equiv(-1)^i\bmod p$. Thus
$$
 H_{q,p}\equiv -q^{-1}\Theta^{p-2}J_{q,p}\pmod p.                       \tag{5}
$$
For $l\nmid27p$, the good-Hecke coefficient formula gives $T_l^{(3p-1)}\Theta^{p-2}=l^{p-2}\Theta^{p-2}T_l^{(p+3)}$ in characteristic $p$ since $3p-1\equiv p+3+2(p-2)\bmod(p-1)$. Equivalently the Katz derivative and (5) can be placed in common higher weight by multiplying by Hasse invariants. Good-Hecke generalized components therefore commute with (5) up to $l^{p-2}=l^{-1}$. Only the lower residual system $f_0(1)$ can contribute to the marked component.

The cited rank-one calculation includes the full old type at $3$. In $\operatorname{Sym}^{p+1}$, evaluation on nonzero residue vectors has Dickson kernel of dimension one and character determinant. The quotient has constituents of symmetric degrees $2$ and $p-3$, up to determinant. Their possible nonordinary inertia exponents on the norm-one group are $\pm3$ and in the ordinary case the restriction is trivial. Neither yields the marked $\pm1$ for large $p$. The determinant line gives the one scalar old occurrence. This is precisely the weight-$p+3$ block of $f_0(1)$, and it is filled by $g_p$: the old conductor is unchanged since $6\mid p+1$, and $g_p\equiv\Theta f_0\bmod p$ by $D(\mathfrak a)^{p+1}\equiv N\mathfrak a\bmod p$, including vanishing terms. Thus the integral localized projector equals the characteristic-zero eigenprojector. The latter is rational by multiplicity one and the rational CM eigenvalues.

Now $\Theta^{p-2}g_p\equiv\Theta^{p-1}f_0=f_0\bmod p$ on expansions: $a_p(f_0)=0$ and $a_{p^2}(f_0)=-p$ give mod-$p$ vanishing at all multiples of $p$. Taking the marked part of (5) gives $C_p=-q^{-1}c_{q,p}\bmod p$, proving (1).

The unprojected lower-weight inputs have a fixed global source. For $m\equiv1\bmod3$ put $P_q(m)=\prod_\beta(a/\bar a)^{w(\beta)Na}\in K^1$, omitting zero weights. Then $a_m(J_{q,p})\equiv\log_p P_q(m)/(p\delta)\bmod p$ for every $m$. This follows termwise from (3); if $p\mid a$, the right-hand contribution also vanishes since $p^2\mid Na$ and $a/\bar a$ is a norm-one unit. Formula (1) gives a single rational classical target for the marked residue. Its nonzero reduction at infinitely many study primes remains open.
