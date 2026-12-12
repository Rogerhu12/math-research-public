# R2641 — The entire original truncation in the group cohomology of one finite orbit quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-entire-original-truncation-in-the-group-cohomology-of-one-finite-orbit-quotient.md)。以下保留全部证明正文。

# The entire original truncation in the group cohomology of one finite orbit quotient

Retain [the three-generator fields](../notes/2026-12-12-one-three-generator-cm-orbit-with-full-inert-spectrum-and-the-exact-original-restriction-kernel.md) and [the relative primary computation](../notes/2026-12-12-the-whole-relative-primary-and-the-actual-three-generator-orbit-quotient-are-free-at-the-prescribed-exponent.md). Thus $A:y^2=x^3+225$, $n=p^m$, $s_p=2k+2$ with $1\le k$ and $s_p\le p+1$. The group $G=\operatorname{Gal}(U/K)=C_n^3$ has inert inertia $I$ at $q$ as its first factor. Write
$$
  T_m=\Sha(A/\mathbf Q)[p^m],\quad
  t_p=\log_p|\Sha(A/\mathbf Q)[p^\infty]|,\qquad
  a=\min(m,t_p/2),
$$
using infinity for an infinite primary. Fix a CM slot $O$. Let $R=O[G]/N_I$, $H$ the corresponding completed inertia norm kernel in points, $P_*$ the actual projected conductor point there and $J=H/RP_*$. In particular $J$ is a finite free $O/n$-module of rank $\sum_{j=1}^k j^2$. We determine the information retained by its three commuting group actions.

**Theorem.** Put $B=O/p^a$ and $C=B\oplus(T_m\otimes_{\mathbf Z_p}O)$. Then
$$
            J^G\simeq J_G\simeq B,\qquad
               H^1(G,J)\simeq H_1(G,J)\simeq C .                  \tag{1}
$$
More generally, for $i\ge0$ each of $H^i(G,J)$ and $H_i(G,J)$ is isomorphic as an $O$-module to
$$
       \bigoplus_{\substack{0\le h\le3\\ i-h\ {\rm even},\ i\ge h}}
             B_h^{\ \oplus\binom{(i-h)/2+2}{2}},
           \qquad (B_0,B_1,B_2,B_3)=(B,C,C,B).                    \tag{2}
$$
These are isomorphism types. Thus subtracting one copy of the invariant group from the degree-one group recovers the full original usual truncation including the elementary divisors.

There is also a point interpretation of $a$. In completed points over $K$ put
$$
          M_L=A(L)\otimes\mathbf Z_p,\qquad
          \mathcal S_q=\ker(M_K/nM_K\to A(\kappa_{(q)})/n).
$$
This is a free line over $(\mathcal O_K\otimes\mathbf Z_p)/n$. Then
$$
                       N_I M_U/nM_K=\mathcal S_q .                 \tag{3}
$$
Here $M_{U^I}=M_K$. In a CM slot the map of first cohomology from the actual orbit into the inertia norm kernel has image of length $m-a$ and this image is in the point part. In that part it is precisely $p^a\mathcal S_q$ in the chosen slot. Formula (3) holds also on rational positive parts, for the trace $D\to D_0$ of the reflection fields.

## Computing the Koszul homology of the orbit quotient

Write $\Lambda=O[[X_0,X_1,X_2]]$ with $X_i=\sigma_i-1$, and $\Lambda_n=\Lambda/n$. Use the lifted alternating presentation and the Pfaffian resolution of the relative primary computation. Its final quotient $J_*$ is free over $O$ and $J_*/n=J$. Hence reduction modulo $n$ is a free resolution of $J$ over $\Lambda_n$. Taking the Koszul homology of the three variables on $J$ amounts to computing $\operatorname{Tor}^{\Lambda_n}_*(O/n,J)$ since the variables are a regular sequence even here. Using the other resolution computes the same groups as the homology in degrees $3,2,1,0$ of
$$
       O/n\xrightarrow{w_0}(O/n)^{2k+1}
                  \xrightarrow{M_0}(O/n)^{2k+1}
                  \xrightarrow{w_0^t} O/n ,                        \tag{4}
$$
where $M_0$ is the augmented alternating matrix and $w_0$ its signed submaximal vector.

By [the common augmentation proof](../notes/2026-12-12-the-exact-minimum-at-all-real-norm-depths-and-its-slope-for-the-original-divisible-primary.md) the constant Smith lengths are those for the original finite Selmer group with one free rational point removed. In fact the row at $q$ detects a point, all split auxiliaries are regular, and the transverse group at this precision is strict. Its finite row is split by the detected point. Write the positive paired lengths of the finite reduced primary as $a_j,a_j$, and the original divisible primary corank as $\delta$. Then $M_0$ is congruent over $O/n$ to the blocks $p^{a_j}\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ and $1+\delta$ zero coordinates. Truncation is understood and $\delta$ is even. Congruence changes the Pfaffian vector by the inverse basis change and a unit, as follows from the exterior-power identity over the integers, so (4) may be evaluated in those bases.

