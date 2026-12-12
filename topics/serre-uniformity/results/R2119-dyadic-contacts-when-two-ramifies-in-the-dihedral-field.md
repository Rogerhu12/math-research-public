# The dyadic contact criterion when two ramifies in the dihedral field

Let $p>73$ be prime, $p\equiv1\bmod4$, $K=\mathbf Q(\sqrt{-p})$ and $C=\operatorname{Cl}(K)=C_2\times C_o$, with cyclic dyadic part of order $n$ and odd part of order $m$. Write $r$ for the class of the ramified prime above two. It has order two, since a principal ideal of norm two is impossible by the norm form. Let $H/K$ be the unramified class field of $C_o$ and $F$ the cyclic quartic subfield of $\mathbf Q(\zeta_p)$. Put $L=HF$. The fields $F$ and $H$ are disjoint over $\mathbf Q$: the unique quadratic subfield of $H$ is $K$, while that of $F$ is $\mathbf Q(\sqrt p)$. In particular $\operatorname{Gal}(L/KF)=C_o$.

Use $X=X_{\rm ns}^+(p)$ and $J=\operatorname{Jac}X$. Let $P,Q$ be rational sources meeting the multiplicity-one leaves of rational vertices $x,y$ at $p$. The action of $r$ on the rational vertices is the rational two-isogeny involution of [the class torsor theorem](R2119-dihedral-residual-support-on-the-rational-supersingular-locus.md).

**Theorem (proved).** If the sections of $P,Q$ on the good model agree modulo four and $x\ne y$, then
$$
          \dim_{\mathbf F_2}\operatorname{Cl}(L)/2\operatorname{Cl}(L)
                                \ge 2m/3-1 .                     \tag{1}
$$
All the classes counted are in nontrivial $C_o$-components. For sufficiently large $m$ this gives an infinite unramified two-tower over $L$, hence an infinite class field tower over the degree-eight field $KF$. This statement does not require or assert that $m$ tends to infinity.

**Application.** Suppose a single actual source $P$ has odd dyadic unit invariant $j(P)$. By the ordinary contact argument in §1 of [the dyadic contact theorem](R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower.md) (which uses no restriction modulo four in the ordinary contact argument), $p$ is inert in $\mathbf Q(\sqrt{-7})$, and $P$ agrees modulo four with the rational CM section $Q_i$ of invariant $J_i$ specified by
$$
            J_0=-3375,\qquad J_1=16581375,\qquad
                           j(P)\equiv J_i\pmod4.
$$
If (1) fails one necessarily has
$$
                     j(P)\equiv J_i\pmod p .
$$
In particular the residue modulo four specifies the required residue at $p$.

## 1. Doubling over an unramified extension

Put $D=[P-Q]$. By the relative Abel map $D$ is in the formal kernel modulo four. For a good abelian variety at two, every such point is divisible by two over a finite unramified extension. Indeed write the doubling series in formal coordinates as $[2](z)=2z+Q_2(z)+O(z^3)$ with homogeneous quadratic part $Q_2$. Over $\mathbf F_2$ doubling is Verschiebung after Frobenius, so the reduction of $Q_2(z)$ is the differential of Verschiebung applied to the coordinatewise square of $z$. To divide a point with coordinates $4u$, solve
$$
                    [2](2z)/4=u .                               \tag{2}
$$
The restricted series on the left reduces to $z+Q_2(z)$, an additive endomorphism of a vector group with identity differential. It is surjective on geometric points since its image is an open subgroup of a connected group. A solution therefore exists over a finite residue extension, and Hensel's lemma lifts it to the corresponding unramified extension. Thus the Kummer class of $D$ is unramified at two.

## 2. The detected characters

Write $C_2=\langle a\rangle$. In the coordinates of [the common CM support theorem, §2](R2119-one-cm-trace-with-large-common-support-for-every-rational-source.md) the vertex $x$ is the unordered pair
$$
                (a^u,b),\ (a^{1-u},b^{-1}),\qquad b\in C_o .
$$
Choose the representative with $u$ even. Likewise use $(a^v,c)$ with $v$ even for $y$. By [the full component calculation](R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part.md) the geometric component group modulo two is $B^0/2B^0$ on geometric vertices: the additional relation has order $(p-1)/\gcd(12,p-1)$ in the quotient by $(p-1)B^0$, so its reduction modulo two is zero. Project its Frobenius-fixed part to rational coordinates modulo two and embed the pair columns in $k[C]$ with $k=\overline{\mathbf F}_2$. As in [the integral simple-zero toric calculation](R2119-all-rational-supersingular-differences-in-the-simple-zero-toric-lattice.md), odd split prime operators act by $z+z^{-1}$ for the corresponding ideal class $z$, inert ones by zero, and $T_2$ acts by $r=a^{n/2}$. All these calculations are on the mod-two rational coordinates, so contributions from nonrational pairs disappear.

