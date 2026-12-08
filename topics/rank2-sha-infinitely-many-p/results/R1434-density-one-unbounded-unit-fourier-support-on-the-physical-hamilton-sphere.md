# R1434 — 真实Hamilton首层周期的单位傅里叶支撑在惯素中依密度趋无穷

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-physical-unit-fourier-coefficients-on-the-first-hamilton-sphere-at-a-density-one-set-of-inert-primes.md)。以下保留全部证明正文。

# Physical unit Fourier coefficients on the first Hamilton sphere at a density-one set of inert primes

Let $K=\mathbf Q(\sqrt{-3})$, $B=K+bK$, $b^2=-2$, $ba=\bar a b$. We use the fixed transfer of $E_{300}$ to $B^\times$, with the complete Hamilton vector $f$ for the pair $E_{225},E_{400}$. Let $h_0=2+3b$. Write $f_d$ for the translate of $f$ by $h_0^{-d}$ at $2,3,5$, spherical at the other finite places. The $f_d$ are exact adelic vectors and $f_{d+6}=f_d$. Use an algebraic normalization, common to all six, and a field of definition $L$ of their values. For any good inert prime $p$ the first sphere at the original vertex $o$ is a torsor under
$$
 T_p=\mathcal O_{K,p}^{\times}/(\mathbf Z_p^{\times}(1+p\mathcal O_{K,p}))
 \simeq \mu_{p+1}.
$$
The isomorphism uses $u\mapsto\bar u/u$; its inverse convention gives the same assertions. Fix any origin on this sphere, and put $F_{w,p}(t)=w(v_1(t))$ for each of the following three fixed vectors:
$$
 f_3,\qquad f_1,\qquad w_\Delta=f_1-f_5+f_3 .
\tag{1}
$$
All values lie in a single fixed finite subset $S$ of $L$, allowing all three vectors and all $p$. Indeed one evaluates the original three class functions on one fixed finite double quotient, of level independent of $p$, and they are spherical at $p$.

Fix a place above $p$ in a field containing $L$ and $\mu_{p+1}$. The Fourier coefficient of any $\chi:T_p\to\mu_{p+1}$ is
$$
 a_{w,p}(\chi)=\frac1{p+1}\sum_{t\in T_p}F_{w,p}(t)\chi(t)^{-1}.
\tag{2}
$$
For each integer $d\ge1$, the following holds on a set of relative density one among the rational inert primes: **each row in (1) has more than $d$ coefficients (2) that are units at the specified place**. For any prescribed integer $M_0\ge1$, one can simultaneously require, in each row, a unit coefficient whose character order does not divide $M_0$. These assertions hold at every place of algebraic normalization above each prime in the set, without requiring a common character across places or across rows. Changing the origin multiplies each coefficient by a root of unity. The pure row $f_3$ gives actual individual primitive toric periods of conductor exponent one at $p$, with its entire fixed old type. The other two rows have their indicated full old vectors.

## A rational rotation visible at the physical place

The fixed class value $C=f_2(o)=f_4(o)$ is nonzero and a unit outside finitely many primes, while $f(o)=0$. For $d=1,3,5$ the dyadic factor of $f_d$ is on the switched cubic line, and for even $d$ it is on the original line. The two characters are inverses on the residue $\mathbf F_4^\times$. All six vectors have trivial central character, and the quadratic norm twist does not affect their ratio on this subgroup. These statements follow from [the six old translates](../notes/2026-12-08-the-six-translates-on-the-hamilton-apartment-and-the-complete-even-and-odd-angular-tests.md) and [the two exact zero-rank values giving $C$](../notes/2026-12-08-the-nonzero-distance-two-hamilton-vertex-and-the-unit-augmentation-of-its-even-signed-measure.md).

Fix any even $M$ for the moment. Choose a prime element $u\in\mathcal O_K$ of rational prime norm $\ell\nmid 30M$ such that
$$
 u\equiv\omega\pmod {2^a},\qquad
 u\equiv1\pmod {3^a5^a},\qquad \ell\equiv1\pmod {24},
\tag{3}
$$
where $\omega$ is a primitive cube root, and $a$ is fixed sufficiently large for the three actual local types. There are infinitely many choices. The CRT unit residues specify a ray class of principal ideals with a generator in those residues. The prime ideal theorem in ray classes gives degree-one primes therein, and their positive integer norms agree with $1\bmod24$ by (3) with $a\ge3$. Discard the conjugates of previously chosen primes when specifying several choices. The fixed old operator $R(u^{\rm old})$ acts by a scalar $\xi_-$ on every odd $f_d$ and $\xi_+$ on every even $f_d$. Here $u^{\rm old}$ is the idele equal to $u$ just at the three old primes. The quotient $\zeta=\xi_+/\xi_-$ is a nontrivial cube root of unity, since only the dyadic residual character changes.

