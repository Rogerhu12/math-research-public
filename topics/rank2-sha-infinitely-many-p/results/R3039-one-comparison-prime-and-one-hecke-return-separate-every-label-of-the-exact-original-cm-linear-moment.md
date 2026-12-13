# R3039 — One comparison prime and one Hecke return separate every label of the exact original CM linear moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-comparison-prime-and-one-hecke-return-separate-every-label-of-the-exact-original-cm-linear-moment.md)。以下保留全部证明正文。

# One comparison prime and one Hecke return separate every label of the exact original CM linear moment

Fix a good split conductor $q$, a sufficiently large regular study prime $p$, and an angular quotient $C_N$ of order $N=p^a\mid q-1$. These primes may have either study splitting type. Let
$$
 T_i=q\sum_{j\in C_N} b_jc_{j+i}
$$
be the actual undepleted Artin–Eisenstein correlation on this quotient, with the usual fixed old clearing. The coefficients on the quotient include the entire kernel of the projection from $D_q=\mathbf F_q^\times/\mu_3$. Its ordinary integer-index first moment is $W=\sum_{i=0}^{N-1} iT_i$. All assertions below hold simultaneously for every angular origin. Work over $K=\mathbf Q(\sqrt{-3})$.

There is a single good split comparison prime $\ell=\rho\bar\rho$ and a common modular level with one extra cyclic $\ell$-mark. There are two weight-two cusp form lifts of each old product used in $W$. At the marked CM evaluation they give exactly the same original product in characteristic zero. One application of the classical $U_\ell$ sends their evaluations to the two multiples
$$
                       (2\bar\rho-1)T_i,\qquad \bar\rho^2T_i.          \tag{1}
$$
Their difference is $-(\bar\rho-1)^2T_i$, with a multiplier that is a unit at $p$. This permits selection of **any subset of the summands of the complete original moment**, at one level and with the same single operator. It works to every study precision, and the formulas for the selected sums are exact over $K$.

More explicitly, for every subset $S$ of the indices, form a lift $\mathcal F_S$ by choosing the first block on the indices in $S$ and the second block elsewhere, with the original weights $i$. A lift here includes the fixed finite list of old CM evaluation functionals; the assertion is an identity on this list summed with its original coefficients. Write $\mathcal L$ for this evaluation. Then
$$
\begin{aligned}
        \mathcal L(\mathcal F_S)&=W,\\
        \mathcal L(U_\ell\mathcal F_S)
          &=\bar\rho^2W-(\bar\rho-1)^2\sum_{i\in S}iT_i.               \tag{2}
\end{aligned}
$$
In particular, differences between returns of lifts of the very same $W$ recover all the individual indexed summands, with an integral common multiplier prime to $p$. Translating the origin and selecting only index one recovers every $T_i$ itself. On [the retained short family](../notes/2026-12-13-a-two-digit-bound-for-the-complete-original-index-weighted-sums-at-short-conductors-and-the-exact-residual-degree-of-all-their-integral-lifts.md), where $N=p$ and $j=v_I(\bar T)<3(p-1)/8$, at least $j+1$ origins give units by this last choice. The span of all returned differences with all origins is exactly the whole cyclic module $k[C_p]\bar T$ over the study residue field $k$.

## Common old marking and a scalar action on the conductor lines

Use [the physical weight-two realization of each mixed label](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md). For each full-group label needed at any origin choose a CM isogeny realizing its projective residue by the split Chinese remainder theorem, with degree prime to $pq$ and to the initial old markings. Expand the old divisors and the three common unit lifts, retaining their actual coefficients. This yields a finite list of weight-two products $g_0 e_0$ of weight-one pullbacks of the cuspidal Artin and split Eisenstein forms. Each product is evaluated on the descending $q$-neighbors of its fixed old CM source, with the Hecke normalization $1/q$. Grouping this list first over the full-group kernel gives exactly each $T_i$. Enlarge the old prime-to-$pq$ level $M$ so that it marks all these fixed maps, and choose a new prime outside the old levels. The $q$-line is attached before any old isogeny.

