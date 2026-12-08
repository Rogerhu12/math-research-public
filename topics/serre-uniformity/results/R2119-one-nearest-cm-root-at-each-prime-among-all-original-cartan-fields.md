# One finite prime for one nearest CM class among all the attained Cartan fields

**Status and scope.** Proven for any finite collection of the actual nonsplit Cartan-normalizer prime-power levels of the same non-CM rational elliptic curve, grouped by their attained quadratic quotient fields. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC. The full 13426-character source acea404c3b76b01112211258dc2b04180734559f was read by root and independently checked by global and kummer. Root also checked the complete R1838 inequality and its true compositum degree. The height-dependent estimates below are effective; the polynomial-discriminant consequences retain the stated Siegel ineffectivity.

Let $E/\mathbf Q$ be non-CM, $J=j(E)=a/b$ reduced with $b>0$, and $H=\log\max(|a|,b)$. Take any nonempty finite set of true nonsplit-normalizer levels $p^{h_p}$, one per distinct $p>37$, on this same $E$. Let $k_i$ for $1\le i\le m$ be the distinct quadratic quotient fields, of fundamental discriminants $-d_i$, with
$$
 n_i=\prod_{k(p)=k_i}p^{h_p},\qquad P=\prod_i n_i,\qquad D_*=\max_i d_i.
$$
Write $s_i=h(k_i)$ and let $F_i=\prod_{\alpha\ {\rm of\ discriminant}\ -d_i}(a-b\alpha)$ be the nonzero monic homogeneous Hilbert class polynomial value. Let
$$
  t=\omega\left(\left|\prod_iF_i\right|\right),\quad
  U_i=\prod_{p\mid n_i}\gcd(12,p+1),\quad B_i=\prod_{p\mid n_i}(1+1/p),
$$
$$
 A_i=1+\log(2d_i)+\sqrt{d_i}\log^2(2d_i)/s_i,\qquad
 T_i=\min\!\left(n_i,\sqrt{\frac{1+H}{A_i+\log(2n_i)}}\right).
$$
Thus $t$ counts each rational prime once, even when it occurs in several original class values. There is an effective absolute $C$ such that
$$
  H>C\big((1+t)\log(2D_*)+\log(2P)\big)
  \quad\Longrightarrow\quad
              \sum_{i=1}^{m}\frac{T_i}{U_i B_i}
                  \ll 1+t+\sum_{i:\,T_i<C}\frac{T_i}{U_iB_i}.         \tag{1}
$$
More precisely every index with $T_i$ above an effective absolute threshold receives at least $c T_i/(U_i B_i)$ distinct places, out of the $t$ rational primes and the one complex place used below, and the allocations for the different fields are pairwise disjoint. The final sum records levels too small for the directional jet estimate. If in addition $1+H>C'(\max_i A_i+\log(2P))$ for a sufficiently large effective absolute $C'$, that sum is $O(1)$: the square-root entry defining each $T_i$ exceeds the fixed threshold, so the small $T_i$ equal distinct bounded integers $n_i$. In this effective range the entire sum on the left of (1) is $O(1+t)$, with no term depending on the number of fields.

This gives a consequence with no height alternative and no term for small levels. For every fixed $M>0$ and $0<\epsilon<1$, whenever $D_*\le P^M$, one has
$$
       \sum_{i=1}^{m}\min(n_i,\sqrt P)^{\,1-\epsilon}
                  \ll_{M,\epsilon} 1+t .                              \tag{2}
$$
The constant in (2) is allowed to be ineffective. If some field accounts for at least half the logarithm of the product ($n_i\ge\sqrt P$), then $P\ll_{M,\epsilon}(1+t)^{2+\epsilon}$, after adjusting $\epsilon$. This applies in particular to one or two actual quotient fields. If no such field exists the whole sum of the powers $n_i^{1-\epsilon}$ is bounded by the right side. Irrespective of the number of fields, in the same polynomial-discriminant range
$$
        \log(2P)\ll_{M,\epsilon}(1+t)^{1/2+\epsilon}.                   \tag{3}
$$
The estimates count primes dividing the rational class values, with their locations and powers free to vary. No control of this union for arbitrary curves is presumed. The effective alternative (1) uses the actual class numbers.

## 1. Separation when the two CM fields differ

