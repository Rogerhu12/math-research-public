# A sparse cyclotomic norm for missing CM rotation characters, with a common bound at all places

Let $E/\mathbf Q$ be non-CM, let $J=j(E)$, and let $p>37$ be an actual nonsplit-normalizer prime. Put $n=p+1$, $M=\mathbf Q(\sqrt{-3})$, and let $C$ be the rotation group of order $n$ in the original projective division field $D$. Use the actual marked neighbors $Y_U$ on $B:y^2=x^3-1728\Delta^\epsilon$, $\epsilon=\pm1$ congruent to $p$ modulo six. Take either CM coefficient embedding, kept fixed. Their $M$-span in $B(DM)\otimes\mathbf Q$ has the original $C$-action fixing $M$, as in [the two-value theorem, §§1,4](R2119-two-prescribed-character-values-can-be-avoided-at-every-original-pole.md). The assertions allow an integral $J$, any rotation field $K$, and any number of prime divisors of $n$.

Write $H=\operatorname{den}(J)>0$ and $h(J)=\log H+\log^+|J|$. Fix a divisor $m>1$ of $n$, put $a=n/m$, and set $b=\omega(m)$. There are two versions:

* If the whole set of characters of exact order $m$ is absent in the chosen type, take $e=1$, $s=a\,2^b$.
* If $3\mid m$ and one specified $M$-coefficient orbit of primitive order-$m$ characters is absent, take $e=2$, $s=3a\,2^{b-1}$.

When $3\nmid m$ the first version covers the absence of a single primitive character, by Galois conjugacy over $M$. For $K\ne M$ this is also true at $3\mid m$ by rational descent in the cited §4. In general the second version does not require absence of both coefficient orbits.

**Theorem.** Under the applicable absence hypothesis, one nonzero rational integer $\mathcal N$ for the chosen test satisfies
$$
 H^{2/p}\ \le\ \mathcal N
       \ \le\ \left(\frac{p(s-1)}{p-1}\right)^{e(p-1)/2}.           \tag{1}
$$
More precisely, $2v_q(H)/p$ is an integer and $v_q(\mathcal N)\ge2v_q(H)/p$ for each pole $q$. There is an effective absolute constant $C_0$ such that the same data give
$$
 h(J)\ \le\ \frac{e p(p-1)}4
                 \log\left(\frac{p(s-1)}{p-1}\right)+C_0p\log(2s).   \tag{2}
$$
In particular absence of even one CM coefficient orbit of exact order $p+1$ implies
$$
                   h(J)\ll p^2(1+\omega(p+1)).
                                                                    \tag{3}
$$
For any $1\le L\le n$, all the coefficient orbits of every order $m>1$ with $n/m\le L$ occur if $h(J)>C_1p^2(1+\omega(n)+\log L)$, with an effective absolute $C_1$. At a nonintegral invariant the same conclusion follows under this condition on $\log H$ alone, directly from (1).

The [full-rotation norm](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md) gives the $p^2\log(p+1)$ scale from one full-character sum. For near-full orders the new estimate uses a signed combination with many fewer terms and still takes just one arithmetic norm for all places. In (3), $1+\omega(p+1)\ll \log(2p)/\log\log(3p)$, since a product of $b$ distinct primes is at least $(b+1)!$. Thus (3) saves a factor tending to infinity against the earlier $p^2\log p$ threshold, uniformly including unbounded $\omega$. For large index $a$ one can retain the previous estimate whenever it is smaller.

## 1. An integral rotation operator on the original labels

Let $H_0$ be the subgroup of $C$ of order $a$, and let $T_0=\sum_{u\in H_0}u$. For every prime $r\mid m$ select $R_r\in C$ mapping to an element of exact order $r$ in $C/H_0$. We need no order assertion about the lift itself. For the first version use
$$
                      P=T_0\prod_{r\mid m}(1-R_r)
$$
where this and the following products run over primes. A character not factoring through $C/H_0$ is killed by $T_0$. For one factoring through the quotient, all the differences are nonzero precisely when its order is $m$. Thus $P$ selects precisely the claimed entire order. For the second version replace $(1-R_3)$ by
$$
                1+\xi^{-1}R_3+\xi^{-2}R_3^2,\qquad
                                \xi\in\mu_3\setminus\{1\}.
