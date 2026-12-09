# The actual cubic phase excludes a shared auxiliary rotation field

**Status: proved.** Session Astra-serre-272e3495-20261206.

Let $E/\mathbf Q$ be non-CM, let $p>37$ be an actual nonsplit-normalizer prime with rotation field $M=\mathbf Q(\sqrt{-3})$, and put

$$
 D=D_p=\mathbf Q(\mathbf P E[p]),\quad n=p+1,\quad
 H=M(\sqrt[3]{\Delta})=M(\sqrt[3]{j(E)}).

$$
Equality in the last expression is equality of fields; $j(E)=c_4^3/\Delta$. Let $\ell>37$, $\ell\ne p$, be another actual nonsplit-normalizer prime, and suppose $\ell\equiv5\bmod6$. Write $D_\ell=\mathbf Q(\mathbf P E[\ell])$, $m=\ell+1$.

The [canonical auxiliary marking theorem](R2119-canonical-auxiliary-marks-the-actual-cubic-phase-and-the-transitive-hecke-obstruction.md) constructs actual marked $p\ell$-neighbors $Z_{U,W}$, indexed by a $p$-line $U$ and an $\ell$-line $W$, on

$$
 B':y^2=x^3-1728\Delta .

$$
They belong to $B'(DD_\ell)$ and are permuted without an additional phase. Choose once $\lambda^3=\Delta^{-1}$ and put

$$
 P_{U,W}=(\lambda^2x(Z_{U,W}),\lambda^3y(Z_{U,W}))
       \in B(DD_\ell H),\qquad
 B:y^2=x^3-1728/\Delta .

$$
This is the same actual $B$ as for the original $p$-neighbors. Define the $M$-linear space

$$
 {\cal W}_{p,\ell}=\operatorname{span}_M\{P_{U,W}\}
       \subset B(DD_\ell H)\otimes_{\mathbf Z}\mathbf Q .

$$
It includes all weighted sums of these points, with any actual relations already imposed.

There is an absolute constant $P_0$ such that the following assertions hold.

1. If $p>P_0$ and $D\cap D_\ell\ne M$, then
   
$$
                  {\cal W}_{p,\ell}^{G_D}=0.                 \tag{1}
   
$$
   In particular (1) holds when the two projective fields have the **same nontrivial $S_3$ quotient**. Its three bare auxiliary orbits do not yield any point of this span over $D$.

2. For $p>P_0$, a nonzero space ${\cal W}_{p,\ell}^{G_D}$ requires all of
   
$$
   K_\ell=M,\qquad D\cap D_\ell=M,\qquad
   D_\ell\cap DH=H_\ell,\quad [H_\ell:M]=3,                    \tag{2}
   
$$
   where $H_\ell$ is the unique cubic rotation subfield of $D_\ell/M$. Thus the phase field must already lie in $DD_\ell$.

3. If also $\ell>P_0$, write $H_p$ for the cubic rotation subfield of $D/M$. In (2) the three fields $H_p,H_\ell,H$ are pairwise distinct, and
   
$$
       \operatorname{Gal}(H_pH_\ell H/M)\simeq C_3^2.         \tag{3}
   
$$
   Equivalently, with actual nontrivial cubic characters $\xi_p,\xi_\ell,\kappa$ cutting out these fields, one has
   
$$
                     \xi_\ell=\xi_p^a\kappa^b,\qquad
                       a,b\in\{1,-1\}.                       \tag{4}
   
$$
   This is a mixed plane of **two large rotation fields and the original three-division resolvent**. It is not the previously excluded mixed plane made out of $E[2]$ and $E[3]$.

4. In the only surviving configuration (2), the auxiliary star over $DH$ has three orbits of size $m/3$. After the actual phase and descent to $D$, their three traces supply at most **one** $M$-line for each fixed $U$. Consequently ${\cal W}_{p,\ell}^{G_D}$, as an $M[C_n]$-module, is a quotient of the regular module $M[C_n]$. Each complex character has multiplicity at most one in this single auxiliary span. This does not compare that line with the existing line from the original $p$-neighbors.

