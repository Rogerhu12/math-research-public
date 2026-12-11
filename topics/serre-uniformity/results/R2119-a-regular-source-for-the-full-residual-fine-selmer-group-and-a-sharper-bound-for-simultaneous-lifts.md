# A regular source for the full residual fine Selmer group and a sharper bound for simultaneous lifts

Use $K_m,\Delta_m,\Gamma_m,N,U,R_m,R,B_m,B,D_R,k$ of [the matrix of fractions](R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields.md) for a sufficiently large actual non-CM exceptional pair. Write $n=p+1$, $s=p^{m-1}$, $a_m=|\Gamma_m|$ and $h_0(m),h_1(m)$ for the split class group dimensions in [the arbitrary-height theorem](R2119-the-same-residual-classes-lift-to-arbitrarily-high-selmer-levels-after-restriction.md). Use the full two-dimensional $M$ of [the residual theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md), with rational line $C$ and quotient $\mu_p$. Put
$$
   W_m=\{z\in H^1(K_m,M): z_v=0\ (v\mid p),\
                           z\text{ unramified at every finite }v\nmid p\}.
$$
The definition is independent of the receiving prime.

**Theorem.** There is an integer $r\ge0$ such that
$$
 \dim W_m=r a_m+O(s^2),\qquad
 h_0(m)\le\dim W_m\le h_0(m)+h_1(m).                                      \tag{1}
$$
There are maps
$$
                 R_m^r\xrightarrow{\phi_m} W_m
                               \xrightarrow{j_m} B_m^r                    \tag{2}
$$
with the following properties.

* The first map is $\Gamma_m$-equivariant, compatible with projection and corestriction, and has kernel and cokernel of dimension $O(s^2)$. Its generators are given under Shapiro over $\mathbf Q$ by a fixed column of cocycles with coefficients in $B\otimes M$.
* The second map is $\Delta_m$-equivariant. The composite in $N$-coordinates is given by a single fixed rectangular matrix over $R$ with $r$ independent rows over $D_R$.
* Given a fixed finite Galois extension $L/\mathbf Q$ containing $\mathbf Q(M)$, we may also arrange that $j_m$ kills the kernel of restriction to $K_m L$ at every level, including with the asserted property of the composite.

For any admissible receiver $t$ with infinite-order projective Frobenius, the codimension in the simultaneous lifting assertion (2) of [the cyclic-path theorem](R2119-arbitrary-selmer-heights-for-every-exceptional-pair-via-the-different-of-a-single-cyclic-path.md) is at most
$$
                            r a_m+O_t(s^2) .                               \tag{3}
$$
All its lifting heights work for this same codimension bound. The lower bound on the dimension inside the finite additive space, and hence the corresponding lower bound on the sum of rank and multiplicity of cyclic groups, can be taken to be
$$
                             (k-4-r)a_m-O_t(s^2).                          \tag{4}
$$

## 1. A finite system over the completed group algebra

Let $S$ contain $p$, infinity, and the bad primes of $E$. Write $G=G_{\mathbf Q,S}$ for the Galois group unramified outside $S$. The whole projective tower and $M$ factor through this group. Use
$$
          V_m=B_m\otimes_{\mathbf F_p}M,\qquad
            g(z\otimes v)=z\bar g^{-1}\otimes\rho_M(g)v ,
$$
where $\bar g$ is the image in $\Delta_m$. The left action of $B_m$ commutes with $G$. These are induced modules from $K_m$, by the usual untwisting using the action on $M$ and indexing the permutation basis by inverses. Shapiro identifies $H^1(G,V_m)$ with the classes over $K_m$ unramified outside $S$. Evaluation on $G_{K_m}$ at the identity coefficient gives this isomorphism. Projection in the coefficients corresponds to corestriction, and the left $\Delta_m$ action corresponds to transport, including the action on $M$. In particular for $\alpha\in G_{K_m L}$, the coefficient at $d^{-1}$ for a cocycle $A$ is
$$
                    \rho_M(\tilde d)\, a(\tilde d^{-1}\alpha\tilde d),
                  \qquad a=A|_{G_{K_m}}\text{ at the identity},            \tag{5}
