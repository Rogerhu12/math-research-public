# R3051 — One fixed old weight-one cusp form removes every power-residue restriction from the horizontal Dirichlet-twist formula for the native derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-fixed-old-weight-one-cusp-form-removes-every-power-residue-restriction-from-the-horizontal-dirichlet-twist-formula-for-the-native-derivative.md)。以下保留全部证明正文。

# One fixed old weight-one cusp form removes every power-residue restriction from the horizontal Dirichlet-twist formula for the native derivative

Use the curve $A:y^2=x^3+225$, the Artin form $g=\theta(\Omega)$ and its original toric test on $B:y^2=x^3+2025$. Let $p$ be a sufficiently large study prime of either splitting type, $q$ a good regular split conductor, $N=p^b\mid q-1$, and $\lambda:\mathbf F_q^\times\to\mathbf Z/N$ the angular logarithm. The [two-horizontal-edge identity](../notes/2026-12-13-the-complete-original-angular-derivative-as-a-difference-of-two-horizontal-values-of-a-rational-dirichlet-logarithmic-twist.md) in separate period bases has correction terms given by logarithms of a finite set of old elements. They can all be removed at **every** such conductor, without choosing the residues of those elements. As usual finitely many fixed old bad primes are excluded.

There is a single old full level $m$, a fixed old weight-one cusp form $F$ with algebraic coefficients on that level, and a fixed marked old CM base with complex period ratio $w\in K=\mathbf Q(\sqrt{-3})$. Given $q$, change the old marking of $F$ by the single matrix $\operatorname{diag}(1,q\bmod m)$ in the basis specified below. Write $F_{[q]}$ for this component. These belong to a fixed finite list, and on $q\equiv1\bmod m$ the form is always the original $F$. If the Fourier expansion at this full-level cusp is $\sum_{n\ge1}c_n\exp(2\pi i n w'/m)$, then $D_\lambda^{(m)}F_{[q]}$ has coefficients $c_n\lambda(n)$ for $q\nmid n$ and zero otherwise, modulo $N$.

Write $u=-w/m\bmod\mathfrak q$, $v=-\bar w/m\bmod\mathfrak q$ for the two distinct marked horizontal indices. Denote by $H_h$ normalized weight-one evaluation at $(w+mh)/q$ in the common base period, including the first-edge factor $1/q$. Then the true complete original coefficient has the following exact formula in the study ring modulo $N$:
$$
       \sum_{i\in C_N} i\,b_i
              = H_u(D_\lambda^{(m)}F_{[q]})
                 -H_v(D_\lambda^{(m)}F_{[q]}).                          \tag{1}
$$
The $b_i$ include every full angular label over $i$, and each finite-line evaluation carries its original multiplicity. Orienting both sides oppositely changes the common sign. In particular, for either splitting type, finiteness of the whole usual $p$-primary is equivalent to nonzero (1) at some depth and conductor. In the finite case the exact usual half-length is attained at every sufficiently large fixed depth on a positive-density set of $q$, with the same alternatives for these two horizontal values as for the original coefficient. This uses the [integral additive trace and its native attainment](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md).

## Assembling the old test before choosing a period basis

Take one of the fixed CM curves as base and represent all of the old toric summands by fixed isogenies from this base. The original first-edge construction attaches a common $q$-line on the base and transports it through each of the old isogenies. If necessary one first dominates all fixed old sources by one CM curve. Factoring off a scalar multiplication does not change a projective $q$-line. Choose $m$ so that its full marked torsion specifies the finite old kernels and the transported level points of every original summand. The individual quotient maps are now maps from the full-level modular curve to the modular curve on which $g$ is evaluated. Transport of the differential by the old isogeny defines its pullback as a weight-one section. Let $F$ be the sum of these pullbacks with exactly the original old toric coefficients and differential calibrations. These are algebraic modular forms. Each is cuspidal since a finite isogeny degeneration maps a cusp to a cusp. This is the one-factor version of [the fixed physical product construction](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md).

Consequently $F$ evaluated on a single transported $q$-line gives the full old toric evaluation for that physical line before quotienting the angular label. Under the two horizontal ideals separately the old toric functional is multiplied by the respective CM character. Its empty Artin period is zero. Thus **both horizontal evaluations of $F$ are zero separately**, exactly in characteristic zero. The sum of all the descending evaluations is also zero by the original vanishing augmentation. All these assertions hold at the same fixed old CM source; no comparison of logarithms across different old period bases remains.

## Constant old marking on all finite lines

Choose the period basis $\omega,\omega w$ on this one old curve. Absorb the identification of its fixed old marking with the resulting canonical full basis into the fixed component of $F$. In the finite chart parameterize a physical $q$-line by $\omega(w+mh)/q$ with $h\in\mathbf F_q$. This is permissible because $m$ is a $q$-unit. In the quotient, the period basis is $\omega,\omega w'$ with $w'=(w+mh)/q$. The images of the original two full-level points are
$$
       \omega/m,\qquad
       \omega w/m=q\omega w'/m-h\omega.
$$
The last summand is a period. Thus the old marking is exactly the indicated change by $\operatorname{diag}(1,q\bmod m)$ at every finite $h$, including the two horizontal points. This is why no coefficient of $F_{[q]}$ depends on the particular descending line. Changing a representative $h$ by $q$ changes $w'$ by $m$, a full-level period. The differential transported from the base is the same in this uniformization for every finite $h$.

The split ratio at a finite descending line is a fixed multiple of $(h-u)/(h-v)$, with the fixed multiple equal to the ratio for the infinity line. Its logarithm is one common shift in the whole angular table. It disappears on summation because the descending augmentation is zero. Hence we may take infinity as the zero angular index. It then has weight zero, while the relative logarithm on the other descending lines is $\lambda((h-u)/(h-v))$. Taking the complete fiber sum agrees with assigning these weights to all physical lines before their angular projection.

## Horizontal difference with no remaining old terms

Set $\lambda(0)=0$, $d=\lambda(u-v)$ and $\zeta=\exp(2\pi i/q)$. On the finite chart the logarithmic weight extended by zero at the omitted horizontal labels is $\lambda(h-u)-\lambda(h-v)+d(1_{h=u}-1_{h=v})$. Its finite Fourier coefficients at $q\nmid n$ are
$$
   (\zeta^{nu}-\zeta^{nv})
        \left(\lambda(n)+d+\sum_t\lambda(t)\zeta^t\right).
$$
At $q\mid n$ they are zero. For an integer-valued periodic lift $L$ with $L(0)=0$, a characteristic-zero representative of the twist in (1) is
$$
       \frac1q\sum_{h\bmod q}\left(\sum_{n\bmod q}
                          L(n)\zeta^{-hn}\right)F_{[q]}(w'+mh/q).
$$
This has the asserted rational-index Fourier twist in the parameter $\exp(2\pi i w'/m)$. At either horizontal point the translation $mh/q$ changes the original line index by $h$. Thus the finite transform is directly an identity among algebraic weight-one evaluations after old differential normalization. All Fourier denominators are powers of $q$, which is a unit at the study place. This also verifies the identity modulo $p^b$ for every lift $L$.

The two terms $d$ and $\sum_t\lambda(t)\zeta^t$ multiply the difference of the two *untwisted* horizontal values of this one $F_{[q]}$. Both values are zero by the separate horizontal action proved above. This proves (1). It leaves one genuine nonvanishing requirement, the difference of these two evaluations of a rational Dirichlet logarithmic twist at infinitely many distinct study primes.
