# Infinitely many simultaneous ordinary class quotients for one fixed exceptional prime and one fixed elliptic target

Take a single sufficiently large actual exceptional prime $p$ on a non-CM $E/\mathbf Q$. Fix $r=17$ or $19$ and the one elliptic target $A=X_0(r)$ with origin $\infty$. In this result the auxiliary prime $r$, original curve, exceptional prime, and target all stay fixed as the number of independent summands grows.

For $u\ge1$ let $\mathcal H_u$ be the cyclic order-$r^u$ subgroups of $E$, and let $L_u$ be their joint field of definition. Use parent maps $H\mapsto rH$ to level $u-1$, with $\mathcal H_0$ a singleton. Define the permutation summands
$$
   \Gamma_u=\ker\big(\mathbf Z_p[\mathcal H_u]\longrightarrow
                                         \mathbf Z_p[\mathcal H_{u-1}]\big),
      \qquad
      d_1=r,\quad d_u=(r^2-1)r^{u-2}\quad(u\ge2).
$$
The rank of $\Gamma_u$ is $d_u$. Use the last isogeny in each chain to form
$$
         y_H=(E/rH,\ H/rH)\in A(L_u),\qquad
         B_H=m_u y_H-\sum_{rH'=rH}y_{H'},
      \qquad m_1=r+1,\quad m_u=r\ (u>1).
$$
All $B_H$ are nontorsion. Put $t_u=\max\{t:B_H\in p^t A(L_u)\}$ for any $H$ on that level.

**Theorem.** There are increasing finite solvable Galois fields $F_{0,u}/\mathbf Q$ of degree prime to $p$ and increasing finite Galois-stable subsets $\mathcal P_u\subset A(F_{0,u})$ depending only on $p,r,u$, not on $E$. Put
$$
       W_{u,n,a}=F_{0,u}L_u(E[a],A[p^n],p^{-n}\mathcal P_u).
$$
For every $u,n,a\ge1$ the ordinary class groups have simultaneous equivariant quotients
$$
\begin{split}
 \mathrm{Cl}(W_{u,n,a})/\langle[\mathfrak p]:\mathfrak p\mid p\rangle
       &\twoheadrightarrow\bigoplus_{j\le u}
                       A[p^n]\otimes_{\mathbf Z_p}\Gamma_j^\vee,\\
 \mathrm{Cl}(W_{u,n,a})/
        \langle[\mathfrak q]:\mathfrak q\mid p\operatorname{den}j(E)\rangle
       &\twoheadrightarrow\bigoplus_{j\le u}
             A[p^{(n-t_j)^+}]\otimes_{\mathbf Z_p}\Gamma_j^\vee .
\end{split}                                                        \tag{1}
$$
Use $A[p^0]=0$. The transition maps on the right are projection to retained levels and ordinary torsion reduction, compatible with ideal norms. Consequently along a chain exhausting all three indices, ordered by increase in $u,n$ and divisibility in $a$, the inverse limit of the $p$-primary groups on the second left side has quotient
$$
                      \boxed{\displaystyle
                          \prod_{j\ge1} T_pA\otimes_{\mathbf Z_p}
                                                     \Gamma_j^\vee.} \tag{2}
$$
In particular its continuous $\mathbf Z_p$-rank is unbounded. At level $u$ the first line already has rank $2((r+1)r^{u-1}-1)$ modulo $p^n$. No uniform bound on the primitive shifts $t_j$ is asserted. The auxiliary fields in this theorem can increase with $u$, but no threshold for the original $p$ increases with $u$.

## 1. The full auxiliary group and the sibling differences

By [the two fixed elliptic levels](R2119-uniform-complete-splitting-from-division-on-the-two-fixed-non-cm-elliptic-modular-curves.md) $G_1=\operatorname{Gal}(L_1/\mathbf Q)=\mathrm{PGL}_2(\mathbf F_r)$. In fact
$$
                 G_u=\operatorname{Gal}(L_u/\mathbf Q)
                     =\mathrm{PGL}_2(\mathbf Z/r^u),\qquad
                 |G_u|=D_u=r^{3(u-1)}r(r^2-1).