The companion [Separating conjugate CM invariants at every place and the original Cartan depths](R2119-separating-conjugate-cm-invariants-at-every-place-and-the-original-cartan-depths.md), whose complete source is 348eb44a543c711b45257f23faa169ecb7c1c097 (called SEP), proves that distinct maximal-order CM moduli in one field satisfy $v_q(\alpha-\beta)\log q\ll \log(2d_i)$ for every $q$, where $v_q(q)=1$. We need the uniform cross-field form. For distinct $k_i,k_j$, any modulus $\alpha$ of the first and $\beta$ of the second also satisfy
$$
        v_q(\alpha-\beta)\log q\ll\log(2D_*)                            \tag{4}
$$
at every local embedding, including residue characteristics two and three.

Indeed take curves $A_\alpha,A_\beta$ and actual generators $\theta_\alpha,\theta_\beta$ of the respective maximal orders, of degree at most $d_i+1,d_j+1$. These maps extend after common finite extension to good models. At positive distance valuation $v$, SEP §1's discriminant-one comparison gives an origin-preserving truncated isomorphism $\iota:A_\beta\to A_\alpha$ to normalized thickness $u\ge v/3-Cv_q(6)$ whenever this lower bound is positive. It was proved by keeping three integral long Weierstrass coefficients fixed and prescribing close invariant roots. On the truncated $A_\alpha$ compare $F=\iota\theta_\beta\iota^{-1}$ and $\theta_\alpha$. Their additive commutator $C=F\theta_\alpha-\theta_\alpha F$ has zero differential over the complete truncated base. Its reduction cannot vanish: the two specialized embedded quadratic fields would commute in the geometric elliptic endomorphism algebra, whose centralizer of the embedded $k_i$ is precisely $k_i$. This would identify the nonisomorphic quadratic fields. Specialization is injective on each CM order by its action on prime-to-$q$ Tate modules. The norm property of $\sqrt{\deg}$ on the special-fibre endomorphisms yields $0<m_C=\deg C_{\rm red}\le4(d_i+1)(d_j+1)$. As in SEP, the elliptic characteristic polynomial lifts as an identity for $C$ on the local Artin base by rigidity: its special fibre is zero as an endomorphism. Differentiation forces $m_C$ to vanish in that base. Hence $u\le v_q(m_C)$, proving (4). If the thickness lower bound was nonpositive, $v\log q=O(1)$ already. For two different roots from the same field the class-ideal isogeny and prime-to-$q$ kernel comparison in SEP §1 give (4).

Their Archimedean separation is relative to their magnitudes:
$$
       |\alpha-\beta|\gg D_*^{-C}\max(1,|\alpha|,|\beta|).              \tag{5}
$$
For bounded periods in the fundamental domain this follows from Bilu–Faye–Zhu, *Separating singular moduli and the primitive element problem*, Th. 1.1, which applies to any two discriminants. For two high periods $\tau_\nu=(-b_\nu+\sqrt{-d_\nu})/(2a_\nu)$, $a_\nu\le\sqrt{d_\nu/3}$, use the cusp coordinate $Q_\nu=\exp(2\pi i\tau_\nu)$ as in SEP §2. If $d_i\ne d_j$, the integer $d_i a_j^2-d_j a_i^2$ is nonzero since distinct fundamental discriminants define different rational square classes. Thus
$$
   |\Im\tau_i-\Im\tau_j|=
    \frac{|d_i a_j^2-d_j a_i^2|}
       {2 a_i a_j(\sqrt{d_i}a_j+\sqrt{d_j}a_i)}
                     \gg D_*^{-2}.
$$
This bounds $|Q_i-Q_j|/\max(|Q_i|,|Q_j|)$ from below. The expansion $j(Q)=Q^{-1}+g(Q)$ with bounded $g'$ on the fixed small cusp disk gives (5). For equal discriminants use the height or angular gap of SEP §2. The mixed cusp and compact case is handled by taking two fixed cutoffs: when one height exceeds the larger cutoff and the other is below the smaller, their absolute values of $j$ differ by a factor of at least two; the remaining mixed cases lie in a fixed compact region. See [Bilu, Faye and Zhu, Theorem 1.1](https://arxiv.org/pdf/1903.07126#page=2).