$$
Choose $\xi$ so that $\chi(R_3)=\xi$ on the missing orbit. These are exactly the two coefficient orbits for $3\mid m$, as the subgroup of $(\mathbf Z/m)^\times$ fixing $M$ is the kernel of reduction to $(\mathbf Z/3)^\times$. Coefficients are in $\mathbf Z$ or $\mathcal O_M$, respectively. In the latter case the operator acts by the actual CM endomorphisms. The absence assumption implies that $P Y_U$ is torsion for **every** original label $U$: after scalar extension the operator vanishes character by character on the module; scalar extension is faithful.

Write $P=\sum_{h\in\mathcal A}c_hh$. Distinct choices of exponents in these factors give distinct cosets of $H_0$ by their independent prime-order images, and multiplication by $T_0$ fills each coset exactly once. Thus $|\mathcal A|=s$, $|c_h|=1$ in every embedding, and $1\in\mathcal A$. The full coefficient sum is zero since $m>1$. Put $E_0=\mathbf Q$ or $M$ in the two cases, so $e=[E_0:\mathbf Q]$. We use a symmetry that also respects the cubic orientation. Take $h_*=\prod R_r$ in the first case, and in the second take exponent 2 at $r=3$ and exponent 1 at the other factors. For a unit $\kappa\in\mu_6$ independent of $h$,
$$
             h_*/\mathcal A=\mathcal A,\qquad
             c_{h_*/h}=\kappa\,\overline{c_h}.                        \tag{4}
$$
Indeed reversing a binary choice reverses its sign; reversing the cubic exponent $j\mapsto2-j$ gives $\xi^{-2}\overline{\xi^{-j}}$. Inside $H_0$ inversion leaves the constant coefficient intact.

## 2. A single integer for the rational model at all poles

Identify the original rotation torus once with $\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$. Take the line of $1$ as $\infty$, and choose $\vartheta^p=-\vartheta\ne0$; give the line of $x+\vartheta$ affine coordinate $x\in\mathbf F_p$. Write $x(h)$ for this coordinate when $h\ne1$. Then $x(h^{-1})=-x(h)$ because inverse and conjugation agree on the torus of lines. Take an ordinary representative of each $x(h)$ modulo $p$ as its exponent. Define
$$
  Q(X)=\sum_{h\in\mathcal A,\ h\ne1}c_h X^{x(h)},\qquad
  \mathcal N=\bigl|N_{E_0(\zeta_p)/\mathbf Q}Q(\zeta_p)\bigr|.       \tag{5}
$$
The $s-1$ exponents are distinct in $\mathbf F_p$. The field $E_0$ is disjoint from $\mathbf Q(\zeta_p)$, so vanishing at $\zeta_p$ would make the coefficients on all $p$ affine positions equal, by the minimal polynomial $1+\dots+X^{p-1}$. If an affine position is unused this is impossible. If all are used, the sum over all $n$ positions is zero, whereas $p$ equal coefficients of absolute value one cannot be canceled by the omitted coefficient of absolute value one. This proves $\mathcal N\ne0$.

At each genuine pole $q$ we apply the already proved [Tate logarithm expansion, §2](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md) on its one goodized model. Write $d_q=v_q(H)$ and $s_q=d_q/(6p)\ge1/6$. The $p$ affine logarithms have a common series $L(\zeta_p^{x/6}z)$, $v_q(z)=s_q$, whose first coefficient is a unit and whose subsequent degrees are $j=7,13,\ldots$, with coefficient valuations at least $-v_q(j)$. The omitted line has depth $p^2s_q$. For $q\ge2p-1$, $j s_q-v_q(j)\ge7s_q$ at all of the subsequent indices. The model and affine parameter can contribute a single common unit. For any translate of the original operator all its weighted logs vanish: torsion is killed, and CM endomorphisms act on the logarithm by the local tangent embedding $\eta$ of $E_0$.

It is important that no arithmetic product of different norms is taken here. At this place rotate the reference line so the local missing line matches the canonical identity. This rotation commutes with the original $C$; it moves the choice of the base label upon which $P$ acts. The resulting affine chart differs from the one in (5) by $x\mapsto ux+v$, $u\ne0$. Thus there is a frequency $b_q\ne0$ in $\mathbf F_p$, the same at every translate, and a common phase. After dividing by the affine leading parameter, at the identity label the torsion relation gives
$$
              v_q\big(Q^\eta(\zeta_p^{b_q})\big)\ge6s_q=d_q/p .
