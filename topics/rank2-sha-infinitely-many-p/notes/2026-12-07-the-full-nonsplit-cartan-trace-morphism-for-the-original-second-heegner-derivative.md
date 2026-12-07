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


## Saturation at every trace $a_\ell$, including $a_\ell=0$

There is also a cusp calculation which proves primitivity when the pairing (2) is zero modulo $p$. Write $P:X\to E$ for the original parametrization on the parent; $\sum_{i=0}^{q-1}F_i=a_\ell P$ as homomorphisms from the Jacobian. Discard fixed primes below the nonunit Manin factor of $\varphi$, or dividing $2\cdot389$, and use the good integral models at $p\ne\ell$. For all $j\ge1$ and integers $v_i$ one has
$$
 \sum_i v_iF_i\in p^j\operatorname{Hom}_{\mathbf Q}(J(X),E)
 \quad\Longleftrightarrow\quad
 \text{there is }c\in\mathbf Z/p^j
 \text{ with } v_i\equiv c\bmod p^j\text{ for every }i,\quad
             ca_\ell=0\bmod p^j .
\tag{4}
$$
In particular $\Psi$ is geometrically $p$-primitive also at the supersingular auxiliary primes. In this terminology geometric primitivity means that even over $\overline{\mathbf Q}$ the morphism does not factor through multiplication by $p$; such a factor, if present on the Jacobian, is unique and descends to $\mathbf Q$.

Here is the Fourier calculation at the cusp. A $p^j$-divisible homomorphism pulls an integral invariant differential on $E$ to a differential divisible by $p^j$ on the good model, by the Néron mapping property. Pull further to full $\ell$-level and work on the Tate curve with parameter $t^\ell$. Choose the projective frame represented by $(\zeta_\ell^s,t)$ for any $s\in(\mathbf Z/\ell)^\times$; the preimage of the nonsplit group has surjective determinant, so the full framed test may use all Weil pairing components. On the leaf generated by $\zeta_\ell^{su}t$, with $u\in\mathbf F_\ell$, the new Tate parameter is $\zeta_\ell^{su}t$, and the $389$-mark at this cusp remains the standard multiplicative cyclic subgroup. Its differential written in $dt/t$ has first coefficient $C_\varphi\zeta_\ell^{su}$, where $C_\varphi$ is a $p$-unit. The vertical leaf has parameter $t^{\ell^2}$ and gives no first term. Thus, writing $v(u)$ for the weight of this finite line in the fixed labels, all its nonzero additive Fourier coefficients
$$
                 \sum_{u\in\mathbf F_\ell}v(u)\zeta_\ell^{su}
$$
are zero modulo $p^j$. Fourier inversion over the unramified coefficient ring containing $\mu_\ell$ makes $v(u)$ constant modulo $p^j$, since $\ell$ is invertible. Each $C_m$-orbit contains at least one finite line: $m$ is even as $q$ is odd. Hence all $v_i$ are the same $c$. The parent differential on the same chart has coefficient $C_\varphi\ell$ at $t^\ell$, a $p$-unit. Subtracting the divisible parts and using the Hecke sum identity now forces $ca_\ell=0\bmod p^j$. Conversely that identity directly divides the indicated combination in the integral homomorphism group. This proves (4).

More generally the $q$ maps $P,F_0,\ldots,F_{q-2}$ are independent modulo $p$ in that homomorphism group, for **all** $a_\ell$. Indeed the parent has no $t^1$ term, so the preceding argument forces the $F_i$ coefficients to be congruent to the omitted coefficient $0$. Then the coefficient on $P$ also vanishes. The analogous calculation holds modulo $p^j$. For every large $p$ the representation $E[p]$ is absolutely irreducible with endomorphism ring $\mathbf F_p$. For the vector $G$ of these $q$ maps this implies $G^\vee:E^q\to J(X)$ is injective on $E[p]^q$. A nonzero kernel on $p$-torsion would contain a copy of $E[p]$ given by a fixed nonzero row of scalars, since $E[p]^q$ is a sum of isomorphic simple Galois modules. The corresponding row of dual morphisms would then kill $E[p]$, hence factor through $E/E[p]\xrightarrow{\sim}E$, i.e. be divisible by $p$. Dualizing contradicts the independence just shown. Therefore $G$ is surjective and its geometric kernel has component group prime to $p$. The same injection on $p$-torsion holds upon good reduction away from $p$, by finite étaleness; Lang's theorem on the connected kernel gives surjectivity on finite-field point quotients modulo $p^j$. The supersingular differences consequently generate all $q$ factors for $P,F_0,\ldots,F_{q-2}$ also at $p\mid a_\ell$. To recover the actual last leg one uses $F_{q-1}=a_\ell P-\sum_{i<q-1}F_i$. These conclusions control the maps and the full supersingular test. The value in (1) is still on the fixed original CM lift.