## 2. Allocate the places before summing over fields

At each $q$ in the union of supports fix one embedding of the compositum of the Hilbert class fields into $\overline{\mathbf Q}_q$. Choose the closest root to $J$, among every root from every listed field, at that single embedding. Assign $q$ to the field of this root, breaking ties arbitrarily. Since $F_i$ is an integer independent of the embedding, the resulting estimates for $v_q(F_i)$ are valid simultaneously. In particular all the $q$ under consideration have $q\nmid b$. If $q$ is assigned to a different field, each of the $s_i$ roots of the $i$th field has $v_q(J-\beta)\log q\ll\log(2D_*)$ by (4) and ultrametricity. If $q$ is assigned to $i$, the same bound applies to every root of field $i$ except the chosen one.

At infinity assign the one place to the field of a root minimizing $|J-\alpha|$. The excluded roots of every field have $|J-\beta|/\max(1,|J|)\gg D_*^{-C}$ by the triangle inequality and (5), separating $|J-\beta|\ge\max(1,|J|)/4$ as in SEP §2. Let $b_i$ be the number of finite or infinite places assigned to $i$. Then
$$                       \sum_i b_i=t+1.                                \tag{6}
$$

For each $i$ with $T_i$ sufficiently large apply the directional graph bound of SEP §3 on $E\times A_i^*$ for $A_i^*$ a fixed CM curve with one of the $j$-values from the $i$th field. In detail take the vertical jet order $\lfloor\min(n_i^2/4096,(1+H)/(A_i+\log(2n_i)))\rfloor$, which exceeds the absolute injectivity threshold when $T_i$ is sufficiently large. At an assigned finite place the closest conjugate is transported to the chosen CM model by Galois. The normalized local weight is at least $1/(2s_i)$ over the correct Hilbert class field, the orbit of each graph has at most $n_i U_iB_i$ elements, and the source plus all upper row norms cost $O(1+H)$ per rank. Thus the selected root contributes at most $Cs_i U_iB_i(1+H)/T_i+O(\mathbf 1_{q\mid6}\log6+v_q(n_i)\log q)$. At an assigned infinite place the analogous bound for its negative normalized log holds with an additional $O(\log(2d_i))$ from its relative cusp disk, including the two elliptic centres as in SEP. The wholly different orbits or maps in different fields are never used in the same determinant.

Now apply the product formula to the single nonzero integer $F_i$. Its Archimedean absolute logarithm is $s_iH+\sum_\beta \log(|J-\beta|/\max(1,|J|))$. Retain only a possible negative contribution. The other end of this identity is $\sum_q v_q(F_i)\log q$. For each original $i$ considered one obtains
$$
 H\ \le\ C b_i U_iB_i(1+H)/T_i+
 C(1+t)\log(2D_*)+C\log(2n_i)/s_i .                                  \tag{7}
$$
All constants here are absolute and effective. The middle error was summed over the $t$ actual primes, not over all class polynomial discriminant primes. If the height hypothesis in (1) holds with sufficiently large $C$ it follows from (7) that $b_i\gg T_i/(U_iB_i)$. This proves (1) and the stated disjoint allocation for all large $T_i$.

## 3. Comparing each field with the product over all fields

