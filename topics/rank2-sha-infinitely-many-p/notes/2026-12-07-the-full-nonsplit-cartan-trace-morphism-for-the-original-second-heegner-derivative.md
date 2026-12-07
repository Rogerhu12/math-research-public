# The full nonsplit-Cartan trace morphism for the original second Heegner derivative

Fix $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, an admissible inert $\ell$ as in [R1225](../results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md), $n=\ell+1=mq$, $q=p^a$, $p$ odd, $p\nmid m$. Let $D=\deg\varphi$ and assume $p\nmid D$ and $p\nmid a_\ell(E)$. We realize the original second derivative **after** its full prime-to-$p$ trace as the value of a geometrically $p$-primitive modular morphism. The remaining arithmetic evaluation occurs at a distinguished CM lift on that modular curve.

Write $C_n=\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times\subset\mathrm{PGL}_2(\mathbf F_\ell)$ for a nonsplit Cartan and $C_m\subset C_n$ for its subgroup of order $m$. Let $X$ be the modular curve with the original cyclic $389$-mark and projective $\ell$-frame modulo $C_m$. It is geometrically connected over $\mathbf Q$: the inverse image in $\mathrm{GL}_2(\mathbf F_\ell)$ contains the scalars, and $C_m$ has a representative with nonsquare determinant since $q$ is odd and a generator of $C_n$ has nonsquare norm modulo squares. Thus the determinants are surjective. The degree of the forgetful map to $X_0(389)$ is
$$
               I=|\mathrm{PGL}_2(\mathbf F_\ell)|/m
                 =\ell(\ell-1)q .
$$

The Cartan acts simply transitively on the lines in $\mathbf F_\ell^2$. Label the $q$ orbits $O_i$ of $C_m$ by a generator of $C_n/C_m$, with a choice of origin. For each orbit, $F_i:X\to E$ sums the original $\varphi$ after quotient by each of its $m$ lines, retaining the transported $389$-subgroup. The sum descends because it is invariant under $C_m$. The pair consisting of the maximal-order CM elliptic curve and its original $389$-subgroup has its canonical nonsplit Cartan structure at $\ell$ over $K$. Choose a lift to $X$ by choosing a Cartan-compatible projective frame modulo $C_m$. On this CM lift $x^*$ the points of its $q$-element conjugacy orbit are defined over $H'=K[\ell]^{C_m}$: CM reciprocity on the projective $\ell$-frame has image $C_n$, with kernel cutting out the ring class field because $K$ has class number one and its units are rational. With the matching origin and generator, the exact values are
$$
 F_i(x^*)=\tau^i Q,\quad Q=\operatorname{Tr}_{C_m}Y_\ell,\qquad
 \Psi(x^*)=D_2Q,\quad \Psi=\sum_{i=0}^{q-1}\binom i2 F_i.
\tag{1}
$$
An inverse ideal-action convention in the labeling inverts $\tau$ everywhere. The order of the second augmentation class is unaffected.

## The integral degree pairing and the actual weighted map

Let $F:J(X)\to E^q$ be induced by the $F_i$. In the standard polarizations the integer matrix $FF^\vee$ is
$$
                     A I_q+B{\bf1}{\bf1}^{\mathsf t},\qquad
 A=D(\ell-1)\big((\ell+1)^2-a_\ell^2\big),\qquad
 B=D(\ell-1)m\big(a_\ell^2-(\ell+1)\big).
\tag{2}
$$
To compute on full projective level first keep every line separately. Relative to common degree $DI$, the diagonal pairing of a single leaf with itself is $1$. Two distinct leaves are endpoints of a cyclic $\ell^2$-isogeny through their common parent: the dual first edge followed by the second is non-backtracking. The finite cover forgetting the other projective-frame data has constant degree. Thus the normalized mixed pairing is
$$
                  c=\frac{a_{\ell^2}-1}{\ell(\ell+1)}
                    =\frac{a_\ell^2-\ell-1}{\ell(\ell+1)}
$$
by the cyclic-segment Hecke correspondence, as in the [height calculation](2026-12-07-native-hecke-height-correlations-in-the-389a1-heegner-orbit.md). Equivalently the full projective level is transitive on ordered distinct leaves, and the norm of the sum over all leaves is that of $a_\ell\varphi$ on the parent. Divide full-level pairings by the degree down to $X$, after forming the invariant sums, which gives relative common factor $DI$. The $i,j$ entry is $DI\{m(1-c)\delta_{ij}+m^2c\}$, proving (2).

