# The entire native Serre source in one fixed family of marked logarithmic germs

Retain the original $j=1,3$ markings, the prime-to-$p$ canonical lifts and the normalization of [R1236 (14)–(17)](../results/R1236-the-relative-primitive-and-the-complete-fixed-vector-extension-source.md). Write $d=222$, $T=T_b$, $e_T=-w_j(b)^{-1}$. There is an exact identity **on the whole marked deformation** before the two divided operators. On its central fibre this gives
$$
 \sum_T e_T W(T,a_T)=
 -\frac1{6d^2}\left.
   \mathscr S^2 L_H^{\,2}D^{p-2}
      \sum_T e_T\log \Xi_{T,a,b}(Z)\right|_{a=0,b=1,\,Z=O}
                                                    \pmod p.          \tag{1}
$$
Here $L_H=(D^p-HD)/p$ acts on scalars, $H=[X^{p-1}](X^3+aX+b)^{(p-1)/2}$ is the same integral Hasse lift as in R1236, and $\mathscr S$ is its Serre field on the marked family. $Z$ is the variable near the relative zero section. One first forms the indicated characteristic-zero derivatives and divisions. The two scalar divisions in (1) act on the $D^{p-2}$ derivative of the logarithmic sum; this is an integral germ by the identity below. The equality of the two characteristic-zero sides before reduction has the same normalizations. The central individual units are exactly the [ones in the nonzero complete division-slope logarithms](2026-12-07-full-fourier-support-and-a-nontorsion-unit-on-the-native-division-slopes.md).

## The marked rational function in the relative family

Near $(a,b)=(0,1)$ in the universal short model $y^2=x^3+ax+b$, lift the original nonzero point $R=(0,1)$ of $E[\sqrt{-3}]$ as a section of $E[3]$ by étaleness. Its inverse has the same $x$-coordinate. Put $r=x(R)$ on this marked étale chart. Define on the relative curve
$$
 f_{d,a,b}=\frac{\psi_{d,a,b}^2}{(x-r)^{d^2}},\qquad
 \Xi_{T,a,b}(Z)=\frac{f_{d,a,b}(Z+T)}{f_{d,a,b}(Z)}.               \tag{2}
$$
All fixed conductor points and their additive second-kind coordinates move as genuine $d$-torsion sections. The affine coordinate $r$ is part of the formula even though $r=0$ on the central fibre. In the slice $a=t,b=1$, the three-division equation is
$$
       3r^4+6t r^2+12r-t^2=0,\qquad r=t^2/12+O(t^5).
$$
In particular keeping $x$ in place of $x-r$ would change the second relative derivative.

On the entire chart the divisor of $f_{d,a,b}$ is $2\sum_{A\in E[d]}(A)-d^2((R)+(-R))$. Consequently
$$
 \operatorname{div}(\Xi_{T,a,b})=
    d^2\big((R)+(-R)-(R-T)-(-R-T)\big).
$$
The units in (2) are regular and nonzero at $Z=O$: their value there is $(D\psi_d(T)/d)^2/(x(T)-r)^{d^2}$. For good $p\nmid6d$, derivatives of their local logarithms agree with the rational logarithmic derivatives. No choice of additive logarithm constant affects (1).

There is a full relative identity
$$
 D^2\log\Xi_{T,a,b}(Z)=d^2\left(
 x(Z+T-R)+x(Z+T+R)-x(Z-R)-x(Z+R)\right).                         \tag{3}
$$
Indeed on any smooth complex fibre the logarithmic second derivative of an elliptic function of divisor $\sum n_A(A)$ equals $-\sum n_A x(Z-A)$ plus a constant, since $x$ has leading part $z^{-2}$ in the invariant logarithm. Apply this first to $f_{d,a,b}$ and subtract its value at $Z$ from its translate at $Z+T$. The additive constant cancels, and multiplication by $T$ in the translation permutes the whole $d$-division sum. This proves (3) in characteristic zero on each fibre, hence as an identity of rational functions on the relative chart.

## The actual character cancels the complete three-torsion trace

The group that specializes to $E[\delta]$ is the cyclic étale group $\{0,R,-R\}$ in this deformation; no CM endomorphism of the varying elliptic curve is required. For a fixed pair of prime-to-three labels in the original $2\delta\cdot37$-marked source write $T=T'+sR$, $s=\pm1$. The two primitive local residues carry opposite weights $e_{T'+R}=-e_{T'-R}$. Indeed the finite character of the untwisted $E:y^2=x^3+1$ on the $\delta$-component of its conductor $2\delta$ is the nontrivial character of $(\mathcal O/\delta)^\times$. Equivalently evaluate on the global unit $-1$: its dyadic component is $1$, and the finite CM factor must cancel the infinity type of index one. The sextic twist by $37$ has trivial local twisting character at $3$, since $37$ is a sixth power in $\mathbf Q_3$ (it lies in $1+9\mathbf Z_3$). Thus this sign holds for each $j=1,3$. It remains the same on the étale marked deformation.

The function $\sum_{A=0,R,-R}x(Z+T+A)$ depends only on $T$ modulo this subgroup. Hence its whole weighted sum vanishes by the two actual primitive local signs. Also $\sum_Te_T=0$. It follows from (3) that
$$
      D^2\sum_T e_T\log\Xi_{T,a,b}(Z)
             =-d^2\sum_T e_T x(Z+T) .                              \tag{4}
$$
This equality holds on the deformation, so its Serre derivatives include the true motion of the marks and of the order-three pole divisor.

## The two native divided operations

Let $U=\widehat L^{\,2}\widehat D^{p-4}$ with $\widehat L=(\widehat D^p-H\widehat D-(\mathscr S H)\partial_u)/p$. For scalars this restricts to $L_H^2 D^{p-4}$. The vector fields respect translations, and $\mathscr S$ transports the actual torsion sections. At $(a,b)=(0,1)$, $\mathscr S^2x=6(y+xu)^2$. Furthermore
$$
       [\mathscr S,U]=0,\qquad
       [\mathscr S,[\mathscr S,U]]g=0
$$
on this fibre for any scalar $g$. In the characteristic-zero computation of R1236 (15)–(16), the commutators with $\widehat D,\widehat L$ vanish on the central fibre; their first Serre derivatives have a vertical derivative as the rightmost non-scalar factor on any word applied to $g$. Since every such fibre word on a scalar remains scalar, that derivative kills it. The calculation is local and applies equally to fixed translates on the marked chart. Therefore at the central identity
$$
  \sum_T e_T W(T,a_T)
    =\tfrac16 U\mathscr S^2\sum_T e_T x(Z+T)
    =\tfrac16\mathscr S^2 L_H^2D^{p-4}\sum_T e_T x(Z+T).
$$
Substitute the actual relative equality (4). This proves (1) without differentiating an equality confined to the CM fibre. For the original inert coefficient one multiplies (1) by the factor $6p^2/(3p-1)!$ in R1236 (17), with $h_{3,j}^{1/p}/C_p^2$ on the left in that normalization.

At $Z=O$ the individual central $\Xi_T$ are exactly $\xi_T$ from the division-unit note. The bare sum $\sum_T e_T\log\xi_T$ vanishes by $T\mapsto-T$, even on the family, since $\psi_d^2$ and $x-r$ are even. The nonzero quadratic-coefficient sum instead contains the additional native weights $a_T\sigma(x_T)$. Formula (1) retains the full differentiated logarithmic germs, and leaves their native marked value at infinitely many primes undetermined.
