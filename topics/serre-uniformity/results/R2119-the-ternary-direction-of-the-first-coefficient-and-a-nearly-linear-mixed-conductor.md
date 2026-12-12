# The ternary direction of the first coefficient and a nearly linear mixed conductor

**Theorem (proved).** Let $E/\mathbf Q$ be a non-CM actual nonsplit normalizer pair at $p>37$ with Cartan field $K=\mathbf Q(\sqrt{-3})$. Let $\eta$ be either cubic direction of the action over $K$ on the three partitions into pairs of the four cyclic subgroups of order three. This may be the trivial Galois character. The resolvent field over $K$ is $K(\sqrt[3]{J})$, $J=j(E)$, by [R1940 §3](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md). Take a character $\psi$ of the actual projective rotation group of order $d\ge(p+1)/6$. Use either
$$
                    \theta=\eta\psi,\qquad
                    \theta=\beta\eta\psi ,
$$
where the second choice requires the $S_3$ field $\mathbf Q(E[2])$ to have quadratic subfield $K$, and $\beta$ is either of its two cubic directions over $K$. Suppose $\theta$ is unramified at three. For large $p$ write $pc$ for its primitive ring conductor. With absolute constants,
$$
                        c\gg\frac{p}{\log^2 p\,\log\log(9p)}.         \tag{1}
$$
This holds with arbitrary initial denominator, with no condition on the two-adic angles or on the inertia index at $p$. More precisely for $h_c=\#\operatorname{Pic}(\mathcal O_c)$,
$$
          h_c\le c_0p,\quad c\le c_0p
          \quad\Longrightarrow\quad J\in\mathbf Z,\quad
          1+h(J)\ll p^2\log p\max\{\sqrt{h_c/p},c/p\}               \tag{2}
$$
for a sufficiently small absolute $c_0$. In contrast to the earlier $p^{3/4-o(1)}$ all-denominator range of [R2081 B, first row](R2081-the-true-dyadic-sign-and-full-relative-three-primary-rotation.md), large angles here will allow a single primitive principal-series orbit at the finite and infinite places.

## 1. Isolating a specified ternary frequency

In [simultaneous primitive detection](R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction.md) put $m=p-1$. When $3\mid d$, fix a character $\kappa$ of order $d$ and prescribe either nonzero residue $a_0$ modulo three for the exponent in $\kappa^a$. Among primitive $\alpha$ and primitive $a$ with $a\equiv a_0\bmod3$, the sums
$$
       \sum_r\alpha(r^2-u)\kappa^a([r+\tau])\zeta^r
$$
still have a nonzero member in every characteristic $\ell>p+1$ and one of absolute value $\gg p^{-1}$ over $\mathbf C$, for every primitive $p$th root $\zeta$ and large $p$.

Indeed replace the factor $1-R_h$ belonging to three in the second group by the three-term Fourier operator on $\langle h\rangle$ with coefficients $1,\kappa^{a_0}(h),\kappa^{2a_0}(h)$, using $R_h f(x)=f(xh)$ and the positive character transform. This retains the prescribed restriction. The shift count grows by $3/2$, and the ratio fibre bound from that proof still leaves an isolated point since $(p+1)/d\le6$. Its transformed value under the difference operators has absolute value one over $\mathbf C$. By Fourier inversion and the triangle inequality the maximum retained coefficient is at least the reciprocal of the number of shifts, which is $p^{-o(1)}$. This proves both assertions. If $3\nmid d$, any primitive exponent modulo $d$ can be lifted to a unit modulo $3d$ with prescribed nonzero residue modulo three.

## 2. Nonzero systems and one shift

The three low actions used here factor through generalized dihedral groups over $K$ (including a possible trivial rotation), so the same transfer as in [the relative cubic theorem](R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md) gives a ring character. The product of the low cubic factors has order dividing three. The projective inertia index at $p$ is at most three, hence the angular order is at least $d/9$. In particular $p$ occurs with exponent one. All unit powers modulo $m'=\operatorname{lcm}(3,d)$ of $\theta$ have the same conductor. Assume the size conditions of (2). The [ternary period theorem](R2119-marked-periods-at-the-ramified-ternary-quotient-with-a-large-p-angle.md) gives
$$
                  t\gg\min\{\sqrt{p/h_c},p/c\}
$$
good joint systems at **each** of these powers and each primitive $\alpha$ of order $p-1$. Its local index $B$ is bounded by $54$, its $A$ is one and $p$ is inert in $K$. The floors are absorbed by making $c_0$ sufficiently small. Goodness is the vanishing in (1) of that theorem over the compositum $L$ of the rotation and the low fields in use.

Take $X=X_0(9p^2)$ with middle-curve ordered pairs at three and $p$. For an ordered pair of distinct three-lines $D_1,D_2$, let $u_D$ be the label of the partition with these two lines in one part. Assign the three distinct cube roots to the partitions so that the labels transform under $G_K$ by $\eta$, even if the action is trivial. Let $v_C$ label the $p$-lines by the rotation $\psi$. Without the binary factor use the point with markings $(D_1,D_2,C,bC)$ on $E$, for $1\ne b\in T$. With the binary factor also vary a binary line $B$ with label $w_B$ transforming by $\beta$, and use the same markings transported to $E/B$ by the quotient isogeny. In the first case omit $B$ and put $w_B=1$.

