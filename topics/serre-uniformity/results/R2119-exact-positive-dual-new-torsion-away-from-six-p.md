# Exact positive-sign torsion in the dual new kernel away from 6p

Use the notation of the [one-line rational cusp theorem](R2119-both-rational-cusp-signs-and-the-old-new-intersection-at-every-prime.md) for $p>37$, $r\ge5$ distinct primes, $e=(p-1)/2$, $X=X_{\rm ns}^+(p)$, $Y=Y_r$, $J=J(Y)$ and
$$
             A^\vee=\ker(\alpha_*,\beta_*)\subset J .
$$
Write $b=\gcd(e,r+1)_{(6)'}$ and $D_b=(m_+/b)D_+$ as in that theorem.

**Theorem (proved).** We have
$$
       \big(A^\vee(\mathbf Q)_{\rm tors}^{w_r=+1}\big)_{(6p)'}
                     =\langle D_b\rangle\simeq\mathbf Z/b .
$$
In particular the Kummer valuation of the [positive-sign detection theorem](R2119-full-positive-sign-detection-at-the-prescribed-auxiliary-primes.md) uses the whole indicated rational torsion group on the dual variety.

## 1. Exponent away from the bad primes

Let $s\ge5$ be distinct from $p,r$. A rational point of order $s^k$ in this positive kernel gives an integral Eisenstein quotient $T_q\mapsto q+1\bmod s^k$ for every $q\nmid rp$, including $q=s$. This follows as in §1 of the [original rational torsion theorem](R2119-all-rational-torsion-on-the-original-normalizer-away-from-six-p-is-cuspidal.md) by Eichler–Shimura, good reduction, and the torsion-free formal kernel over $\mathbf Q_s$. The positive kernel has only $r$-new systems of positive sign, at levels $r$ or $rp^2$ by the [auxiliary old-system argument](R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime.md). At $r$ each is Steinberg twisted by the unramified character of value $-1$, since $a_r=-w_r=-1$. The trace of a local arithmetic Frobenius lift at $r$ in the $s$-adic representation is $-(1+r)$, regardless of the extension between the two local characters. Simultaneous Chebotarev approximation to this element, as in the [inertia-order theorem](R2119-many-eisenstein-inertia-orders-in-the-actual-thirteen-new-negative-support.md), gives the scalar $-(1+r)$ in the good-Hecke image with image $1+r\bmod s^k$. Hence $s^k\mid r+1$.

The prime-level exclusion of §2 of the positive-sign detection theorem now removes all level-$r$ systems in this localization. The argument needs only $r\ge5$, $s\ge5$ and $r\equiv-1\bmod s$. For the remaining exact-level systems the local calculation at $p$ in §1 of the original rational torsion theorem applies unchanged. The finite cuspidal case with $s\mid p+1$ has no normalizer fixed line. Thus $s\mid p-1$, and applying the distinct prime-power trace polynomials at a tame generator gives $s^k\mid e$. All finite types at $p$ in the localization are nontrivial finite principal series with ratio character of $s$-power order.

## 2. A map to ordinary Borel level

Reduce the rational $s$-torsion at $s$ and take logarithmic derivatives as in §2 of the original rational torsion theorem. Pull the resulting differentials up to the full projective $p$-basis curve with all pairing components and one $r$-line. Write $G=\mathrm{PGL}_2(\mathbf F_p)$, $N$ for the nonsplit normalizer, $B$ for the upper triangular subgroup, $U$ for its unipotent radical and, with $a$ primitive modulo $p$, $t=\operatorname{diag}(a,1)$ modulo scalars. Let $V$ be the $\mathbf F_s$-span of the $G$-translates. These are Cartier-fixed regular differentials with $T_q=q+1$ for $q\nmid rps$. They also have $w_r=+1$ and $U_r=-1$. Here $U_r$ is the ordinary level-dividing correspondence with $q$-expansion operator $a_n\mapsto a_{rn}$. The sum of this correspondence and $w_r$ factors through forgetting the $r$-line, by restoring the dual line in the full correspondence. In either convention for the correspondence the sum factors through one pushforward and one pullback for the two degeneracies. Both pushforwards vanish on the dual new kernel, so the sum kills it. These assertions pass to the logarithmic differentials by norm and pullback, and transport of the auxiliary $p$-basis commutes with all these correspondences. In particular
$$
                 \dim_{\mathbf F_s} A^\vee(\mathbf Q)[s]^+
                              \le\dim_{\mathbf F_s} V^N .
$$

We record the two integral finite-group identities used below. Write $e_U=|U|^{-1}\sum_{u\in U}u$. On $V$ we have
$$
     \sum_{U'}e_{U'}=2,\qquad
                  (t-1)^2 e_U=0,                                   \tag{1}
$$
where $U'$ runs over the $p+1$ conjugates of $U$. For this calculation lift the torsion on the generic fibre, before applying the logarithmic derivative. Use the $s$-adic Tate module of $A^\vee$, projected to the positive sign and localized at the good-Hecke degree ideal. Its reduction modulo $s$ contains the given rational $s$-torsion. Map this lattice by inclusion and pullback into the Tate module of the full projective curve. Take the $G$-span there. This integral construction avoids any need for a characteristic-$s$ lifting of a pair of zero trace relations.

Each constituent of the resulting characteristic-zero span on the full projective curve is the finite principal series induced from a nontrivial $s$-power character $\alpha$ of the diagonal ratio, by §1. In each constituent $\dim= p+1$ and $\dim V^U=2$ by the two Borel cells. The first operator of (1) is central with trace $2(p+1)$ and so acts by $2$. The two eigenvalues of $t$ on the $U$-invariants are $\alpha(a),\alpha(a)^{-1}$. Thus $(t+t^{-1})e_U$ equals the simultaneous Hecke trace of the corresponding tame generator at $p$ times $e_U$. That trace belongs to the closed integral Hecke image by Chebotarev, with action $2$ on $V$. Since $|U|=p$ is a unit, both identities hold on the integral span, and hence pass to its image on $s$-torsion. They then hold on the logarithmic derivatives by specialization and functoriality. The logarithmic derivative commutes with every change of projective basis, defined on the curve with all pairing components. This proves (1).

## 3. The two differential bounds

We have
$$
                         V^G=0,\qquad \dim V^B\le1 .               \tag{2}
$$
The quotient curves are $X_0(r)$ and $X_0(pr)$ respectively. Invariant differentials descend, since the point stabilizers at the special fibre are tame, as in the original torsion theorem. At the interior they come from elliptic automorphisms modulo signs and at the cusps from the projective unipotents at $p$.

First a $G$-invariant would give a positive-sign cusp form on $X_0(r)$ with the degree character away from $pr$, including $T_s=s+1\bmod s$ by the Cartier coefficient relation $a_{sn}=a_n$. The integral cusp space at good level lifts by smooth proper base change for regular differentials, and localization in the finite torsion-free Hecke image on the positive sign gives a characteristic-zero congruent factor if this reduced eigenspace is nonzero. This contradicts precisely the positive prime-level exclusion used in §1. In applying it to a congruent level-$r$ factor here one first obtains $r\equiv-1\bmod s$ by its own local trace as above. Thus $V^G=0$.

On $X_0(pr)$ the relations $a_{sn}=a_n$, $a_{rn}=-a_n$ and $a_{qn}+q a_{n/q}=(q+1)a_n$ for $q\nmid prs$ determine all coefficients of index prime to $p$ from $a_1$. A form supported on multiples of $p$ is zero here. Pull it back to the full projective $p$-basis curve with the $r$-line by quotienting by the second basis line and marking its dual, transporting the $r$-line. The form is invariant under the stabilizer of the second line. At a Tate cusp with $u=\zeta_p^j$, $v=Q^{1/p}$ choose the multiplicative $r$-line. The new parameter is $Q^{1/p}$ at infinity on $X_0(pr)$ with both multiplicative lines. Replacing $v$ by $v+u$ leaves the expansion unchanged by the support condition. This works on both pairing components, which are geometrically connected by the independent reductions at $p,r$. The transvection and the line stabilizer generate $G$. The pullback thus descends to $X_0(r)$, still of positive sign and satisfying the same good-Hecke and Cartier relations away from $pr$, giving zero by the prime-level exclusion just proved. This establishes (2).

Now
$$
                        V^N\longrightarrow V^B,\qquad
                              v\longmapsto (t-1)e_Uv
$$
is well-defined by (1), since $t$ generates $B/U$. It is injective. Indeed if $y=e_Uv$ is $B$-fixed, the first identity of (1) gives
$$
                  2v=\sum_{g\in G/B} g y .
$$
Here one may take all coset representatives in $N$, by transitivity on lines and $v\in V^N$. This sum is $G$-invariant, hence zero by (2). We conclude $\dim V^N\le1$, proving cyclicity.

## 4. The prime $s=r$

Use the two-component model and notation of §3 of the one-line rational cusp theorem. The geometric component group away from six is cyclic generated by the class of the difference of the two original vertices. Indeed in the resolved dual graph every intermediate vertex on a chain of length $d$ is congruent modulo the graph Laplacian to the interpolation between its two endpoints after inverting $d$, by the second-difference relations. Here $d$ divides two or three or is one. Thus $w_r$ acts by $-1$ on this group. The specialization of positive rational $r$-torsion lies in the identity component, and specialization is injective over the unramified rational base by the formal logarithm.

The abelian quotient of that identity component is $J_X\times J_X$ over $\mathbf F_r$, with $w_r$ exchanging the factors when the first branch is identified by $\alpha$ and the second by $\beta$. The map induced by $\alpha_*$ on it is $(1,\mathrm{Frob}_r)$, using pushforward by the Frobenius map on the second normalization. Equivalently it is dual to pullback, whose second entry is Verschiebung. The first projection is the identity, the second is the degree-$r$ Frobenius map on the branch with the dual connected marking. These descriptions follow on the ordinary loci from the two subgroup schemes and extend to their smooth completions. In divisor language a geometric point on that branch pushes to its Frobenius image with coefficient one. Hence on a rational positive vector $(z,z)$ the image is $2z$. In particular it has no nonzero $r$-torsion in its kernel. Since the toric subgroup of the identity component has no geometric $r$-torsion points in characteristic $r$, the specialization is zero. This excludes $s=r$ and completes the proof.