$$
At the translate indexed by $h_*^{-1}$ it gives the same lower bound for the weighted sum with phases $x(h/h_*)$. Changing variable $h=h_*/k$, using $x(k^{-1})=-x(k)$ and (4), this is a unit times $Q^{\bar\eta}(\zeta_p^{-b_q})$. The two factors in (5) indexed by $(\eta,b_q)$ and $(\bar\eta,-b_q)$ are distinct embeddings because $p$ is odd and $b_q\ne0$. This pays both valuations even when the rational prime splits in $E_0$ or in the cyclotomic field. All other factors are integral. The original pole criterion gives $p\mid d_q$. Multiplication over all poles yields the left side of (1).

Over the complex numbers, for each embedding $\eta$ additive Fourier orthogonality gives
$$
        \sum_{b\in\mathbf F_p^\times}|Q^\eta(\zeta_p^b)|^2
                                      \le p(s-1).
$$
This is Parseval on the $p$ distinct affine positions, including unused zero coefficients. Arithmetic–geometric mean over all $e(p-1)$ embeddings in (5) proves the right side of (1).

## 3. Cancellation of that same norm at the infinite place

On the fixed complex torus $B_{-1728}$ use the actual cusp branches and fixed complex logarithms in [the full-rotation proof, §3](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md). At a large $|J|$ put $z^{6p}=q_\infty$, where $\log^+|J|=\log|q_\infty|^{-1}+O(1)$. Each affine logarithm is, up to one unit, $L(\zeta_p^{x/6}z)$ with $L(t)=c_1t+O(|t|^7)$, $|c_1|=1$, on an absolute disk; the remaining logarithm is $O(|z|^{p^2})$. The fixed curve, its period lattice, and the convergent eta products give absolute effective constants. Every $P Y_U$ belongs to $B(DM)_{\rm tors}$, whose exponent divides 720 by [the whole-level torsion argument, §1](R2119-fields-of-short-sums-on-the-entire-attained-cartan-modulus-and-wild-rank-for-integral-invariants.md); that argument proves the bound over $DM$ itself, where all CM endomorphisms are defined.

If $\log^+|J|\le C_2p\log(2s)$ for a sufficiently large effective absolute $C_2$, (2) follows immediately from (1). Otherwise $|z|$ is less than an absolute sufficiently small multiple of $1/s$. The absolute value of the sum of the chosen small logarithms with our $s$ integral CM coefficients is smaller than the shortest nonzero period divided by 720. Its 720-fold multiple is a period, since the sum represents a torsion point. The sum must be zero. Align the omitted line with the canonical identity as at finite places; there is one $b_\infty\ne0$ and an embedding $\eta$ such that
$$
      |Q^\eta(\zeta_p^{b_\infty})|\le C_3 s |z|^6 .
$$
Its complex conjugate gives exactly the same bound at the distinct embedding $(\bar\eta,-b_\infty)$. Write $d=e(p-1)>2$. Removing just these two factors and using Parseval for all original factors gives
$$
 \log\mathcal N\ \le\
 2\log(C_3s)+12\log|z|
       +\frac{d-2}{2}\log\!\left(\frac{e p(s-1)}{d-2}\right).      \tag{6}
$$
Multiply (6) by $p/2$ and use $\log H\le(p/2)\log\mathcal N$. The term $6p\log|z|$ cancels $\log^+|J|$ up to $O(1)$. Finally the last term in (6) is at most $(d/2)\log(p(s-1)/(p-1))+1$, since $p(s-1)/(p-1)\ge1$ and $(d-2)\log(d/(d-2))\le2$. This proves (2) and its stated consequences, uniformly in $a,b,p$.

For example, in the primitive case an absent orbit implies that the **number of distinct true poles** is $\ll p(1+\omega(p+1))/\log(2p-1)$, since each has $v_q(H)\ge p$ and $q\ge2p-1$. Thus sufficiently many different shallow poles also force every primitive CM orbit, even when every pole has the smallest allowed depth. For an Eisenstein family in which an analytic argument proves zero rank for a primitive orientation, (1)–(3) bound the height of the same actual original invariant. A single nonzero marked direction is compatible with multiplicity one in a negative-sign family, and the small-height primitive-support question with unbounded $\omega(p+1)$ remains open.