For each $b$ sum the marked points minus $[\infty]$ in coordinate $j$ of $J_X^{m'}$ according to
$$
                           w_B u_D v_C=\zeta_{m'}^j.
$$
The resulting integral vector is defined over $L$ and its $a$-coordinate under the cyclic shift has point character $\theta^{-a}$. The constant subtraction drops out in primitive coordinates. The [single-label construction](R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md) gives the integral operator killing bad coordinates with log norm $O((p/t)\log p)$ here as follows. Use the full marking projector to the ternary cuspidal type and the orbit of the primitive principal series. At three the split torus fixes one line in the partition type, since its nonidentity element is a transposition of the partitions. There are no old systems in this block. Both bad Euler factors are one, and twisting the $p$-inducing character off gives level $9p$ and fixed nebentypus, so there are $O(p)$ systems per type. The Sturm matrix up to $O(p^2)$ and the primitive shift Vandermonde matrix therefore give the independent columns of [the shift argument, §2](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md), with the same good proportion $\gg t/p$. Its integer box proof applies. Since $p\equiv2\bmod3$, $m'\mid p+1$ and the action on the primitive shift exponent and the type can be prescribed independently. Thus a surviving system exists at each pair.

## 3. The physical ternary coefficient

Use $x=q_E^{1/(3p)}$ in the first construction and $x=q_E^{1/(6p)}$ in the second. In the first construction take the full marking with first line generated by $q_E^{1/l}$ and second multiplicative at each of $l=3,p$. The cyclic quotient has multiplicative kernel on the source with parameter $x$, so the first coefficient in $dx/x$ is one. As in [the primitive local calculation](R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch.md), the functional factors through the indicated tensor of finite types. Both types have multiplicity one in the ordered-pair modules by the split torus dimension, the group orders are invertible at all true poles, and the functional is nonzero after reduction. The two unipotents act by the physical nontrivial additive characters, fixed by the coordinate.

On the three-side there are four ordered pairs per partition. The submodule of vectors constant on each fibre contains exactly the trivial and the partition type. The vector of weights $u_D^a$ lies in the latter. The two choices modulo three give the two distinct unipotent eigenlines since a unipotent three-cycle permutes the partitions cyclically. Exactly **one** is seen by the first coefficient, independent of the system. Its pairing is a unit in the finite calculation and bounded below absolutely in the unitary calculation: it spans that eigenline integrally away from $2,3$ and has squared norm twelve in the permutation norm. This uses the nonzero functional on the type, with its normalization fixed by the multiplicative chart above. On the $p$-side the sums over $C$ for all $b$ span the projected torus line as in the primitive local calculation. At the complex place Schur orthogonality gives the same polynomial projection bound as in [the ordered-pair height proof, §3](R2119-a-power-exclusion-for-the-ramified-binary-cubic-product-with-variable-base-order.md).

With the binary quotient, first take $B=\langle q_E^{1/2}\rangle$. Its target parameter is $q_E^{1/2}$ and the transported prime-to-two markings differ by fixed invertible marking changes. Thus we have the same first coefficient test in $x$, with a possibly different physical additive character. The other finite binary line contributes its negative before weighting: the full marking translation by the nontrivial binary unipotent interchanges the two lines, fixes the other markings, and sends $x$ to $-x$. The multiplicative binary quotient starts at order four. The resulting factor is a difference of distinct cube roots raised individually to $a$, a unit at the true poles and of magnitude $\sqrt3$. It imposes no additional choice of $a\bmod3$.

## 4. The two logarithms

At a pole $\ell$, $v_\ell(x)\ge1/6$ by Tate and $p\mid-v_\ell(J)$. Integrality of the differentials and $(n-1)/6>v_\ell(n)$ for $n\ge2$ and $\ell>p+1$ give the first-term test on the primitive. Subtract the actual cusps in each coordinate. The acted-on vector is torsion by the good systems and Manin–Drinfeld, so the logarithm vanishes. By §3 all the sums in §1 for the visible residue of $a$ would then vanish in the same residue field, a contradiction.

At infinity the torsion and cusps are killed by the same two inert Frobenius operators as for the relative cubic theorem: impose $l\equiv1\bmod p^2$ and $l\equiv-1\bmod9$ at two distinct polynomial-sized primes by Linnik. Frobenius squares to one on $L$ and on the cusp field. The full chart estimates on the paths and the nonzero period lower bound apply at $9p^2$ with full level $3p$ or $6p$ on the source, all degrees polynomial. In particular composing with the binary quotient gives a map of these modular curves, with the target level structures transported by the prime-to-$3p$ isogeny. If $-\log|x|>C(p/t)\log p$, all acted-on integrals vanish as vectors by [the shift proof, §3](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md). But §§1 and 3 supply a surviving first coefficient of magnitude at least $p^{-O(1)}$ at this very cusp, excluding simultaneous vanishing by the $O(p^{O(1)}|x|^2)$ tail estimate. This proves (2).

Finally $1+h(J)\gg p^2$ for integral $J$ by [R2065](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md). As $h_c\ll c\log\log(9c)$ by the order class number formula, (2) gives (1) whenever its size hypotheses hold, and their failure already implies (1).