Suppose $p$ is large and inert, $p\ne\ell$, and $2p$ is a square in $\mathbf Z_\ell^\times$. In the [Brandt count for the prescribed six-column move](../notes/2026-12-08-a-positive-proportion-of-the-second-hamilton-sphere-and-the-closure-of-the-neighbour-tests.md) add a fixed projective principal congruence subgroup at $\ell$, and require the move $h$ to be scalar modulo $\ell^a$ there. Take an integral scalar of norm $2p$ locally at $\ell$. Thus every one-dimensional automorphic character in the fixed Brandt estimate still gives the main term with the same sign as the trivial character: the extra old component has the required reduced norm modulo squares and norms of the compact subgroup. All other old choices are exactly those of the original count. The bound $2\sqrt p$ on the cuspidal part at this fixed enlarged level gives $\gg_u p$ distinct first directions $h_p o$, represented by rational $h$ of norm $2p$. At $2,3,5$ their outside inverse translates act on every column as $\epsilon_p$ times the translate by $h_0^{-1}$, $\epsilon_p=\pm1$. At the good places different from $p$ they are projectively integral. The implicit constant and the sufficiently-large threshold in this application may depend on the fixed extra level.

Both $h$ and $h'=uhu^{-1}$ are projectively integral at all good places different from $p$. At $\ell$ the two eigenvalues of $u$ on the split torus have valuations zero and one; conjugation carries the chosen principal congruence subgroup into the vertex stabilizer. This inclusion follows equally after choosing an integral split eigenbasis, since $K$ is unramified there and the spherical order contains $\mathcal O_{K,\ell}$. At other good primes different from $p$ the element $u$ is itself integral and invertible. At $p$ it fixes $o$. Its first-sphere action is rotation by $\alpha=\bar u/u\bmod p$ in the chosen $T_p$. Rational left invariance and the fixed old scalars now give for each odd $d$
$$
 \begin{split}
 F_{f_d,p}(t_h)&=\epsilon_p f_{d+1}(o),\\
 F_{f_d,p}(\alpha t_h)&=\epsilon_p\zeta f_{d+1}(o),
 \qquad v_1(t_h)=h_po .
 \end{split}
\tag{4}
$$
Indeed the inverse outside action for $h'$ is $R(u^{\rm old})R((h^{-1})^{\rm old})R((u^{-1})^{\rm old})$, with the good spherical factors already accounted for. The rightmost factor gives $\xi_-^{-1}$, the middle sends the vector to $\epsilon_p f_{d+1}$, and the leftmost gives $\xi_+$. No integrality of the individual factor $u^{-1}$ at $\ell$ is needed after treating $h'$ itself there. For $f_3,f_1,w_\Delta$ the three root values on the right of (4) are respectively $C,C,2C$, using $f_6(o)=f(o)=0$. Thus in all three rows the difference on the two displayed points is a unit, at every place over sufficiently large $p$. The full principal series of $w_\Delta$ vanishes by the [six-column identity](../notes/2026-12-08-the-six-translates-on-the-hamilton-apartment-and-the-complete-even-and-odd-angular-tests.md); its unit difference here belongs to other angular components.

## Independent Kummer conditions and relative density one

Choose arbitrarily many elements $u_i$ as in (3) with distinct rational norms $\ell_i$, put $\alpha_i=\bar u_i/u_i$, and set $F=K(\mu_M)$. For $1\le i\le s$ choose $a_i$ with $a_i^M=\alpha_i$. The normal extension
$$
 E_s=F(a_1,\ldots,a_s),\qquad
 \operatorname{Gal}(E_s/F)\simeq(\mu_M)^s
\tag{5}
$$
has full independent coordinates. At a prime of $F$ above the prime ideal $(u_i)$, the valuation of $\alpha_i$ is $-1$ and those of $\alpha_j$, $j\ne i$, are zero. Indeed $F/K$ is unramified at those primes. Hence a product $\prod\alpha_i^{b_i}$ can be an $M$-th power in $F$ only if $M\mid b_i$ for every $i$, proving (5) by Kummer theory, also for composite $M$. Normality over $\mathbf Q$ follows from $\alpha_i^c=\alpha_i^{-1}$ and $\mu_M\subset F$.

Fix any $\sigma\in\operatorname{Gal}(F/\mathbf Q)$ inducing conjugation on $K$, without conditions on its cyclotomic component. Among its lifts to $E_s$, the assignments $a_i\mapsto a_i^{-1}$ occur independently, with probability $1/M$ per $i$. Each image is a root-of-unity multiple of $a_i^{-1}$ and (5) realizes each such tuple once. If a Frobenius lift satisfies this assignment for some $i$, then at the corresponding reduction over $p$,
$$
  a_i^{p+1}=1,\qquad \alpha_i\bmod p\in T_p^M .