For any prescribed $b\ge a$ we can choose the generator $\rho$ with
$$
             \rho\equiv1\pmod M,\qquad \rho\equiv-1\pmod {p^bq}.
$$
Use the Chinese remainder theorem in $\mathcal O_K$ followed by the prime ideal theorem in ray classes to obtain a degree-one prime with such a generator. In particular $\ell\equiv1\bmod M$. At $q$ the endomorphism acts by a scalar on the whole $q$-torsion and fixes each descending line individually. It descends on every neighbor, commutes with the old isogenies, and acts trivially on the marked old torsion. Attach at $\ell$ the horizontal subgroup for $(\rho)$ to every fixed CM source. All old forms can be pulled to one common old level before making this degeneracy.

Write $Vf(z)=f(\ell z)$ for the unscaled Fourier degeneracy. At the horizontal marked source, including every one of the descending $q$-neighbors, its effect on either old weight-one pullback is the actual complex algebraic scalar
$$
                        c=\rho/\ell=1/\bar\rho.
$$
To check the normalization, the quotient map of the multiplicative Tate curve by $\mu_\ell$ pulls $d\log z$ on the quotient back to $\ell\,d\log z$. Therefore quotient evaluation on the differential whose pullback is the given differential has Fourier expansion $\ell Vf$ in weight one. In the CM horizontal identification the endomorphism pulls the old differential back by $\rho$. Dividing by $\ell$ gives exactly $c$. The maps on old level and on the $q$-line introduce no further factor under the congruences just imposed. This establishes the formula term by term, including products whose old kernels and markings differ.

## A difference of two integral calibrated lifts

Put $r=\bar\rho$. For each fixed product use on the common enlarged level the two cusp blocks
$$
                 F_0=r(Vg_0)e_0,\qquad F_1=r^2(Vg_0)(Ve_0).
$$
Both values on every indicated CM point equal $g_0e_0$ exactly by the scalar just computed. The calibrating coefficients $r,r^2$ are algebraic integers.

Use the operator $U=U_\ell$ in its standard Fourier normalization. For holomorphic Fourier expansions the identities $U((Vg_0)h)=g_0 Uh$ and $UVh=h$ follow by collecting indices divisible by $\ell$. The split Eisenstein roots at $\ell$ are $1,1$, determinant one, so $U e_0=2e_0-Ve_0$. The good Hecke action commutes with all old degeneracies, and the old diamond is trivial since $\ell\equiv1\bmod M$. Thus the classical weight-two outputs are
$$
                UF_0=r\,g_0(2e_0-Ve_0),\qquad UF_1=r^2g_0e_0 .
$$
On the marked CM points these give $(2r-1)g_0e_0$ and $r^2g_0e_0$. This proves (1) and, by summation, (2). Since $r-1\equiv-2\bmod p^b$ and $p$ is odd, the multiplier of each selected sum is a unit at the desired precision. In fact it is a unit at the conductor place as well. Localizing only at $r-1$ gives an exact characteristic-zero projector by dividing the difference of the two returned lifts. The size of this denominator is independent of the number of selected labels for the given common comparison prime.

The earlier [augmentation-ideal calculation](../notes/2026-12-13-the-sharp-augmentation-ideal-of-all-common-level-eisenstein-chain-images-of-the-complete-original-linear-angular-moment.md) imposed $\rho\equiv1\bmod p$ on the comparison generators. In that case the difference in (1) vanishes to second order in $r-1$. Here the same genuine weight-one differential and the opposite study residue make this difference invertible. The first coefficient of the *untransformed* original table is still the reduction of $W$ modulo $N$ up to the fixed unit. Equation (2) explains precisely how the returned quantities can have units even when that coefficient vanishes.
