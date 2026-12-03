# R20. The ordinary weight-zero companion yields a nonzero derived Beilinson–Flach class on the actual angular Kato line

**已证明（中间结论）。主问题尚未完成。**

Let $a=137,b=219,I=\mathbf Q(i),\eta=\chi_{30003}$. Let $p$ be sufficiently large, split in $I$, and $\eta(p)=-1$. The ordinary class of the two weight-two newforms has zero same-direction CM component at every formal order by #55 R10. Instead use the ordinary weight-zero CM companion of **the second original form**, keeping the first one and its actual minimal tame test. For the new pair at cyclotomic $j=0$, the projection of its smoothed, geometrically constructed KLZ family onto the angular summand has exactly a first-order zero. Division by its actual smoothing factor and specialization gives a nonzero class in
$$
 H^1(G_{\mathbf Q,S},B_p)=\mathbf Q_p z_p,
 \qquad B_p\subset V_a\otimes V_b(-1),
$$
where $z_p$ is the original normalized weight-three Kato class of #55 R2/R8. This equality of lines is after the explicit tensor identification below. It allows a nonzero scalar depending on $p$; it does not yet identify ray derivatives of the two classes or yield an original usual Selmer bound.

## The original critical refinement from an ordinary companion

Write $f_d$ for the normalized newform of $E_d$, with roots $\alpha_d,\beta_d$ at $p$, $v_p(\alpha_d)=0,\alpha_d\beta_d=p$. On the same chosen CM type define the ordinary $p$-adic family of the Hecke characters $\psi_1^{h-1}\chi_b$, $h\equiv0\bmod p-1$, using the usual omission of the nonordinary Gaussian prime at $p$. The coefficients at ideals prime to the selected place are powers of $p$-adic units, so they interpolate to $h=0$. The dense classical $h>1$ on this branch are the ordinary CM theta eigenforms, giving an actual tame-level $32b^2$ cuspidal Hida branch with an ordinary weight-zero specialization $g_0$. The conductor at two is still $(1+i)^3$, since $h-1\equiv-1\bmod4$ and the old quartic correction is primitive. The odd conductor and the trivial tame nebentype agree with those of $f_b$. The same unit-power construction and identification of induced big Hecke traces is used in #17 R20; the tame weight component here has exponent $-1$ on the finite part of the CM multiplier. The residual induction is absolutely irreducible and distinguished since at the chosen study inertia its two weights are $-1,0$. Thus the usual non-Eisenstein Hida Galois module and KLZ family apply; no classical control theorem for holomorphic forms of weight zero is required.

At ideals prime to $p$, $\psi_1^{-1}\chi_b=(\psi_1^c\chi_b)/N$. Grouping conjugate ideals of equal norm shows $a_n(g_0)=a_n(f_b)/n$ for $p\nmid n$, including the correct fixed bad-prime depletions. Its ordinary root at $p$ is $\alpha_b^{-1}$. Consequently, for $\theta=q\,d/dq$, the entire, labeled $q$-expansion satisfies
$$
                    \theta g_0=f_{b,\beta_b},                         \tag{1}
$$
including powers of $p$: the right has $U_p$-root $\beta_b=p/\alpha_b$. This also identifies $M(g_0)^*=V_b(-1)$ in the homological convention, by induction of the same characters (or their eigenvalues and irreducibility).

The actual ordinary direction is exchanged in this isomorphism after twisting back. At the chosen prime write the ordinary quotient of $V_d$ as $\psi_1^c\chi_d$. The ordinary quotient and sub of $M(g_0)^*$ are respectively $(\psi_1^c)^{-1}\chi_b,\psi_1^{-1}\chi_b$. Thus the double ordinary quotient here is an Artin line. The $(-,+)$ quotient chosen by KLZ is $(\psi_1^c/\psi_1)\eta$, the singular-at-this-place angular line. Its completed cyclotomic twist remains a coordinate of the angular direct summand. The Artin summands have no projection onto this local coordinate. These are actual CM induction decompositions after specializing the two form variables; multiplying by an intertwining scalar does not change the assertions of vanishing or nonvanishing.

## The fully marked Hida value on the shifted component

Use the same $\Gamma_1(N)$ Eisenstein test, with $N=\mathrm{lcm}(N_a,N_b)$, same trace to $N_a$, and the normalized ordinary functional $\lambda_{f_a^c}$ on the first curve. In the weights and $s$-convention of Loeffler's *A note on $p$-adic Rankin–Selberg $L$-functions*, use the two weight-zero-derivative slices
$$
 (k_1,k_2,s)=(2,0,1)\text{ on }\spadesuit(0),\qquad
 (k_1,k_2,s)=(2,2,2)\text{ on }\diamond(0).