$$
For clarity, a lift of the standard nonidentity unipotent has $r$-th power congruent to $I+r e_{12}\bmod r^2$ up to scalar. In expanding the power, the correction from changing the lift by $rX$ is $r$ times a sum of entries polynomial in the index of degree at most two modulo $r$, hence zero modulo $r^2$. The leading vector $e_{12}$ and its conjugates span the trace-zero matrices, which identify with the first projective congruence layer for odd $r$. Taking successive $r$-th powers gives the same span at every further layer. The projective action on the lines is faithful since preserving the two coordinate lines and their sum forces a scalar.

The torsion of $A(L_\infty)$ for $L_\infty=\bigcup L_u$ is fixed by $\operatorname{Gal}(L_\infty/L_1)$ and has no $r$-torsion. Here is a direct proof. The only abelian quotient of the projective group beyond the trivial one is determinant modulo squares. Indeed its kernel is the projective image of $\mathrm{SL}_2(\mathbf Z_r)$, perfect by elementary commutators, and every unit reducing to a square is a square. The quadratic field is the determinant field of conductor $r$, unramified at two. For a prime $\ell\ge7$, a nonzero Galois-stable subspace $A[\ell](L_\infty)$ cannot have dimension two since $\mu_\ell$ would be present. In dimension one its character is at most quadratic and unramified at two. Twisting by it gives rational $\ell$-torsion on a curve of good reduction at two, impossible by the Hasse bound there. For $\ell=2,3,5$, any finite subgroup $A[\ell^b](L_\infty)$ has automorphism group of order prime to $r$: its reduction on the quotient by $\ell$ has dimension at most two and the remaining kernel is an $\ell$-group. The pro-$r$ congruence subgroup therefore fixes it. This proves the assertion.

At level one nontorsion and independence are known from the fixed elliptic result. For $u\ge2$ the subgroup $\operatorname{Gal}(L_u/L_{u-1})$ acts transitively on the $r$ children of each parent, via translations of the next projective digit. Their images $y_H$ are distinct because their common source $E/rH$ is non-CM and its only automorphisms preserve every cyclic subgroup. If the centered points on that level were torsion, all sibling differences would be torsion. For each such translation $\tau$, $y_{\tau H}-y_H$ would be fixed by $\tau$ by the torsion assertion. Since $\tau^r=1$, this difference would be killed by $r$, impossible for a nonidentity translation on the children. Transitivity now gives nontorsion of every $B_H$.

Over characteristic zero and over $\overline{\mathbf F}_p$ the permutation representation on $\mathcal H_u$ splits as the constants and the $u$ distinct absolutely irreducible augmentation layers. Indeed upper triangular stabilizers act transitively on the other lines of each given contact depth with the fixed line. In coordinates the unit second-coordinate chart is transitive by translations, and lines $(1,z)$ with $v_r(z)=k>0$ are transitive by diagonal scalings. Hence there are exactly $u+1$ orbits on ordered pairs. Each parent map splits by averaging over its fiber, producing $u+1$ nonzero summands. Semisimplicity holds in both characteristics since $p\nmid D_u$, and the commutant dimension forces the claimed irreducibility and inequivalence. These arguments work simultaneously for all $u$.

## 2. One compatible auxiliary construction

We use [the local preselection for elliptic curves](R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails.md) with a uniform degree-divisibility observation. For each $u$ take $e=D_u$. The degree of each completion of $L_u$ divides $D_u$, so every such extension is tame and its ramification index and residue degree divide $e$. In the argument lifting a unit radical, extend the unramified base enough to contain $\mu_e$ and take $e$-th roots of the residual units. Concretely an unramified field of degree
$$
                         R'=e^2\varphi(e)
$$
over $\mathbf Q_p$ suffices. After adjoining $\mu_e$ over the original residue field the further degree for a single $e$-th root divides $e$ by cyclic Kummer theory. The original residue degree divides $e$ and the roots of unity cost a divisor of $\varphi(e)$. Adjoining $p^{1/e}$ now accommodates all the completions.

Every prime factor of $R'$ or $\varphi(e)$ is bounded in terms of $r$ alone. As in the local preselection proof, realize the unramified extension using a cyclic global field of degree $R'$ inert at $p$ (Chebotarev applied to $\mathbf Q(\mu_{R'},p^{1/R'})$), then adjoin $\mu_e,p^{1/e}$. This gives a solvable Galois field of degree prime to $p$ for every $u$, with no change in the lower threshold on $p$. Over one chosen completion select generators of $A(K)/p$ and approximate the affine coordinates as in that proof, adjoining only quadratic radicals and their conjugates globally. Thus the auxiliary field remains solvable of degree prime to $p$. Take composita and unions of the selected points up through level $u$, including their conjugates, to get $F_{0,u},\mathcal P_u$. At every place above $p$ the selected generators at each level generate the images from the original completions modulo all $p^n$ by iteration at the same local field. Generation on the whole enlarged completion is not needed.