\tag{6}
$$
In (6) we regard $T_p$ as the norm-one root group. Also $u_i a_i^{M/2}$ is a square root of $\ell_i$, fixed by this same Frobenius: its conjugate is $\bar u_i a_i^{-M/2}=u_i a_i^{M/2}$. Therefore $(\ell_i/p)=1$. Since $\ell_i\equiv1\bmod8$, quadratic reciprocity gives $(2p/\ell_i)=1$. This verifies the separate local norm prescription used at $\ell_i$ in (4). The chosen square root is prime to $p$ and all primes ramified in (5) may be discarded. If one member of a Frobenius conjugacy class satisfies the assignment, one can choose a place above $p$ with that Frobenius. The $M$-power condition on $\alpha_i$ holds in the unique residue field of $K$ above $p$ and is unaffected by exchanging the two embeddings, which replaces $\alpha_i$ by its inverse. It is independent of the place of the old coefficient field used in (2).

By Chebotarev, among inert primes the relative upper density admitting no index $i$ with both arithmetic conditions is at most $(1-1/M)^s$: conjugacy saturation only increases the good fraction. For a fixed list we omit a finite set, including the exceptional sets for (4) for its finitely many enlarged levels. Since the list can have any length, the relative upper density of primes for which no usable auxiliary rotation in $T_p^M$ distinguishes (1) is zero. This limiting assertion uses a separate fixed-level estimate for each finite list.

## The Fourier support at the physical place

Reduce the finite table modulo any chosen place of residual characteristic $p$. Fourier inversion on $T_p$ remains exact, because $p\nmid p+1$ and all its roots of unity remain distinct on reduction. If every unit coefficient in (2) had order dividing $M$, translation by every element of $T_p^M$ would preserve the reduced row. Equations (4) and (6) contradict this for each row.

A support bound gives a second consequence. If a reduced row has $m\ge1$ nonzero Fourier coefficients, its sequence at the successive powers of any generator is a sum of $m$ distinct nonzero exponential functions. It satisfies a monic order-$m$ recurrence whose characteristic polynomial is the product of the $m$ corresponding linear factors. Its constant coefficient is nonzero. A state of $m$ successive values therefore determines the whole sequence in both directions. Since all values are reductions of elements of $S$, at most $|S|^m$ such states occur. The sequence is periodic and its least period is at most $|S|^m$. The zero row is excluded by (4). Given $d,M_0$, choose $M$ even and divisible by both $M_0$ and $(|S|^d)!$. For $m\le d$ the least period would divide $M$, forcing all translations by $T_p^M$ to preserve the row. This again contradicts (4) and (6), proving both claims simultaneously. No uniform growth rate in $d$ is required.

## The primitive global periods represented by the pure row

At the dyadic place $f_3$ lies on the switched cubic line. At $3$ its entire factor is the original torus eigenvector, including the ramified-uniformizer sign; at $5$ it is the original line. Thus this row has one prescribed old character. Its normalized sum (2) on the $p$-neighbours is the finite torus integral at depth one for that old line. To check the global label explicitly, prescribe the inverse old eigencharacter at the old places and the matching finite character (or its inverse according to (2)) on $\mathcal O_{K,p}^\times/\mathbf Z_p^\times$. At all other finite places prescribe trivial unit character. If their product on a global unit $\omega$ fails to be one, rational left translation by $\omega$ makes the sum vanish. At the ramified place $3$ the prescribed value on $\delta=\sqrt{-3}$ must also satisfy the principal relation: the other old values and its angular multiplier $-1$ at $p$ are read in the same common sum. Rational left translation by $\delta$ forces precisely that relation whenever the coefficient is nonzero. Since $K$ has class number one, the unit prescriptions trivial on the global units extend uniquely to an idele class character trivial at infinity and on rational ideles. Indeed represent each fractional ideal by a single principal generator; changing the generator by a global unit gives the same value, and triviality on rational ideles follows by the same construction for rational generators. At $3$ the extended uniformizer value is the one just tested. A nontrivial $\chi$ has conductor exponent exactly one at $p$. The local identification between the first torus orbit and the first sphere preserves the uniform counting measure; the old eigentest contributes its own eigenvector with no omitted local sum. With probability Haar measures on the unit quotient, (2) is the actual primitive toric period up to the character of the chosen origin and a fixed nonzero normalization of the original vector. In particular each such unit period gives a nonzero corresponding complex central product by Waldspurger's formula.

These unit Fourier coefficients occur in varying tame components. The original usual Selmer criterion uses the fixed principal component and the complete Busemann-weighted logarithmic integral. The calculation above gives no bound for its valuation.
