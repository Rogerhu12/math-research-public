# R3043 — A fixed comparison prime recovers all original angular coefficients with one integral denominator for every conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-fixed-comparison-prime-recovers-all-original-angular-coefficients-with-one-integral-denominator-for-every-conductor.md)。以下保留全部证明正文。

# A fixed comparison prime recovers all original angular coefficients with one integral denominator for every conductor

Keep the true complete Artin–Eisenstein correlation of the [mixed old CM trace](../notes/2026-12-13-one-rational-mixed-trace-with-no-conductor-denominator-and-the-exact-linear-index-of-every-regular-order-prime.md). Choose **once** a good split prime $\ell=\rho\bar\rho$, with a marked generator equal to one on the original finite old toric markings. This is possible by the prime ideal theorem in ray classes. For every good split conductor $q\ne\ell$, let $T$ be the full $D_q=\mathbf F_q^\times/\mu_3$ table or its fiber-sum projection to any cyclic quotient. Use additive coordinates, let $s$ be the image of the physical slope $\rho/\bar\rho$, and let $zT_i=T_{i+s}$. There is no restriction on $s$ or on its order.

The same single classical $U_\ell$ acting on lifts at the two horizontal markings of this same prime gives, by differences of returns of forms with **equal initial CM evaluations**, the two entire actual tables
$$
             L_+=-(\bar\rho-z)^2T,\qquad
             L_-=-(\rho-z^{-1})^2T.                                    \tag{1}
$$
Finite integral combinations of their translates by fixed powers of the physical slope recover $(\ell-1)^3T$ at every conductor. In particular the denominator to recover $T$ exactly is a single fixed rational integer, independent of the study prime, depth, conductor and angular quotient. One can make this recovery for every prescribed coefficient or take any desired sum afterwards. The norm of the fixed scalar and the number of translations also do not grow with the conductor.

For the complete integer-index moment $W=\sum_{i=0}^{N-1}iT_i$ at a quotient of order $N$, the two uniform returned differences satisfy
$$
  \sum_i i(L_+)_i\equiv-(\bar\rho-1)^2 W,\qquad
  \sum_i i(L_-)_i\equiv-(\rho-1)^2 W\pmod N.                           \tag{2}
$$
Thus at all large study primes these *complete* returned moments retain the original native first coefficient to its full precision. This uniform calculation also bounds the cost of recovering the individual coefficients when the native first coefficient vanishes.

## Moving the old label without varying the comparison prime

We detail why the comparison prime can be fixed before choosing a conductor or a slope representative. The [physical fixed-slope product construction](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md) realizes a full label $i$ by a finite weighted list of products $g_i e_i$. Here $g_i,e_i$ are weight-one pullbacks from the original cuspidal Artin and Eisenstein tests. The linear functional sums over the common descending $q$-line with weight $1/q$, the three relative unit lifts, and the original old CM summands. Choose each auxiliary isogeny realizing a full label to have degree prime to $q\ell$ and to the initial old marking. Indeed choose a generator with the prescribed ratio of unit residues at the two primes over $q$ and residue one at the primes over $\ell$ and the old excluded primes. For a quotient first do this on the full group and sum every label in the required fibers. The same finite list for all labels can be put on one common old level prime to $q\ell$. This old level used to represent all labels can grow with $q$.

An extra marking that records the kernel of an auxiliary CM isogeny need not be pointwise fixed by multiplication by $\rho$. Its kernel is $\mathcal O_K$-stable, and $\rho$ acts invertibly on it since the isogeny is prime to $\ell$. Consequently transport of this kernel gives the same quotient, and on the target the transported endomorphism is again multiplication by $\rho$. The target's original old level is fixed by $\rho\equiv1$ on the original marking. The same argument applies to the common relative unit and the fixed CM identification of the two bases. Fixed old maps and additional fixed old marked torsion can all be included when choosing the initial modulus for $\rho$. Thus evaluation of a pulled-back form uses only the preserved kernel and its target marking, even if one has used an auxiliary full level to represent this data.