Both $A$ and $A+qB=D\ell(\ell-1)a_\ell^2$ are $p$-units. Therefore $FF^\vee$ is invertible on $p$-adic Tate modules and on $p$-primary rational point quotients over any good finite field away from $p$. In particular the original weighted map $\Psi$ is $p$-primitive on Jacobians, since its coefficient at $i=2$ is one. More precisely, for $p\ge7$ its geometric degree has exact valuation
$$
                            v_p(\deg\Psi)=a .
\tag{3}
$$
In fact with $v_i=\binom i2$, the degree is $A\sum_i v_i^2+B(\sum_i v_i)^2$. The sums are $\binom q3$ and $6\binom q5+6\binom q4+\binom q3$ for $\sum_i v_i$ and $\sum_i v_i^2$, respectively. For $1\le j\le5$ one has $\binom qj\equiv q(-1)^{j-1}/j\bmod p^{a+1}$. Hence $\sum_i v_i^2\equiv q/30\bmod p^{a+1}$ while the squared sum is zero at this precision. This proves (3). If $p\mid a_\ell$ instead, every entry of (2) vanishes modulo $p$ and this argument gives no corresponding primitivity assertion.

For good observers $r\ne p,\ell$ inert in $K$, $q\mid r+1,a_r$, the simultaneous finite Kummer images of **differences of supersingular points of $X$** under $F$ span $E[q]^q$, discarding the fixed primes from the full $389$-level auxiliary marking. Indeed the scalar-twisted full-level curve of Ihara maps to $X$ in degree with $p$-part trivial: on the $\ell$-side the connected full-level fiber has order $m/2$ after quotient by scalars, and the full $389$-mark contributes only fixed primes. Apply the supersingular generation argument of the [horizontal-mark note](2026-12-07-the-fixed-horizontal-second-heegner-mark-before-the-prime-to-p-trace.md) and then (2). All supersingular projective markings are rational over $\mathbf F_{r^2}$ since the supersingular model can be taken with scalar square Frobenius.

## What the supersingular test sees over the fixed parent

There is also a direct fixed-parent test with no appeal to the covering of all supersingular points at growing $\ell$-level. Fix $p,r$ as above with $q=p$, and take $\ell$ a sufficiently large inert prime with $p\parallel n$. Reduce the original parent to $s_0\in X_0(389)(\mathbf F_{r^2})$. Define the vector-valued function $b(L)$ on the actual $\ell$-lines of $s_0$ as the finite Kummer value of $\varphi(s_0/L)$, taking its values in $E[p]$. Its sum over all lines is zero: the Hecke sum equals $a_\ell\varphi(s_0)=O$, with no cusp torsion correction on 389a1. For large $\ell$ the $\ell$-neighbors of $s_0$ cover the full supersingular set on $X_0(389)$, so the differences of the $b(L)$ span $E[p]$ by the same Ihara argument. In particular the function is nonconstant.

Keep $s_0$ fixed and permit all projective choices of $\ell$-frame at this one parent. At least one of these frames gives nonzero Kummer value for the projectively labeled map $\Psi$ in (1). Here is an elementary proof that also describes the labeling issue. On $\mathcal P=\mathbf P^1(\mathbf F_\ell)$ put $w(L)=\binom{i(L)}2\bmod p$ for its Cartan orbit index $i(L)$. It is nonconstant and has sum zero. Let $M=\mathbf F_p[\mathcal P]$, $M^0=\ker(\mathrm{sum})$, and $\mathbf 1$ the constant line, contained in $M^0$ as $p\mid\ell+1$. The quotient $M^0/\mathbf 1$ is irreducible for $\mathrm{PGL}_2(\mathbf F_\ell)$. Indeed extend scalars to $\overline{\mathbf F}_p$ and restrict to the affine translations of $\mathbf F_\ell$ fixing infinity. There are $\ell-1$ distinct nontrivial one-dimensional translation characters, permuted transitively by the diagonal multiplicative subgroup; the translation-invariant space in $M^0$ is exactly $\mathbf1$ since $\ell=-1\bmod p$. Thus any nonzero submodule of the quotient is the whole quotient. The translates of $w$ and the constants consequently span $M^0$. If every framed pairing with $b$ were zero, then the vanishing of $\sum_L b(L)$ shows that $b$ annihilates $M^0$ coordinate by coordinate. It would be constant, a contradiction.

The frame supplied by this finite representation argument may conjugate the Cartan away from the one defined by the actual $K$-action. The distinguished lifts in (1) use that specific Cartan, and changing their origins only translates the original weights. Thus the primitive quotient (2) and the fixed-parent assertion locate the actual evaluation gap: an arbitrary projective relabeling of the same original $\ell$-neighbors need not calculate $D_2Q$ for the original ring class action.