If $\delta>0$, $w_0=0$ and $a=m$. The two middle groups each have the type of the original $T_m$ after extension to $O$, with one extra free $O/n$. If $\delta=0$, $w_0$ has only the last possible nonzero entry, $p^{\sum a_j}$ up to sign. The two middle groups therefore have the paired lengths of $T_m$ and one extra length $a$. In either case the two ends have length $a$ and are cyclic. Thus the four Koszul groups are exactly the listed $B_h$.

For every $i=0,1,2$ the group norm of $\sigma_i$ acts as zero on $J$, by formula (3) of the relative primary computation. Use the tensor product of the three cyclic periodic resolutions to compute ordinary group homology. After applying $J$ the only nonzero differentials in the three directions are the odd-to-even maps by $X_i$. In each direction the resolution thus separates into pairs of degrees $2j_i,2j_i+1$. Each triple of pairs contributes the Koszul complex shifted by $2(j_0+j_1+j_2)$. Counting these shifts proves (2) for homology. The cohomology calculation is the cochain Koszul version, reversing the four Koszul degrees, and gives the same list. This proves (1) and (2).

## Actual norms and the map from one orbit

Pass to a CM component in what follows. The point lattice $H$ has no $G$-invariants. The actual orbit is free over $R$ by the full inert spectrum. As an $O[G]$-module $R$ is induced from the $I$ norm quotient, so $H^1(G,R)=O/n$ and $H^2(G,R)=0$ by cyclic cohomology. The first connecting sequence of $0\to R\to H\to J\to0$ yields
$$
         0\to J^G\to O/n\to H^1(G,H)\to H^1(G,J)\to0.              \tag{5}
$$
Thus $\ell_O H^1(G,H)=m+\ell_{\mathbf Z_p}T_m$. On the other hand $0\to H\to M_U\to N_I M_U\to0$ in this slot has last term a trivial torsion-free module. The previous field computation gives $H^1(G,M_U)\simeq T_m\otimes O$: over $K$ the two signs are exchanged by $\sqrt{-3}$ and the positive kernel is (1) of the three-generator construction. More explicitly the rational kernel extends to the full kernel by taking its CM span, using quadratic restriction and corestriction for the positive part. Hence
$$
          0\to N_I M_U/nM_K\to H^1(G,H)
                   \to T_m\otimes O\to0 .                          \tag{6}
$$
We obtain length $m$ on the left. At $q$ the norm in a totally ramified degree-$n$ extension reduces to multiplication by $n$. The field $U^I/K$ splits there and its completed points are $M_K$. Thus the norm image is contained in the strict line of length $m$ on this slot, proving (3). The identification of the strict line uses the unit row of the detected point and the cyclic local CM quotient at the inert prime, with Frobenius $-q$ over $K$. Averaging with complex conjugation gives the rational assertion.

Finally the image of $H^1(G,R)$ in (5) belongs to the first term of (6). To see this directly, represent a generator by the cocycle zero on the last two factors, sending $\sigma_0$ to the norm over those two factors times $P_*$. The resulting trace is a unit multiple, over the inert norm quotient, of the original single trace by the regular trace operators. Its cyclic class is the image of the augmentation of its compact vector up to sign, by the identity $\mathcal D X_0=n-N_I$ and the connecting argument of [the cyclic comparison](../notes/2026-12-12-exact-rational-weil-chatelet-kernels-of-period-degree-and-simultaneous-classes-in-one-cm-orbit.md). This augmentation is a unit times $w_0$ in the constant complex. If $a=m$ the vector is zero. If $a<m$ then $\delta=0$ and every $a_j<m$. In this case the free strict coordinate may be chosen to be a primitive strict rational point. Indeed in the transverse graph remove the detected point and use the other independent point corrected along the detected one as the last basis vector. The alternating graph kills that vector exactly. To see that this description is independent of the alternating presentation, an invertible chain comparison carries the free generator to a unit times that point plus a vector in the shorter torsion factors. Multiplication by $p^a$ kills all the shorter factors. Thus the augmentation has trivial usual image, as asserted. The cocycle is inflated from the first cyclic quotient, so its image over $U$ is also zero in the relative Weil–Châtelet group. The image in (5) has length $m-a$ and the strict line is cyclic of length $m$. This gives exactly $p^a\mathcal S_q$.

These identities separate the original finite truncation from a single cyclic correction. They do not bound the number of different study primes for which the correction stops growing.