$$
where $\tilde d$ lifts $d\in\Delta_m$. This follows directly from the cocycle law since $\alpha$ acts trivially on $V_m$. For these Shapiro conventions see also Morgan–Smith, [Field change for the Cassels–Tate pairing](https://doi.org/10.1007/s40993-024-00545-2), §4 and Appendix A.

The cocycle spaces $Z^1(G,V_m)$ can be represented in fixed generator coordinates, as kernels of one finite matrix over $R$ reduced to $R_m$. Here are details to justify the uniformity in $m$. Take the normal subgroup of $G$ fixing $K_1\mathbf Q(M)$ and replace it by its maximal pro-$p$ quotient. This does not change the cocycles since the action of this subgroup and the affine representation of any such cocycle have $p$-group image. Its maximal pro-$p$ quotient is finitely generated, by finiteness of the global additive characters unramified outside $S$ from class field theory and the pro-$p$ generator criterion. Adjoin finitely many representatives for the quotient to a generating set. One may prescribe values of a cocycle on these generators of the resulting profinite group and impose the relations. More explicitly a free profinite group on the generators has a unique cocycle for any values by the affine representation. Its value on any relation is linear over the left $B_m$ action, hence over $R_m$ in $N$-coordinates, and the linear maps are compatible in $m$ by uniqueness. Thus all relations give columns over $R$. Their right span is finitely generated since $R$ is right noetherian. Taking a finite generating list gives the desired system. Values on arbitrary group elements are likewise fixed linear functions in these coordinates by lifting each element to the free profinite group.

For $p$ impose the coboundary equations on a decomposition group, and for each other finite prime of $S$ impose them on inertia. Use one unknown zero-cochain in $V_m$ for each such local group. This is again a finite system in the same sense, since we may impose the equations on all elements and then use noetherianity. By local Shapiro, including its decomposition on inertia, these are exactly the conditions defining $W_m$. It is important that the equations on inertia allow a change of representative when the permutation action ramifies.

## 2. Quotients and independent rows

In the finite system let $Z_m$ denote the projection of its kernel onto the original generator coordinates, forgetting the local unknowns. Let $D_m^0\subset Z_m$ be the image of the global zero-cochains under coboundary. Thus $W_m=Z_m/D_m^0$. Use $Z_D,D_D^0$ for the same constructions with matrices evaluated over $D_R$, and put
$$
                           r=\dim_{D_R} Z_D/D_D^0 .
$$
All vector spaces over this division ring use left scalars. The inclusion of the coboundaries follows identically over $R$ by using the same zero-cochain for all local unknowns.

For a fixed matrix of rank $d$ over $D_R$, its rank at level $m$ is $d a_m+O(s^2)$ by the fixed-matrix estimate of [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md). This estimate applies to the kernel and to the kernel with all original coordinates set to zero. Subtracting their dimensions gives the estimate for the projected space $Z_m$ regardless of the size of the spaces of local invariants. Subtracting also the dimension of $D_m^0$ proves the asymptotic in (1).

Choose lifts of a basis of $Z_D/D_D^0$ to solutions with the local unknowns and clear common left denominators. The resulting integral rows give compatible cocycles $A$ and the maps $\phi_m$ in (2). On the generator coordinates choose a linear map to $D_R^r$ killing $D_D^0$ and taking these independent classes to the coordinate rows. Clear common right denominators on its matrix to obtain $q$ over $R$. This annihilates global coboundaries exactly and takes the rows to a common nonzero scalar times the coordinate rows. The resulting maps $q_m:W_m\to R_m^r$ satisfy the same matrix identities at each level. The fixed-rank estimate gives the kernel and cokernel bounds for $\phi_m$.

Choose the fixed complement $N$ as in the original projective module. Put
$$
                    j_m(z)=\sum_{g\in N} g\, q_m(g^{-1}z)
                              \in B_m^r .
$$
This is $\Delta_m$-equivariant, since $q_m$ is $\Gamma_m$-equivariant. Its composite with $\phi_m$ comes from a fixed matrix: transport by $g^{-1}$ is given on the chosen cocycle values by left multiplication, and the conjugations on $R$ in the $N$ coordinates are fixed. The identity columns give a nonzero scalar times the identity.

Finally the kernel of restriction to $K_m L$ is stable and has bounded dimension by inflation-restriction. Choose $\tau\in U$ of infinite order and $b$ fixed so that every conjugate of $\tau^{p^b}$ acts trivially on every such kernel, using the bounded dimensions and the pro-$p$ action. Postcompose $j_m$ with right multiplication by $\tau^{p^b}-1$ in each coordinate. This kills the kernel, since on the coset $R_m g$ the right action of $\tau^{p^b}$ multiplies the coefficient on the right by $g\tau^{p^b}g^{-1}$, and invariance under all left conjugates gives precisely this right invariance in the permutation basis. The multiplier is invertible in $N$ coordinates over $D_R$, preserving the asserted rank. This proves (2).

## 3. The improved lifting cost

The inequalities in (1) follow by projecting $W_m$ to the $\mu_p$ quotient. This image is unramified outside $p$ and zero at $p$, so has dimension at most $h_1(m)$ by restriction to $K_m(\mu_p)$ and class field theory. The kernel is exactly the space counted by $h_0(m)$: the rational subline map is injective globally and locally at $p$ by absence of $\mu_p$, and on inertia away from $p$ by unramifiedness of $M$.

In §2 of the arbitrary-height theorem the group $T_l(m)$ imposes membership in the local torsion Kummer images over $p$. The proof of (6) there first lifts a subspace of codimension at most one of $T_l(m)[p]$ to residual classes, then imposes vanishing at $p$ and unramifiedness at $t$, at cost $O_t(s^2)$ independent of $l$. At that stage all the resulting residual classes already belong to $W_m$. Thus we can stop before projection to the endpoints, giving
$$
                       \dim T_l(m)[p]\le\dim W_m+O_t(s^2).
$$
The same argument works for every exceptional pair by §2 of the cyclic-path theorem. Taking the common annihilator as in §3 of the arbitrary-height theorem gives (3). The additive source has dimension $k a_m+O(s^2)$ before finiteness and splitting, which together cost at most $4a_m+O_t(s^2)$ by (1) of the original projective module and the count of receiver places. This proves (4) and its rank consequence.