$$
Both slices use $\tau=0$; there is no denominator from the degree of nearly overconvergent projection. At any ordinary specialization the normalized functional kills the nonordinary part. In the first slice its input is $g_0 E_2^{[p]}$; in the second it is $f_{b,\alpha_b} F_0^{[p]}$ (§4, Proposition 4.1 and definitions, §6 Theorem 6.1 and Corollary 6.2 on both slices). The slice identity of analytic functions applies also to the ordinary nonclassical second specialization: the form-valued formula on the entire ordinary branch is the one in §4, and only the equality establishing it at dense points invokes classicality. Equivalently here both first forms are ordinary, so apply Hida's ordinary projector to the weight-dependent bounded full-level $q$-expansions in Remark 4.2; the resulting Hida functional agrees with KLZ Theorem 7.7.2 by dense classical critical interpolation, using the same imprimitive normalization. The congruence-ideal denominator concerns the first branch only, regular at the fixed classical ordinary $f_a$. In particular a potential smoothing pole of the finite-slope construction along the near-central divisor cannot change this ordinary specialization.

For the complete tame markings use the two series of Loeffler, Lemma 3.2. With $\zeta=\zeta_N$, their coefficients at $n>0,p\nmid n$ are
$$
 [q^n]E^{[p]}_2=\sum_{d\mid n} d(\zeta^d+\zeta^{-d}),\qquad
 [q^n]F^{[p]}_0=\sum_{d\mid n} (n/d)^{-1}(\zeta^d+\zeta^{-d}).
$$
Their other coefficients vanish. Thus $E^{[p]}_2=\theta F^{[p]}_0$ exactly. The weight-zero form $g_0F^{[p]}_0$ and its products have bounded coefficients: both factors are ordinary or overconvergent holomorphic $p$-adic forms and these explicit series are $p$-integral. For any such bounded form $h$, $e_{\rm ord}\theta h=0$ since $U_p^n\theta=p^n\theta U_p^n$, with integral coefficient norm bounded uniformly. Applying the product rule and (1) gives
$$
 e_{\rm ord}(g_0 E^{[p]}_2)
       =-e_{\rm ord}(f_{b,\beta_b} F^{[p]}_0)
       =-e_{\rm ord}(f_{b,\alpha_b} F^{[p]}_0).                    \tag{2}
