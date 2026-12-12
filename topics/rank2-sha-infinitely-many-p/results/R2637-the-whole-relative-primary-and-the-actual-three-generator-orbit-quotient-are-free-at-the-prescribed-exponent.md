# R2637 — The whole relative primary and the actual three-generator orbit quotient are free at the prescribed exponent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-whole-relative-primary-and-the-actual-three-generator-orbit-quotient-are-free-at-the-prescribed-exponent.md)。以下保留全部证明正文。

# The whole relative primary and the actual three-generator orbit quotient are free at the prescribed exponent

Use the fields, point and parameters of [the three-generator construction](../notes/2026-12-12-one-three-generator-cm-orbit-with-full-inert-spectrum-and-the-exact-original-restriction-kernel.md). In particular $A:y^2=x^3+225$, $n=p^m$, $U/K$ has group $G=C_n^3$, $I$ is the first factor at the inert prime $q$, and $D,D_0$ are the reflection fields of $U,U^I$. Suppose
$$
     s_p=2k+2,\qquad 1\le k,\qquad 2k+2\le p+1 .
$$
This still covers all large ordinary candidates and a relative density-one set of inert candidates. Put
$$
   b=\sum_{j=1}^k j^2,\qquad
   V=\ker(\operatorname{Res}_{D/\mathbf Q} A
           \longrightarrow\operatorname{Res}_{D_0/\mathbf Q} A).
$$
Write $O$ for one CM component ring, $R=O[G]/N_I$, $T$ for the actual point projected to $U$, and $H$ for the corresponding completed component of the kernel of the point norm from $U$ to $U^I$.

**Theorem.** There is a quotient $J$ of $R$, free of rank $b$ over $O/n$, with
$$
             H/RT\simeq J,\qquad
      (\operatorname{coker}M)_{\rm tors}\simeq J\oplus J            \tag{1}
$$
as $R$-modules, where $M$ is the single transverse differential, and torsion means $O$-torsion. Consequently
$$
 \operatorname{rank}V(\mathbf Q)=n^2(n-1),\qquad
               \Sha(V/\mathbf Q)[p^\infty]\simeq(\mathbf Z/n)^{2b}. \tag{2}
$$
This computes the full group on an abelian variety of dimension $n^2(n-1)$, including all integral intersections of character components. Its rank and finite group statements hold at every simultaneous lower truncation.

## The homogeneous Pfaffian ideal

Use the alternating representative lifting the actual vector given by [the integral vector theorem](../notes/2026-12-12-the-actual-odd-single-inert-trace-is-a-unit-times-the-entire-pfaffian-vector.md) with the old split variables retained and then projected to $G$, as justified in [the common projection theorem](../notes/2026-12-12-one-inert-conductor-with-split-variables-realizes-every-primitive-finite-selmer-vector-at-both-study-types.md). Lift the matrix alternately to
$$
      \Lambda=O[[X_0,X_1,X_2]],\qquad X_j=\sigma_j-1 ,
$$
with $\sigma_0$ generating $I$. Its size is $2k+1$. Write $\widetilde M$ for this lift, $w$ for the signed Pfaffian vector and $J_*=\Lambda/(w)$. We will prove $J_*$ is finite free over $O$ of rank $b$.

First reduce modulo $p$ and take the linear part of the matrix. Up to invertible constant changes of source and target and a common coordinate scale, this is the three-dimensional linear family $B_a$ in the three-generator construction. Indeed at the residue field a change of minimal models acts this way since the constant differential vanishes there. We need that the linear matrix has rank $2k$ at every **geometric** nonzero direction. Its submaximal Pfaffians in the trace-form bases are the coordinates of $w(a)$ from that construction up to one nonzero scalar. To check this as a polynomial identity, one may work in the split embedding coordinates of the finite field. The trace form there is the alternating sum of edges between consecutive Frobenius coordinates, with edge weights the conjugate linear forms
$$
                    r_0\beta^2+r_1+r_2\beta .
$$
Deleting one vertex of this odd cycle gives a path with unique perfect matching. Its product takes $k$ consecutive factors in the order by steps of two. This works also for a triangle. At a nonzero geometric direction at most two of the distinct factors vanish, because a nonzero polynomial of degree at most two has at most two distinct roots. After removing at most two vertices of a cycle of $2k+1$ factors in step-two order, some run has at least $k$ surviving factors: for two removed factors the two runs have total length $2k-1$. This proves the rank assertion. Rank is preserved under the constant basis changes above.

Let $P$ be the polynomial ring over the residue field in the three variables, $M_1$ the linear alternating matrix in our actual bases and $w_1$ its signed submaximal vector. The complex
$$
 0\longrightarrow P(-2k-1)\xrightarrow{w_1}
 P(-k-1)^{2k+1}\xrightarrow{M_1}P(-k)^{2k+1}
 \xrightarrow{w_1^t}P