The good local Hecke relation at $\ell$ for the Eisenstein form also survives all these old pullbacks. To see this without imposing $\ell\equiv1$ at every varying auxiliary level, regard such a pullback as a prime-to-$\ell$ degeneracy of the original form and, if needed, pull it back again to the common full level. Double cosets supported at $\ell$ commute with the adelic right translations supported away from $\ell$. The local representation and spherical Hecke roots are unchanged. In particular the two roots of the split weight-one Eisenstein vector are $1,1$. Equivalently the sum over the $\ell$-neighbors can be taken before the coprime old quotient, and the central character in the good-prime recurrence is that of the original Eisenstein vector. The adelic convention keeps the compatible component of the level marking in both degeneracies.

## The two orientations of the one-step return

At the marked horizontal edge for $(\rho)$ write $r=\bar\rho$, and use $Vf(w)=f(\ell w)$ in the classical Fourier normalization. Along this edge the scalar on a weight-one old evaluation is $\rho/\ell=1/r$. Indeed quotient evaluation on the differential pulling back to the given one has Tate expansion $\ell Vf$, while the CM horizontal endomorphism pulls back the differential by $\rho$. The moving $q$-line is additionally translated by $s$. Thus, starting with a product for full label $j$, moving just its Artin factor by $V$ gives $r^{-1}T_{j-s}$ after summing over the common $q$-line. Moving just its Eisenstein factor gives $r^{-1}T_{j+s}$, and moving both gives $r^{-2}T_j$. This follows by changing that common line by the permutation induced by $\rho$. It holds for the sum of the marked CM source evaluations defining the full label. It persists under complete fiber projection.

For each $i$ compare the following two weight-two cusp blocks, retaining in each case its own old list:
$$
             r(Vg_{i+s})e_{i+s},\qquad r^2(Vg_i)(Ve_i).
$$
Both initial total evaluations are exactly $T_i$. The same extra $\ell$-level is used in both. On the Fourier series $U((Vg)h)=g\,Uh$, $UVh=h$ and $Ue=2e-Ve$. Therefore the respective returns have evaluations
$$
                  2rT_{i+s}-T_{i+2s},\qquad r^2T_i .
$$
This proves the first formula (1). Evaluating the same local construction at the opposite horizontal edge exchanges $\rho$ and $\bar\rho$ and sends $s$ to $-s$. This proves the second formula. One may work everywhere in the full table and only then project, so the representative for $i+s$ introduces no discarded fibers. When the angle is zero this recovers the [one-prime scalar comparison](../notes/2026-12-13-one-comparison-prime-and-one-hecke-return-separate-every-label-of-the-exact-original-cm-linear-moment.md).

## Uniform integral reconstruction

In the Laurent polynomial ring over $\mathcal O_K$ put
$$
                A=\rho(\bar\rho-z),\qquad B=\rho z-1 .
$$
Since $A+B=\ell-1$, the binomial identity gives
$$
       (\ell-1)^3=A^2(A+3B)+B^2(3A+B).
$$
Here $A^2T=-\rho^2L_+$ and $B^2T=-z^2L_-$. Consequently
$$
       (\ell-1)^3T=-\rho^2(A+3B)L_+-z^2(3A+B)L_- .                   \tag{3}
$$
The coefficients on the right are fixed algebraic integers and the powers of $z$ are among $0,1,2,3$. This is an identity even before taking any study residue or specifying the order of $z$. It proves the claimed uniform reconstruction.

Finally $\sum_iT_i=0$ in characteristic zero by the zero augmentation of the original Artin test. Hence each translate of $T$ has first integer-index moment congruent to $W$ modulo the order $N$. Applying this to (1) proves (2). For a regular study prime and a $p$-power angular quotient, the [original mixed denominator formula](../notes/2026-12-13-one-rational-mixed-trace-with-no-conductor-denominator-and-the-exact-linear-index-of-every-regular-order-prime.md) identifies the valuation of this moment with the genuine native reading. Equations (2) and (3) transfer that reading through fixed comparison operators. Their invertibility does not establish its nonvanishing.
