# R1082：两张真symplectic-frame上的完整首导

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**本条结论已核清，主目标未完成。** 全basis/common-scalar的Cartesian transfer仅除m=(q−1)/p单位，det分量及SL₂平方类精确给−½Σ_{ε=1,e}Σ(i−j)Iij(ε)。q≡3 mod4可取P±Q；两个θ完整一阶槽与389两箭头均保，原p有限平面不变。尚未给真三杯非零。

Use the full, faithfully projected $K=-43$ tripod comparison and $R1082$'s good-prime full-ray heads. In particular $E=389{\rm a}1$, $h=(p-1)/2$, $p\equiv3\bmod4$ inert in $K$, $a_p(E)\not\equiv0,\pm1\bmod p$, and exclude the same finitely many tame, congruence and marking primes. Use the balanced weights $k=p+1,l=m=h+2$, the same coefficient lattice, Gysin determinant tensor and residual identification $T/p=E[p]\otimes k$. Keep $q=\mathfrak q\bar{\mathfrak q}$ split with $q-1=mp$ and $p\nmid m$, and use the actual order-$p$ quotient $C$. Write $\delta:\mathbf F_q^\times\to\mathbf F_p$ for its additive index in the geometric diamond convention, so pulling the first test $b_i$ or the second test $c_j$ back by scalar $u$ changes its subscript by $+\delta(u)$. The first labels are those of the original $\mathfrak q$-head and the second those of the $\bar{\mathfrak q}$-head; their **difference** is the chosen ring-class label. Let $r$ satisfy the good-prime assumptions of $R1082$, including $r\equiv1\bmod q$, and work over $k_r=\mathbf F_{r^2}$ with the same common Tate factors. Let $a$ be a genuine invariant first-leg dual test. The same fixed tame regularization and both actual $389$-arrows are understood below. They may differ from each other; no interchange of the two CM factors is used.

Choose a primitive Weil value $\zeta_q\in k_r$ and let $Y^1$ be the full $q$-basis curve over the fixed lower fine modular curve with $e_q(P,Q)=\zeta_q$. The notation refers to this determinant component with all previously specified tame data, without taking an extra geometric connected-component factor. Write $\theta_P,\theta_Q$ for the maps to the two actual single-ray curves using their indicated markings, and $\lambda_d$ for the first map obtained from the genuine $q$-quotient by $\langle P+dQ\rangle$, for $d\in\mathbf F_q^\times$. On $Y^1$ define the arithmetic traces
$$
 I_{ij}(d)=\operatorname{tr}_{Y^1/k_r}
 \left\langle {\rm Det},\lambda_d^*a\smile\theta_P^*b_i\smile\theta_Q^*c_j\right\rangle.
$$
The invariant classes $a,b_i,c_j$ have the unique compact arithmetic lifts used in $R1082$. The pullbacks in this definition are taken *after* those lifts and preserve all the determinant and Tate factors. Use the same determinant-normalized convention on $\lambda_d$ as for $\pi_2$. An allowed fixed extension of the residue field to split a tame marking carries the original residue-degree trace in each term.

Take $\epsilon$ to be a nonsquare in $\ker\delta$. Such a representative exists because $p$ is odd: if $g$ generates $\mathbf F_q^\times$, then $g^p$ is a nonsquare of order $m$. Write $U_q(1)$ for the reduction of the augmentation of the integral tripod Euler factor computed using the actual ordered roots. Then
$$
 U_q(1)\,\langle a,b_q(\operatorname{Fr}_{r^2})\rangle
 =-\frac12\sum_{d_0\in\{1,\epsilon\}}\ 
    \sum_{i,j\in\mathbf F_p}(i-j)\, I_{ij}(d_0).
 \tag{1}
$$
Here the pairing denotes exactly the original good-prime contraction of $R1082$, with its common coefficient units. When $q\equiv3\bmod4$ one may take $\epsilon=-1$, so the only two physical isogeny kernels in this expression are $\langle P+Q\rangle$ and $\langle P-Q\rangle$. A different Artin convention must invert all indices simultaneously. We have not identified the traces for the two values of $d_0$.