$$
is exact before its final term. Here is a direct check. Off the origin one Pfaffian is a unit locally, and splitting the invertible even block proves exactness. The leftmost map is injective. The cokernel of that map has depth at least two at the origin by the depth lemma, so the finite-length homology in the next term vanishes. The cokernel at the following term now has depth at least one by the same lemma, killing the last possible positive homology. Thus the Hilbert series of the final quotient is
$$
           \frac{1-(2k+1)t^k+(2k+1)t^{k+1}-t^{2k+1}}{(1-t)^3}.
$$
Its coefficients through degree $k-1$ are $\binom{i+2}2$ in degree $i$, followed by the reverse list omitting the central entry. It ends in degree $2k-2$, and its value at one is $\binom{k+2}3+\binom{k+1}3=b$.

## The formal lift and its actual norm relations

Over $\Lambda/p$ take the analogous Pfaffian complex on the full reduced matrix, with the adic filtration shifted by the same degrees. Its initial complex is the preceding one. Successively subtract lifts of the homogeneous preimages of the lowest terms of cycles. Completeness gives exactness in positive degrees. The image at the last differential has initial ideal generated by $w_1$: if the leading terms in a presentation cancel, the vector of leading coefficients is a syzygy in the homogeneous complex and subtracting its lifted boundary increases the order of that presentation. Iterate up to the order of the given nonzero image. Hence $J_*/p$ has length $b$ and its variable ideal has power $2k-1$ zero.

Over $\Lambda$ the lifted Pfaffian complex is likewise exact in positive degrees and resolves $J_*$. Indeed the reduction modulo $p$ is exact in those degrees, so the long exact homology sequence and Nakayama give vanishing, and the same sequence gives $J_*[p]=0$. Lifting a basis modulo $p$ and expanding successively in powers of $p$ proves finiteness over $O$ by completeness. Thus $J_*$ is free of rank $b$.

On $J_*$ each $X_i^{2k-1}$ lies in $pJ_*$. We have $2k-1<p-1$. In the expression
$$
       \frac{1}{n}\sum_{a=0}^{n-1}(1+X_i)^a
        =1+\sum_{j=2}^n\frac1j\binom{n-1}{j-1}X_i^{j-1}             \tag{3}
$$
every nonconstant term belongs to the maximal ideal of $J_*$. In fact $j-1>(2k-1)v_p(j)$ whenever $j\ge2$, by $p^l-1\ge l(p-1)$. This gives the stated integrality and leaves a positive variable power. Therefore the three relations cutting out $R$ act on $J_*$ as
$$
            n u_0,\qquad n X_1u_1,\qquad n X_2u_2
$$
with units $u_i\in J_*$. They are a regular sequence in $\Lambda$ before this quotient, by the successive distinguished monic equations in separate variables.

## Two computations of the same homology

Compute $\operatorname{Tor}^\Lambda_i(J_*,R)$ using the Koszul resolution of $R$. On $J_*$ invertible operations on the three entries turn the list into $(n,0,0)$. Since multiplication by $n$ is injective, the homology in degrees $0,1,2,3$ is respectively
$$
                    J,\quad J^2,\quad J,\quad 0 ,
                 \qquad J=J_*/nJ_* = R/(w) .
$$
Here $J^2$ denotes a direct sum of two copies. These identifications respect the $R$-action since the action is induced from $\Lambda$.

Instead compute using the Pfaffian resolution of $J_*$. After specialization the degree-two group is exactly $H/Rw$ by the compact identification and fullness of the point spectrum. The actual vector is a unit times $w$. The degree-one group is the kernel of the map $\operatorname{coker}M\to R$ given by $w^t$. This kernel is precisely the $O$-torsion, since the target is torsion free and the row is nonzero on every characteristic-zero component. This proves (1).

The norm-kernel duality of [the cyclic computation](../notes/2026-12-12-the-entire-real-norm-kernel-at-prime-power-depth-and-the-index-of-one-original-inert-orbit.md) applies to $I$ over the field of the other two coordinates. Indeed the descent to the reflection field gives, after base change to $K$, the norm kernel over $U^I$ followed by restriction of scalars to $K$. The dual quotient by the diagonal is carried isomorphically to this kernel by $\sigma_0-1$, and the extra permutation factors are self-dual. The $O$-linear dual of $R$ is free of rank one over $R$ by the product of the cyclic norm-quotient pairing and the regular pairings. Thus the terminal torsion gives the dual of the ordinary primary, with no divisible component by fullness. Taking the two CM components together doubles the indicated integral multiplicity, and $\sqrt{-3}$ exchanges reflection signs isomorphically at $p$. This proves (2), also at the lower truncations by the same linear matrix and norm calculation.

In particular the orbit quotient here grows linearly in depth with coefficient depending on the residual dimension. This coefficient alone does not distinguish finite from divisible original classes of the same residual dimension.