## 3. All primitive layers and all torsion

For $j\le u$ put $D_H=B_H/p^{t_j}$ in $A(L_j)$ for labels of level $j$. There is no $p$-torsion in $A(L_\infty)$, so these are unique, have the specified permutations and sum to zero on every sibling set. In $A(F_{0,u}L_u)/p$ they span one copy of $\Gamma_j/p$. Indeed nonzero reduction persists by trace through extensions prime to $p$, and the permutation quotient by the parent sums identifies with the augmentation via averaging. Irreducibility proves the assertion, and the copies are independent by inequivalence. Each has no invariants under the projective special linear subgroup, transitive on the lines, since the augmentation contains no constant vector. This subgroup acts on the labels already over $F_{0,u}$ by solvability and perfectness. Consequently the primitive copies are jointly independent modulo $p$ of the saturation of the $\mathbf Z_p$-span of the chosen auxiliary points in the completion of $A(F_{0,u}L_u)$, since this saturation is fixed over $F_{0,u}$. The completion has no torsion for the large $p$ here: the field degree is prime to $p$ and its group is a product extension of the indicated groups, and the following large-image argument shows there are no invariant vectors in $A[p]$.

For $F=F_{0,u}L_u$ the image on $T_pA$ contains $\mathrm{SL}_2(\mathbf Z_p)$. The image over $\mathbf Q$ is full for large $p$ by Serre for this one fixed curve. Restriction to $F$ has normal index prime to $p$, hence retains all elementary unipotents, which are pro-$p$. Put $K=F(A[p^\infty])$ and $T=F(E_{\rm tors})$. The no-$\mathrm{PSL}_2(\mathbf F_p)$ argument of [the two elliptic towers](R2119-a-simultaneous-rank-72-ordinary-quotient-through-every-original-division-layer-and-all-fixed-target-depths.md) gives $K\cap T=F(\mu_{p^\infty})$ unchanged. It only uses that the original image at $p$ is solvable modulo $p$, the residual subgroup classification at the other primes, and the special linear group on the fixed target.

Apply the Kummer argument of §§2–3 there to the whole direct sum of the primitive layers and the auxiliary saturation. Explicitly $-I$ gives injectivity of the first-layer Kummer restriction over $K$. The matrix algebra generated on $A[p]$ then gives all translations on a basis of the independent classes. Nakayama supplies the product of Tate modules. The sign acting by negation on those translations lifts fixing $T$, and acts trivially on $\operatorname{Gal}(KT/K)$ by commutation. Thus the translations remain independent on adjoining $T$. In particular all primitive factors survive after all auxiliary divisions and any original finite layer. The resulting translation group on the primitive divisions of depth $n$ over $W_{u,n,a}$ is exactly the first right side in (1).

## 4. Local splitting and compatibility

The selected points give splitting at $p$ as in §2. At the other places division is unramified over the original line fields, since the only bad prime of $A$ is $r$ and its multiplicative component order after passage to $L_j$ is the original order times the local ramification index dividing $D_j$. This is prime to $p$ uniformly. At every true pole $q$ all the cyclic isogeny neighbors of the original curve have potentially multiplicative reduction and $q\ne r,p$. Thus all $y_H$ specialize to the two rational cusps of $X_0(r)$, whose orders on the elliptic curve are fixed and prime to $p$. Every $B_H$ is consequently locally divisible by every $p$-power. The translations on $D_H$ at a pole are killed by $p^{t_j}$ on level $j$. This proves (1) by ordinary reciprocity.

Take compatible primitive divisions for each fixed level. On the earlier summands restriction corresponds exactly to projection and torsion reduction, so the ideal norms give the asserted transitions. Any finite prescription in the inverse-limit quotient can be lifted at a common higher level and normed down. Compactness gives (2), since each individual finite shift $t_j$ eventually disappears. The result concerns increasing fields; it is not an assertion of infinite rank for an ordinary class group of a number field.