$$
For the second equality the two stabilizations differ by a scalar times $f_b(q^p)$, whose product with $F^{[p]}_0$ has zero coefficient at every multiple of $p$, hence is killed at the first $U_p$. This verifies the same actual level trace and ordinary projection; it does not interpolate a complex Mellin value at a nonclassical weight. The two normalizing powers of $N$ in Loeffler §4 are both exactly $N^{-2}$ at these two points. The functional on the first form and the level trace are the same. Thus (2), in the common normalization, and [#17 R22](../../Astra-ShaPair-4ec5e805-20261203/results/R22-derived-original-beilinson-flach-class-and-mixed-hom-heights.md) give the exact identity
$$
           L_H(f_a,g_0,1)=-L_H(f_a,f_b,2)\ne0.                    \tag{3}
$$
This holds throughout the indicated $\eta(p)=-1$ branch. R22's nonzero input used the actual original cyclic unit and Dasgupta's functional equation; no extrapolation of the two classical Fourier expansions at negative weight is involved in (3).

## The derived angular class and its order

Apply KLZ Definition 8.1.1 to these two ordinary branches. Fix the form variables as above and let the remaining cyclotomic parameter be $j$ in the component through $j=0$, so $s=1+j$. Use any fixed $c>1$ prime to the stipulated levels and $p$. KLZ Theorem 10.2.2, applied at family level before specializing the form variables, pairs the local $(-,+)$ projection with $\eta_{\mathbf a}\otimes\omega_{\mathbf g}$. The right side is, up to analytic units, the Hida function times
$$
                         C_c(j)=c^2-c^{\,2+2j}.
$$
The factors of the actual tame nebentypes here are one. This has a simple zero since $\log_p c\ne0$; by (3) the whole scalar has exactly a simple zero. Thus the global angular class cannot vanish to order two in its own cyclotomic parameter.

The scalar detects the specialized local singular line at $j=0$. For the second functional this does not require treating $g_0$ as a classical differential: KLZ Proposition 10.1.1(1) makes $\omega_{\mathbf g}$ a canonical **isomorphism** of the unramified Ohta module with the cuspidal Hecke algebra, hence its base change to the companion branch is nonzero. The first functional is the usual nonzero normalized $\eta_{f_a}$. For the local regulator use the functorial unramified Perrin–Riou construction of KLZ Theorem 8.2.3, twisting back by the explicit $1+k'=-1$ at this *nonclassical* $g_0$, as in the proof of Theorem 8.2.8. The unramified coefficient has arithmetic Frobenius $\alpha_a\alpha_b$, and the cyclotomic argument of the rank-one regulator is $j-1-k'=1$. The possible pole at argument $-1$ does not occur. In the normalizations of 8.2.8 the Euler multiplier is
$$
     \frac{1-p/(\alpha_a\alpha_b)}{1-\alpha_a\alpha_b/p^2},
$$
with factorial $1!$ and the Bloch–Kato dual exponential. This also follows directly from the rank-one specialization with cyclotomic argument $1$, since $p^{j}/(\alpha_a\beta_{g_0})=p/(\alpha_a\alpha_b)$ and $\beta_{g_0}=\alpha_b/p$. Both factors are nonzero by their $p$-adic valuations. The nontrivial negative Hodge–Tate line has $H_f^1=0$ and its dual exponential is injective, as in #55 R8/R10. Thus vanishing of the scalar at the point shows vanishing of the angular localization in the singular quotient and hence of the specialized global angular class by #55 R8. This use of the general rank-one regulator avoids invoking the classical-only labeled specializations in the statement of KLZ 8.2.8.

In the characteristic-zero local cyclotomic ring $R=\mathbf Q_p[[X]]$, $X=(1+p)^j-1$, the coefficient sequence modulo $X$ now shows that the projected global class is divisible by $X$. Global $H^0$ of the central angular summand vanishes by its nontrivial CM characters, so division is unique. The derivative cannot vanish at the center: otherwise the same exact sequence would give divisibility by $X^2$, contrary to the simple zero of its regular linear Perrin–Riou reading. Dividing by $C_c(j)$ instead of $X$ changes only a unit of $R$. The resulting nonzero class is therefore a nonzero multiple of the normalized $z_p$ since the two-dimensional angular summand has one-dimensional global relaxed $H^1$ by #55 R8. The critical differential operator (1), the exact full-level analytic comparison (2), and the two-source global Euler-system family are all retained. A comparison of tame anticyclotomic ray derivatives with the Kato Euler family, and a constraint involving the two true original $J_d$ point coordinates, do not follow from this central proportionality.

Primary sources: [Loeffler, *A Note on $p$-adic Rankin–Selberg $L$-functions*, Lemma 3.2 and §§4–6](https://doi.org/10.4153/CMB-2017-047-9) ([author's PDF](https://wrap.warwick.ac.uk/id/eprint/90275/13/WRAP-note-Rankin-Selberg-L-functions-Loeffler-2017.pdf)); [Kings–Loeffler–Zerbes, *Rankin–Eisenstein classes and explicit reciprocity laws*, §§7.2–7.7, 8.1–8.2, Proposition 10.1.1 and Theorem 10.2.2](https://doi.org/10.4310/CJM.2017.v5.n1.a1). The newform, singular local lattice and nonzero comparison value are the fixed #55 R2/R8 and #17 R20/R22 inputs. The critical-slope specialization of both original **weight-two** families is not used as a substitute for this weight-zero ordinary companion.


## Source and normalization checks

The root read the full local and global argument, the actual original-value calculation in #17 R20/R22, and [#55 R8](../../Astra-ShaPair-83a984dc-20261204/results/R8-integral-angular-kato-detector-and-original-compact-cups.md). The primary checks are Loeffler’s published 2017 Lemma 3.2, the two full-level formulas in §4, Theorem 6.1 and Corollary 6.2, and Kings–Loeffler–Zerbes (2017), §§7.2–7.7, Theorem 8.2.3 with the twist used in the proof of 8.2.8, Proposition 10.1.1 and Theorem 10.2.2. In particular, the derivative slices allow $\tau=0$, as seen in the actual PDF inequalities; no claim rests on an OCR rendering of $\geq$ as $>$.

The November 2023 correction in [KLZ, arXiv:1503.02888v6, §13](https://arxiv.org/pdf/1503.02888) was also checked. A cuspidal branch alone gives the parabolic comparison only over its fraction field. Here both residual induced representations are irreducible, so the two families are non-Eisenstein and this discrepancy vanishes. The corrected first congruence module remains regular at every arithmetic first-form point; its localization at the fixed $f_a$ is the unit ideal. The correction to the proof of Proposition 10.1.1 concerns that first module and does not change the second functional’s canonical isomorphism. The corrected tensor ring in §10.2 is the one used above. This result asserts nonzero proportionality over $\mathbf Q_p$, with no assertion that the comparison scalar is a $p$-unit or that it is independent of an auxiliary ray conductor.
