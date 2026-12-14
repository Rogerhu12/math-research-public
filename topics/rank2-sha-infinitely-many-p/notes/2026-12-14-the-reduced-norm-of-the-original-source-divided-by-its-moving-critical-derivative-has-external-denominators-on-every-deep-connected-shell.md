# The reduced norm of the original source divided by its moving critical derivative has external denominators on every deep connected shell

Let $G$ be the original conductor-ninety function on $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$. Its poles are fixed simple torsion points. For a large ordinary prime $p=\pi\bar\pi$, put
$$
 f_p=G/\Theta_p,\qquad \Theta_p=\partial^{p-1}G/(p-1)!,
 \qquad B_b=\prod_{\operatorname{Ann}(T)=(\pi^b)}f_p(T),\qquad
 d_b=p^{b-1}(p-1).
$$
All sufficiently deep products are finite and nonzero. The set of labels is Galois invariant, so $B_b\in K^\times$. In the original Weber normalization each orbit quotient by the six CM units is transitive and $f_p$ is invariant under those units. Thus $B_b$ is the sixth power of the field norm of one genuine value from the connected Weber ray field. The product definition also applies directly without choosing a generator. See [the connected Weber field calculation](2026-12-14-the-original-moving-critical-derivative-generates-every-connected-weber-ray-layer-integrally-and-its-ratio-with-the-original-source-generates-the-pure-wild-layer.md).

Write $H_p^-$ and $H_p^+$ for the sums of the canonical heights of the geometric poles and zeros of $f_p$, respectively, with multiplicities. Fix $p$ first. There is a finite set of places $S_p$, including the archimedean places, such that for every finite $S\supset S_p$,
$$
 \lim_{b\to\infty}\frac1{d_b}
    \sum_{v\notin S} n_v\log|B_b|_v=H_p^--H_p^+,
 \qquad n_v=[K_v:\mathbf Q_v]/[K:\mathbf Q].
 \tag{1}
$$
Use the standard absolute values extending those of $\mathbf Q$. Let $D_S$ be the same sum with $\log^+|B_b|_v$, the logarithmic height of the reduced denominator outside $S$. Then
$$
 H_p^--H_p^+
 \ \le\ \liminf_{b\to\infty} D_S(B_b)/d_b
 \ \le\ \limsup_{b\to\infty}D_S(B_b)/d_b
 \ \le\ H_p^- .
 \tag{2}
$$
There are constants $c_G>0$, $C_G$ independent of all sufficiently large ordinary $p$ with $H_p^-\ge c_Gp$ and $H_p^+\le C_G$. In particular every sufficiently deep shell contributes reduced denominator of logarithmic height at least $c_Gpd_b/2$ outside any prescribed finite set of places. This permits all conjugate factors of the norm to cancel before the denominator is measured. The depth threshold may depend on $p$ and the excluded places.

## Primitive reduction and the height of a single divisor point

Enlarge the base to a fixed number field $F$ splitting the divisor of $f_p$. Exclude a finite set containing bad reduction, the places over $p$, those where distinct divisor points collide, those supporting a vertical part of $\operatorname{div}(f_p)$, and the places dividing the orders of its torsion divisor points. We may take $S_p$ underneath these places. At a remaining place write $\lambda_v$ for the good-reduction local height of the origin, normalized to vanish off its residue disk and to equal $-\log|t|_v$ within the disk for a formal parameter. For a nontorsion divisor point $Z$, over a splitting field of the kernel one has exactly
$$
  \sum_{\operatorname{Ann}(T)=(\pi^b)}\lambda_v(Z-T)
          =\lambda_v([\pi^b]Z)-\lambda_v([\pi^{b-1}]Z).
 \tag{3}
$$
For the full kernel there is a summand precisely when the reduction of $[\pi^b]Z$ is zero. Exactly one torsion point then has the reduction of $Z$, and the endomorphism is an isometry on the formal group because its linear coefficient is a unit. Subtract the preceding full-kernel identity to obtain (3).

At any fixed excluded place, including any archimedean place,
$$
               \lambda_v([\pi^b]Z)=o(p^b).
$$
Indeed $[\pi^b]Z$ lies in the fixed group $E(F)$, its canonical height is $p^b\widehat h(Z)$, and Siegel's local approximation theorem at the origin, applied to the even function $x$, makes its proximity divided by that height tend to zero. The canonical local height differs from $\frac12\log^+|x|_v$ by a bounded amount at a fixed place. Thus after summing (3) over all remaining places and dividing by $d_b$, the limit is precisely $\widehat h(Z)$, by the global decomposition of the canonical height. Normalized sums over places are unchanged on passing to a splitting extension. For a torsion divisor point $Z$, the summands away from $S$ vanish for all sufficiently large $b$, since prime-to-residue-characteristic torsion reduces injectively and $Z$ does not belong to those shells. This gives the same limit zero, including $Z=O$.

[Joseph H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, Chapter IX, §3, Theorem 3.1](https://doi.org/10.1007/978-0-387-09494-6_IX).

## Aggregating the signed contributions

At an allowed place $\log |f_p(T)|_v$ is the sum of the local heights of $T-Z$ for poles $Z$, minus the corresponding sum for zeros, with their multiplicities. This follows from the disjoint horizontal sections and absence of vertical divisor on the smooth model. Summing over the shell and using (3) proves (1). The positive part of the aggregate is bounded above by the total of the positive pole contributions before aggregation. It is bounded below by the signed aggregate. Applying the respective limits gives (2). The same argument shows that the external numerator height after taking the norm has limsup at most $H_p^+d_b$ after normalization, that is, its limsup divided by $d_b$ is at most $H_p^+$.

At a pole of $G$, the function $\Theta_p$ has pole order $p$. The resulting zero of $f_p$ has multiplicity $p-1$ at a torsion point, contributing zero to $H_p^+$. Any other zero of $f_p$ belongs to the fixed zero divisor of $G$ and occurs with at most its old multiplicity. Thus $H_p^+$ is bounded independently of $p$. By [the simple nontorsion zero theorem](2026-12-14-all-but-boundedly-many-zeros-of-the-original-moving-critical-derivative-are-simple-nontorsion-points-of-uniformly-positive-canonical-height.md), $\Theta_p$ has at least $Dp-O_G(1)$ simple zeros of uniformly positive canonical height off the divisor of $G$, where $D$ counts its original poles. This gives the positive lower bound in (2). Given any initial finite set of external primes, enlarge it by $S_p$ to obtain the claimed denominator estimate outside the initial set. In particular infinitely many different external rational primes occur for each fixed sufficiently large study prime. The signed norm computation concerns the multiplicative determinant on a primitive shell. The central derivative is recovered from an additive trace, whose valuation is still a separate question.