We give the uniform dependence in (2). From R1838 (1), for the true compositum of the quotient fields of degree at most $2^{\omega(P)}$, one has effectively for each $\eta>0$
$$                     1+H\gg_\eta P^{1-\eta}.                        \tag{8}
$$
Indeed the exact inequality in [R1838, (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) is $P\le\sqrt{10^7} [L:\mathbf Q](\max\{h_F(E),985\}+4\log[L:\mathbf Q])$ with $L$ the true compositum. It includes arbitrary distinct quotient fields, and allows $h_F(E)$ on its right to be replaced by $H/12+2.38$. Since $[L:\mathbf Q]\le2^{\omega(P)}\ll_\delta P^\delta$, it gives $P\le C_\delta P^\delta(1+H)+C_\delta P^\delta\log(2P)$. For $\delta<1/2$ the last term is absorbed for large $P$; take $\delta<\eta$ and enlarge the effective constant for bounded $P$. For fixed $M>0$ and $d_i\le P^M$, the quadratic class number estimate of Siegel yields
$$
                  \max_i(A_i+\log(2n_i))\ll_{M,\eta}P^\eta             \tag{9}
$$
for every $\eta>0$. The constant in (9) alone can be ineffective, just as in SEP (4); the statement applies to the entire family of fundamental discriminants using the same constant. Also $U_iB_i\ll_\eta n_i^\eta$ effectively, uniformly in $i$.

If the height hypothesis in (1) fails, (8) and $\log(2D_*)\ll_M\log(2P)$ imply $t+1\gg_{M,\eta}P^{1-2\eta}$ for large $P$. For $\gamma=1-\epsilon>0$, the sum $\sum_i n_i^\gamma\le C_\gamma P^\gamma$ follows from the distinct prime support (or from $m\,41^{-\gamma(m-1)}\ll_\gamma1$). This proves (2) on choosing $2\eta<\epsilon$.

On the other branch take $\eta$ small and $P$ sufficiently large. Equations (8),(9) give $\sqrt{(1+H)/(A_i+\log(2n_i))}\ge P^{1/2-2\eta}$, with an innocuous change of threshold. We claim uniformly
$$
              \frac{T_i}{U_iB_i}\gg_{M,\epsilon}
                                 \min(n_i,\sqrt P)^{1-\epsilon}.        \tag{10}
$$
If $n_i\le P^{1/2-2\eta}$, then $T_i=n_i$ and $U_iB_i\ll_\eta n_i^\eta$ suffices. Otherwise $T_i\ge P^{1/2-2\eta}$ and $U_iB_i\ll_\eta P^\eta$, so the ratio is $\gg P^{1/2-3\eta}\ge(\sqrt P)^{1-\epsilon}$ when $3\eta<\epsilon/2$. Any field missed by (1) because $T_i$ is bounded has $n_i$ bounded on this branch: by the preceding lower bound for the second entry in the minimum its $T_i=n_i$ once $P$ is large. These bounded $n_i$ are distinct integers, since the prime supports of different fields are disjoint. Their total contribution to (2) is bounded by an absolute constant for the fixed threshold. Bounded $P$ is covered by adjusting the implied constant. Now sum (10) and apply (1) to obtain (2).

At most one $n_i$ can exceed $\sqrt P$. If any $n_i\ge\sqrt P$, (2) directly bounds $P^{(1-\epsilon)/2}$ by $C_{M,\epsilon}(1+t)$. Adjusting $\epsilon$ gives the asserted $2+\epsilon$ exponent for the entire product. Otherwise all terms in (2) are $n_i^{1-\epsilon}$. To deduce (3), in this last case each $n_i\ll_{M,\epsilon}(1+t)^{1/(1-\epsilon)}$ and the sorted $n_i$ are distinct positive integers, so $\sum_{i=1}^m n_i^{1-\epsilon}\gg_\epsilon m^{2-\epsilon}$. Hence $m\ll_{M,\epsilon}(1+t)^{1/(2-\epsilon)}$ and
$$
        \log P=\sum_i\log n_i\ll_{M,\epsilon}
                        (1+t)^{1/(2-\epsilon)}\log(2+t).
$$
Decreasing the parameter $\epsilon$ in (2) gives (3), including the dominant-field branch. The case of two or more fields uses no independence of their quadratic characters and does not assume their local Frobenius graphs coincide. The separation (4) and the rational integer for each *actual* field are the reason the assigned primes can be counted only once.


## References for the two separation inputs

The local Artin-base rigidity and constant degree used in §1 are [Conrad, *Isogenies and level structures*, Proposition 1.1](https://virtualmath1.stanford.edu/~conrad/248BPage/handouts/level.pdf), applied as proved in SEP. The complex absolute separation theorem is [Bilu–Faye–Zhu, Theorem 1.1](https://arxiv.org/pdf/1903.07126#page=2); the relative cusp estimate needed here is proved explicitly in §1. For the class-number input and its one possible exceptional discriminant see [Tatuzawa, *On a theorem of Siegel*, pp. 163–164](https://www.jstage.jst.go.jp/article/jjm1924/21/0/21_0_163/_pdf/-char/en#page=2). Each graph estimate is applied to its own original level and its own Hilbert class field; no independence of the attained quadratic fields or of their CM torsion fields is assumed.