For a character $\chi$ of $C_o$ the image of the first pair on the $\chi$ component is
$$
                 q_x=\chi(b)a^u+\chi(b)^{-1}a^{1-u}
                                      \quad\text{in }k[C_2].
$$
The residual eigenvalues of the odd good operators there are the traces of $\operatorname{Ind}_{K}^{\mathbf Q}\chi$, since the dyadic group acts unipotently. Thus every nontrivial $\chi$ for which the indicated component $q_x-q_y$ of $D$ is nonzero is detected by the specialization of $D$. The two summands of opposite parity are on disjoint supports, so if $u\ne v$ every character is detected, otherwise only $\chi(b/c)=1$ can fail. Distinctness implies $b/c\ne1$ in the latter case. The group $C_o$ has odd order, so in either case at least $2m/3-1$ nontrivial characters are detected.

## 3. Passage through a filtration at a ramified prime

Fix a detected nontrivial $\chi$. As in the dyadic contact theorem, project $J[2]$ to the local factor for the corresponding system of odd good operators. Over $k$ the resulting representation $W$ has as constituents the irreducible
$$
                              V_\chi=\operatorname{Ind}_{K}^{\mathbf Q}\chi
$$
and its coefficient conjugates. The projected Kummer class of $D$ is nonzero by its nonzero component modulo two. Its local restriction at two is unramified by (2), and it is unramified at the other primes outside $p$. Here local invariants at two on $V_\chi$ need not vanish. We show instead that taking inertia invariants at two is exact on the subquotients in this filtration.

In fact $\chi$ is locally trivial over $K$ at two, because the prime over two has class of order two. Thus the restriction of each constituent at two is the two-dimensional permutation representation for the ramified quadratic extension $K_2/\mathbf Q_2$. Take $i$ in inertia mapping to its nonidentity element. On each constituent $i-1$ has rank one.

On $W$ inertia acts through the ordinary connected--étale filtration. To justify ordinarity, a nonordinary weight-two summand at the good prime two has locally irreducible residual representation by the finite-flat criterion of F. Calegari and M. Emerton, [*Elliptic curves of odd modular degree* (2009), Remark 1.9](https://www.math.uchicago.edu/~fcale/papers/moddeg2.pdf), as used in the full rational torsion theorem. This is impossible for the permutation representation here. In particular $T_2$ is a unit on the localized two-divisible group. Alternatively to see the passage from this unit to the ordinary filtration, on its special fibre the two endomorphisms Frobenius and Verschiebung have sum $T_2$ and product $2$. On the two-torsion the invertible sum and zero product split the group scheme into the parts on which respectively Frobenius and Verschiebung are invertible, étale and multiplicative respectively. The connected--étale sequence on the two-divisible group over $\mathbf Z_2$ therefore has multiplicative-type kernel, by duality and étaleness of its dual. Thus modulo two both the submodule and the quotient are unramified. This argument works on the localized summand since integral endomorphisms extend to the good model and a completed idempotent acts compatibly at each finite depth.

It follows that $W$ has a subspace on which inertia acts trivially, containing every $(j-1)W$ for $j$ in inertia. This property passes to every subquotient $U$ of $W$. In particular $(i-1)^2=0$ on $U$. The rank of $i-1$ is at least the sum of its ranks on the simple factors, by the filtration, so is at least $\dim(U)/2$. Thus
$$
                 U^{I_2}=\ker(i-1)=(i-1)U .                       \tag{3}
$$
The inclusion of the image in the invariant subspace uses the stated two-step property for the whole inertia group. Formula (3) gives surjectivity on inertia invariants for every surjection of subquotients.

Now descend a nonzero cohomology class through a composition series over the Galois group unramified outside $2,p$. If its projection to a simple quotient is zero, lift it to the kernel. When the previous class was unramified at two the lift is still unramified there, by injectivity in degree one on inertia from the surjectivity just proved. Induction gives a nonzero class unramified outside $p$ for one constituent and hence, by a coefficient automorphism, for $V_\chi$.

## 4. The fixed field

Restriction to $H$ is nonzero by the same inflation-restriction argument for an odd normal subgroup as in the dyadic contact theorem. It gives both inverse characters on the elementary abelian extensions of $H$ unramified outside $p$. The extension $L/H$ has ramification index two at $p$. Indeed $F/\mathbf Q$ is totally ramified cyclic quartic there, $H/\mathbf Q$ has inertia of order two, and the combined tame inertia is cyclic and projects onto both, thus has order four. Restriction therefore kills the possible quadratic ramification at $p$. It kills no nontrivial $C_o$-character since $L/H$ is central relative to $C_o$ over $K$. Class field theory proves (1), as distinct odd characters give independent directions. Since $[L:\mathbf Q]=8m$, the linear lower bound eventually satisfies the Golod--Shafarevich criterion. The extension $L/KF$ is unramified abelian by base change from $H/K$, proving the tower assertion.
