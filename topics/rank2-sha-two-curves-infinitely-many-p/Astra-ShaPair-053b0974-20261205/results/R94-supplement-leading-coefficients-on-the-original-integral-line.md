# R94 supplement — Leading coefficients on the original integral connected line

Retain the **same** complete negative mother, rational curve $A^-=E_{311d}$, connected Tate lattice $T_A$, and physical anticyclotomic parameter $T$ as in [R94](R94-the-original-mellin-comparison-at-all-gaussian-split-primes.md). Thus $d\in\{137,219\}$ and $p$ is sufficiently large and Gaussian split; no complete splitting in the fixed old field is assumed. Use a Néron differential and the compatible integral Igusa frame, excluding once and for all the primes of the fixed old degrees and clearings. Write
$$
 \operatorname{loc}_{\mathfrak p}z_d=B(T)e,\qquad
 r=\operatorname{ord}_{T=0}B(T),
$$
where $e$ is a basis of the actual local Iwasawa line over $\mathbf Z_p[[T]]$. R94 proves $B\ne0$ and identifies this order with that of the original bounded Mellin transform $M(T)$.

Then, with $v_p(p)=1$,
$$
 \boxed{\quad v_p([T^r]M)=v_p([T^r]B).\quad}                 \tag{1}
$$
This is a statement about the **first nonzero coefficient**. It does not assert that the entire quotient $M/B$ belongs to $W[[T]]^\times$.

If the usual positive $\Sha(E_d/\mathbf Q)[p^\infty]$ is finite, R94 gives $r=1$. The actual divided local class has augmentation
$$
 \xi=\left.(\operatorname{loc}z_d/T)\right|_{T=0}
       =[T]B\; e_0\in H^1(\mathbf Q_p,T_A),
$$
and (1) becomes
$$
       v_p(M'(0))=v_p(\log_{A^-}\xi)-1.                    \tag{2}
$$
The normalization in (2) refers to the Néron differential on this same rational negative curve.

## 1. The integral Kummer lattice

For these primes the ordinary trace $a_p(A^-)$ is even: the curve has full rational two-torsion, so its reduction has order divisible by four. For sufficiently large $p$ the Hasse interval has $2\sqrt p<p-1$. Consequently
$$
             p\nmid\#A^-(\mathbf F_p),\qquad
             \alpha\not\equiv1\pmod p,                   \tag{3}
$$
where $\alpha$ is the ordinary unit root. Reduction and the formal group give
$$
  A^-(\mathbf Q_p)^{\wedge}_p
       =\widehat A^-(p\mathbf Z_p),\qquad
  \log_{A^-}\widehat A^-(p\mathbf Z_p)=p\mathbf Z_p.         \tag{4}
$$
Here completion is with respect to multiplication by $p$. The equality on the right is an integral isomorphism: the formal logarithm and exponential converge isometrically on $p\mathbf Z_p$ for odd $p$.

The CM idempotents over $\mathbf Q_p$ split the **integral** Tate module as
$$
 T_pA^-=T_A\oplus T_{\mathrm{et}}.
$$
Both residual invariants vanish: for $T_A$ this follows from the nontrivial cyclotomic tame character, and for $T_{\mathrm{et}}$ from (3). Hence the local integral cohomology in degree one has no $p$-torsion. Rationally, the finite Kummer subspace is exactly $H^1(\mathbf Q_p,V_A)$; its étale projection is zero. This is also the ordinary local calculation used in R94: $H^1(\mathbf Q_p,V_A)$ has dimension one, while $H_f^1(\mathbf Q_p,V_{\mathrm{et}})=0$.

The integral Kummer image therefore lies in $H^1(\mathbf Q_p,T_A)$. It equals this lattice, rather than a finite-index sublattice. Indeed, the inverse-limit Kummer sequence injects the quotient of $H^1(\mathbf Q_p,T_pA^-)$ by the completed rational points into $T_pH^1(\mathbf Q_p,A^-)$. A Tate module has no $p$-torsion: if $p(x_n)=0$ in its compatible inverse system, then $x_n=p x_{n+1}=0$ for all $n$. The connected quotient in question is finite by the rational equality, so must be zero.

R94's perfect-complex base change makes the specialization $e_0$ of an Iwasawa basis a basis of this integral connected cohomology. Combining with (4),
$$
                 v_p(\log_{A^-} e_0)=1.                 \tag{5}
$$
This verifies primitivity on the original $\mathbf Q_p$-line, without substituting the higher-rank cohomology of an unramified extension.

## 2. The same de Rham scalar in the two interpolation formulae

Use R94's canonical bounded two-variable regulator specialized at weight minus one, with its actual unramified coefficient action. In the notation of R94 equation (3),
$$
 R(e)(0)=c\,\frac{1-\alpha/p}{1-\alpha^{-1}}
                       \log_{A^-}(e_0).                 \tag{6}
$$
The same conversion $c$ of the Néron/de Rham and crystalline bases is used in the finite-character formula (R94 equation (4)). By (3) and (5),
$$
 v_p(1-\alpha/p)=-1,\qquad v_p(1-\alpha^{-1})=0,
 \qquad v_p(R(e)(0))=v_p(c).                              \tag{7}
$$

In the actual unaveraged Fourier comparison on the cofinal old-Frobenius return levels, the Gauss sums cancel. All other geometric factors are fixed old isogeny/differential transports, fixed repetitions, and powers of ordinary unit roots. At the primes under consideration they have valuation zero. Thus the constants $u_v$ in R94 equation (5) have the common valuation
$$
                         v_p(u_v)=-v_p(c).              \tag{8}
$$
This comparison is in the integral compatible Igusa frame. A period in an arbitrarily rescaled complex or de Rham frame is not silently treated as a unit.

The phase-rigidity lemma proved in R94 now gives, as an identity of formal Laurent series,
$$
 M(T)=C(1+T)^b R(e)(T)B(T),\qquad b\in\mathbf Z_p,
 \qquad v_p(C)=-v_p(c).                                  \tag{9}
$$
The last assertion follows either by evaluating (9) on the same sufficiently deep primitive character layers or from the leading-valuation comparison in that lemma. An optional Yager descent divides by an augmentation-one integral unit, so does not alter this calculation. No character-dependent resolvent is replaced by a common layer scalar.

Equations (7) and (9) show
$$
                  v_p\bigl(CR(e)(0)\bigr)=0.
$$
Since $R(e)(0)\ne0$, the first coefficient of the product in (9) is precisely $C R(e)(0)[T^r]B$. This proves (1). Equation (5), applied to $[T]B\,e_0$, proves (2).

## Scope and sources

This supplements the order comparison, not its global arithmetic nonvanishing input. It supplies no new prime with $M'(0)\ne0$, no new $\Gamma$-length identity, and no assertion about higher coefficients of $M/B$ being integral. In particular the original principal nonvanishing problem remains open.

The regulator formulae are those already checked from D. Loeffler and S. L. Zerbes, *Iwasawa theory and $p$-adic $L$-functions over $\mathbf Z_p^2$-extensions*, IJNT 10 (2014), Theorem 4.15 and Appendix B, with the conventions and complete primary-source audit recorded in R94: [arXiv:1108.5954](https://arxiv.org/abs/1108.5954). The additional integral Kummer calculation and the valuation cancellation are proved above. Root and the independent global reviewer checked the actual connected lattice, the common basis conversion, and the unaveraged finite-character comparison.