The constant $P_0$ is the maximum of the absolute thresholds already proved in [R2054](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md) and [R2055](R2055-an-absolute-prime-bound-for-all-original-eisenstein-rational-cubes.md), together with $37$. Those are prior inputs. The present statement applies to integral and nonintegral $j(E)$, and imposes no bound on its height or support.

## 1. The phase must occur in the actual composite projective field

First assume $H/M$ has degree three and $H\not\subset D$. If $H\not\subset DD_\ell$, the extension $DD_\ell H/DD_\ell$ has degree three. Its nonidentity element $\tau$ fixes $M,D,D_\ell$, fixes every actual $Z_{U,W}$, and sends $\lambda$ to $\zeta\lambda$ for one $\zeta\in\mu_3\setminus\{1\}$. It therefore acts on every $P_{U,W}$ by the same nonidentity cubic CM automorphism:

$$
               \tau P_{U,W}=[\zeta^2]P_{U,W}.

$$
Here the convention is that the CM automorphism $[u]$ has differential $u$; its coordinates on a short model are $(u^{-2}x,u^{-3}y)$. For $u=\zeta^2$ this scales $x$ by $\zeta^2$ and leaves $y$ fixed.

The action on ${\cal W}_{p,\ell}$ is $M$-linear, since $\tau$ fixes $M$. The endomorphism $[\zeta^2]-1$ is invertible on every $M$-vector space of points tensored with $\mathbf Q$. Hence this space has no $\tau$-invariant vector, and (1) follows whenever $H\not\subset DD_\ell$. This argument is valid even if many relations among the marked points are present. In particular, a bare orbit count is not a substitute for the phase condition

$$
                         H\subset DD_\ell.                  \tag{5}

$$

For $p>P_0$, the assumptions at the start of this section are automatic. If $H=M$, then $j(E)$ is a rational cube (a rational cube class cannot become trivial in an extension of degree two), excluded by R2055. If $H\subset D$, it is the unique cubic rotation subfield of $D/M$, and R2054 applies to this same original field. Thus

$$
             [H:M]=3,\qquad H\cap D=M,\qquad
                 \operatorname{Gal}(DH/M)=C_n\times C_3.      \tag{6}

$$

Complex conjugation inverts both factors in (6), so $DH/\mathbf Q$ is generalized dihedral with rotation field $M$. Every surjection of this group to $S_3$ has quadratic subfield exactly $M$: its abelian normal rotation subgroup must map onto the unique abelian normal subgroup $A_3$ of $S_3$, and complex conjugation maps to a reflection.

## 2. Adding the phase cannot enlarge an already shared $S_3$

Put $L=D\cap D_\ell$ and $T=DH\cap D_\ell$. Since $D,DH,D_\ell$ are Galois over $\mathbf Q$, restriction gives

$$
                         [T:L]\mid[DH:D]=3.                 \tag{7}

$$
Moreover

$$
 [DD_\ell H:DD_\ell]=\frac{[DH:D]}{[T:L]}.

$$
Thus (5) holds exactly when $[T:L]=3$.

The [two-large-prime intersection theorem](R2119-only-a-common-cubic-rotation-quotient-can-split-another-large-cartan-star.md) proves that $L$ is $\mathbf Q$, an imaginary quadratic field, or an $S_3$ field. We examine exactly these possibilities.

If $L=\mathbf Q$ and $T\ne L$, (7) would make $T/\mathbf Q$ a cyclic cubic quotient of the dihedral group $\operatorname{Gal}(D_\ell/\mathbf Q)$. Its abelianization has exponent two, so this is impossible.

If $L$ is quadratic and $T\ne L$, the order-six quotient $T/\mathbf Q$ of that dihedral group must be $S_3$, since a cyclic order-six quotient is again impossible. The final observation of §1 then forces $L=M$. In this case $M\subset D_\ell$ forces $K_\ell=M$. Indeed the other two quadratic subfields of $D_\ell$ both ramify at $\ell$: they are $\mathbf Q(\sqrt{\ell^*})$ and its product with $K_\ell$, while $K_\ell$ is unramified at its own coefficient. Since $M$ is unramified at $\ell>37$, neither of those two can be $M$. The field $T$ is the unique $S_3$ quotient $H_\ell$ of $D_\ell$.