For the proof let $Y^{\mathrm{full}}$ denote the union over all Weil values of the curve of bases, and $Y^{\mathrm{pb}}$ its quotient by common scalar multiplication. Let $\Pi$ be the common diamond covering of the two original single-ray curves to $W_q$. Pulling this covering back by the tripod morphism to $W_q$ gives exactly $Y^{\mathrm{full}}\to Y^{\mathrm{pb}}$. In particular the number of lifts of a projective basis is $q-1$, the common unit, and the covering is a fibre square, not the product of two independent generator fibres. For a fixed ray difference $s$, transfer of $b_s\boxtimes c_0$ on the two original curves has pullback $m\sum_i b_{i+s}\boxtimes c_i$. As in $R1082$, in geometric compact degree two the higher invariants contributing below degree two vanish (the two curve factors each have $H_c^0=0$). Thus this transfer divided by the **unit** $m$ is the actual dual ratio coefficient downstairs, with its original arithmetic lift. Now use the projection formula and base change for the preceding fibre square. The tripod derivative is
$$
 -\frac1m\sum_{s\in\mathbf F_p}s\,\operatorname{tr}_{Y^{\mathrm{full}}/k_r}
 \left\langle {\rm Det},\lambda_1^*a\smile\theta_P^*b_s\smile\theta_Q^*c_0\right\rangle.
$$
No descent by the degree $q-1$ is involved. The characteristic-zero full primitive ratio with its geometric index, the specialization long exact sequence, and the reduction of $N_C$ to $X^{p-1}$ identify it with the left side of (1). This uses the genuine Galois $T$ before extracting its residual first coefficient. In particular the residual class read is in precisely the same crystalline finite plane $\mathcal P$ at $K_p$ as $U_q(1)b_q$: at $p$ the original ring quotient splits, and the two low coefficients agree in cohomology there as well. Equivalently the ratio comparison takes place prior to localization; it neither replaces $\mathcal P$ by the ordinary Kummer plane nor projects away its other coordinate.

All determinant components are defined over $k_r$. The map $(P,Q)\mapsto(P,dQ)$ identifies $Y^1$ with the component of Weil value $\zeta_q^d$. Pushing the last trace onto this disjoint union gives
$$
 -\frac1m\sum_{d\in\mathbf F_q^\times}\sum_s s\, I_{s,\delta(d)}(d).
$$
On $Y^1$ the determinant-one change $(P,Q)\mapsto(uP,u^{-1}Q)$ is an automorphism over the same field and gives exactly
$$
 I_{ij}(d)= I_{i+\delta(u),\,j-\delta(u)}(d/u^2).
$$
It transports the first isogeny kernel, leaves its normalization unchanged, and changes only the indicated ray labels on the two marked legs. For each square class write $d=d_0u^2$. Its resulting two indices are $i=s+\delta(u)$ and $j=\delta(u)$ because $\delta(d_0)=0$. The ambiguity $u\mapsto -u$ has zero index. In a given square class each $j$ occurs $m/2$ times: the fibres of $\delta$ have size $m$, and $u,-u$ give the same $d$. Substitution gives (1), with the factor $1/2$ and both signs fixed. In particular the determinant of the two first-moment tests on each symplectic component is still $B_1\boxtimes C_0-B_0\boxtimes C_1$ in the notation of $R1082$; (1) does not set either summand to zero.

A $q$ on a unit-Euler-factor ray therefore allows the complete original first coefficient to be tested on these two explicit symplectic-frame Gysin correspondences. The traces are global arithmetic cup products of the full CM heads. Their nonvanishing for any such $q,r$ is not implied by the local unit or the frame count.


## Sources and prior proved inputs

The exact multiplier and the integral norm-ideal comparison are in [the tripod proof](R1082-projective-split-ray-tripod-and-primitive-euler-factor.md). The unique compact arithmetic lifts and the original invariant dual tests are those of [R1082](R1082-good-prime-full-ray-heads-and-poincare-divisor.md) and [good-prime detection](R1082-good-prime-detection-and-relative-density.md).