Finally suppose $L/\mathbf Q$ is $S_3$. Then its quadratic field is $K_p=K_\ell=M$. If $T\ne L$, it has degree eighteen over $\mathbf Q$. As a nonabelian quotient of $\operatorname{Gal}(D_\ell/\mathbf Q)$, it is dihedral with a cyclic rotation subgroup of order nine. The exact local part of the cited intersection theorem gives

$$
                 \min\{v_3(p+1),v_3(\ell+1)\}=1.             \tag{8}

$$
If $v_3(\ell+1)=1$, the cyclic rotations of $D_\ell$ have no quotient of order nine. If $v_3(p+1)=1$, the three-primary part of $C_n\times C_3$ in (6) has exponent three and likewise has no cyclic quotient of order nine. Both alternatives contradict the proposed $T$. Therefore $T=L$, even though the auxiliary star over $D$ has three bare orbits. Section 1 kills their entire descended $M$-span.

This proves (1)–(2) without assuming linear disjointness of the full division fields and without discarding the cubic phase.

## 3. Identifying the remaining mixed plane

In (2), the degree-three subextensions of $DH/M$ are the lines in the character plane generated by the cubic quotient of $C_n$ and by the $C_3$ of $H$. The line $H_\ell$ cannot be $H_p$, because $D\cap D_\ell=M$. If $\ell>P_0$, R2054 applied at $\ell$ also excludes $H_\ell=H$. The only remaining lines are the two mixed ones, proving (3)–(4).

This reduction is distinct from the old abelian-intersection result for the complete six-power tower. The note [on that complete tower](../notes/2026-12-07-abelian-intersection-of-the-complete-six-power-and-large-prime-division-towers.md) already cites Moon-Black's preprint arXiv:2612.00111 and uses R2054, R2056 and R2062 to exclude the relevant single and mixed small-level fields. It does not identify the new auxiliary $H_\ell$ with the field of $E[2]$. Such an identification has not been made here.

## 4. Three proper orbits give one descended auxiliary line

In (2), fix $U$. The image of $G_D$ on the $\ell$-lines is the full rotation group $C_m$, acting regularly. The image of $G_{DH}$ is its unique subgroup $C_{m/3}$; its three orbits are the cosets. The character describing the action on $\lambda$ is nontrivial on $C_m/C_{m/3}$, since (5) holds and $H\not\subset D$.

One can work first in the free $M$-module on the actual labels, with this same permutation action and the same common CM phase, and only then quotient by point relations. The $G_{DH}$-invariants have basis the three orbit sums $R_0,R_1,R_2$. If a generator of the quotient sends

$$
                       R_j\longmapsto[\zeta^2]R_{j+1}
                         \quad(j\bmod3),

$$
its invariant line is generated by

$$
                      R_0+[\zeta^2]R_1+[\zeta]R_2.           \tag{9}

$$
The traces of the individual $R_j$ are CM multiples of (9). Invariants are exact in characteristic zero for the finite acting group, so imposing the actual point relations can reduce this dimension and cannot increase it.

Do this for all $n$ labels $U$. The rotation group $C_n=\operatorname{Gal}(D/M)$ permutes their one-dimensional formal invariant spaces regularly. A monomial representation on lines indexed by a free transitive $C_n$-set is the regular representation: choose one nonzero basis vector and transport it by $C_n$; after $n$ steps it returns to itself because this is an actual action of $C_n$. Hence the free descended module is $M[C_n]$, and the actual space is its quotient.

A nonzero auxiliary vector in a specified character could still be independent of the original $p$-neighbor vector. Proving that would require a comparison of those two actual specialized vectors in the same CM type. Neither (9) nor the three bare orbit sums establishes that independence. The remaining mixed plane (3), including that comparison, is not excluded by this result.
