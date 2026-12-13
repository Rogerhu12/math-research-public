# R2926 — One minimal principalizing field and the full unramified elliptic augmentation at every division depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-minimal-principalizing-field-and-the-full-unramified-elliptic-augmentation-at-every-division-depth.md)。以下保留全部证明正文。

# One minimal principalizing field and the full unramified elliptic augmentation at every division depth

Let $E/\mathbf Q$ have a rational point of infinite order. Fix a prime $p$ and a sequence of classes $\eta_a\in\Sha(E/\mathbf Q)$ for $a\ge0$ with $p\eta_{a+1}=\eta_a$. Choose genus-one representatives and covering maps $C_{a+1}\to C_a$ inducing multiplication by $p$ on the Jacobian. Put $C=C_0$ and denote the composite by $f_a:C_a\to C$. Let $n\ge7$ be the degree of a rational line bundle on $C$. In particular $n$ may equal the exact period when that period is at least seven: the rational Picard class of degree the period has zero Brauer obstruction because $C$ has points at all completions and the Brauer group of $\mathbf Q$ injects in its local groups. The integer $p$ may divide $n$.

There exists a rational line bundle class $D$ of degree $n$ and **one** totally real degree-$n$ field $K$ with a point $P\in C(K)$, with the following uniform properties. Its normal closure $L/\mathbf Q$ has group $S_n$. For each $a\ge1$ set
$$
 A_a=E[p^a],\quad
 T_a=\mathbf Q(A_a,(f_{a,*})^{-1}D),\qquad
 T_\infty=\bigcup_a T_a.                                             \tag{1}
$$
The second set in (1) is the full fiber in $\operatorname{Pic}^n(C_a)$ of the pushforward to $\operatorname{Pic}^n(C)$. The fields are nested. Each $T_a$ has degree at most $p^{2a}$ over $\mathbf Q(A_a)$. These constants are fixed before choosing the field $K$, and $L\cap T_\infty=\mathbf Q$.

Write $P_1,\ldots,P_n$ for the conjugates of $P$. Let $W_a$ be the extension of $LT_a$ obtained by adjoining the entire fibers $f_a^{-1}(P_i)$ for all $i$. Then the extension $W_a/LT_a$ is everywhere unramified and
$$
 \operatorname{Gal}(W_a/LT_a)=
 V_a=\ker\left(A_a^n\xrightarrow{\ \sum\ }A_a\right),\qquad
 \operatorname{Gal}(W_a/T_a)=V_a\rtimes S_n.                        \tag{2}
$$
The field of one fiber over $KT_a$ is also everywhere unramified, with Galois group $A_a$. In particular the ordinary ideal class groups of $LT_a$ and $KT_a$ surject onto $(\mathbf Z/p^a)^{2(n-1)}$ and $(\mathbf Z/p^a)^2$ respectively. Over $LT_\infty$ these are the genuine compatible full Tate-module extensions at all depths, with groups $(T_pE)^{n-1}$ for all fibers and $T_pE$ for the field of one fiber over $KT_\infty$.

One may moreover arrange that all finite ramification of $L/\mathbf Q$ consists of tame transpositions at at most $4n+1$ primes and that $K$ is completely split at any preassigned finite set. Then, writing $F=L^{A_n}$, already $W_a/FT_a$ is everywhere unramified and has the perfect group $V_a\rtimes A_n$. The bound for ramification of $L$, the integer $n$, and the actual point $P$ are all independent of $a$.

## Constants and simultaneous local conditions

The covering maps exist since pushout under $[p]$ gives the indicated class at the preceding stage; choose identifications successively. On degree-zero Picard groups the norm $f_{a,*}$ is $[p^a]$, as may be checked by applying it to differences of geometric points. Its fiber in (1) is an $A_a$-torsor. Its class in $H^1(\mathbf Q,A_a)$ maps to the class of $\operatorname{Pic}^n(C_a)$, which is $n\eta_a$. Thus even when $n\eta_a\ne0$ the additional constants require only one affine copy of $A_a$. Choosing an arbitrary rational root of this trace fiber would be unjustified in this case.

For every place $v$ choose compatible local origins $O_{v,a}\in C_a(\mathbf Q_v)$. They exist by compactness of the nonempty proper local point spaces: any finite list of transition requirements is satisfied by transporting a point from its largest index. For a rational divisor class $D$ of degree $n$ put
$$
 w_v=D-n[O_{v,0}]\in E(\mathbf Q_v).
$$
In origins $n[O_{v,a}]$ the trace fiber is exactly $[p^a]^{-1}(w_v)$. Outside $p$ and the bad primes of $E$, the good abelian scheme and the finite étale map $[p^a]$ show that this fiber and $A_a$ are unramified. Thus the whole constant tower is unramified outside a single finite set of places.

Write $B_v$ for the pro-$p$ completion of $E(\mathbf Q_v)$. For finite $v\ne p$ it is finite. At the real place take the inverse limit of the quotients by $p^a$ as well, which is finite. At $p$ it is a finitely generated $\mathbf Z_p$-module of rank one, by the elliptic formal group. Starting with any rational class of degree $n$, change it by a rational point of infinite order if necessary, so that $w_p$ has nonzero image in $B_p$ modulo torsion. A rational nontorsion point has this property by the finite kernel of the local logarithm. Hence the cyclic closed subgroup $\mathbf Z_pw_p$ is open in $B_p$. At every other place the corresponding subgroup is open as well.

At the bad places, at $p$, at infinity and at any additionally prescribed finite places require a local divisor in $|D|$ consisting of $n$ distinct $\mathbf Q_v$-points $P_i$. Require each $x_i=P_i-O_{v,0}$ to belong, in $B_v$, to $\mathbf Z_pw_v$. This is a nonempty open condition on the local parameter space. Choose the first $n-1$ points freely in the indicated open coset, then set $x_n=w_v-\sum_{i<n}x_i$. Generic choices make all points distinct. The étale local ordered-divisor map at such a divisor gives the desired open neighborhood in $|D|$. This construction works even when $p\mid n$ and when the local group has $p$-torsion.

For every divisor in this neighborhood, all its geometric coordinates lift through every $f_a$ already over the local field generated by $T_a$. Indeed $x_i=k_{i,a}w_v$ in $E(\mathbf Q_v)/p^a$ for some integer $k_{i,a}$. Taking a local $p^a$-root of $w_v$ in $T_a$ and adding the required point in $E(\mathbf Q_v)$ supplies a root of $x_i$. All roots are then present since $A_a$ is rational there. This uses the one-dimensional local Lie group at the actual study prime, and a single open condition works for the entire infinite tower.

## The residual geometric cover and specialization

Over the open subset of $|D|$ of reduced divisors consider their orderings. Over an algebraic closure the space of ordered divisors is the open subset obtained by deleting diagonals from the sum fiber in $C^n$. This fiber is geometrically integral: it is isomorphic to $E^{n-1}$ after choosing origins, with the last coordinate fixed by the sum. Choose a root $D'_1$ of $D$ in $\operatorname{Pic}^n(C_1)$ over $T_1$. The ordered lifts with sum $D'_1$ form the analogous nonempty open subset in $C_1^n$, also geometrically integral. Its map to ordered divisors has group $V_1$. Forgetting the ordering yields a connected Galois cover over $T_1$ with group $V_1\rtimes S_n$, acting by translations of coordinate sum zero and permutations. Its arithmetic group over $T_1$ is exactly its geometric group because the constant field defines $A_1$ and $D'_1$. Including all trace roots or all coordinate lifts gives the same splitting field over $T_1$.

Hilbert irreducibility with weak approximation over $\mathbf Q$ applied to the total finite Galois closure, including the constant field, gives a first rational divisor with full arithmetic group and all the open conditions of the preceding section. In particular after adjoining $T_1$ its group is the displayed full group. One can preserve this full group by finitely many extra unramified local conditions on the divisor. Choose good primes by Chebotarev in the first specialization, one for each conjugacy class of its arithmetic Galois group, and keep the divisor in neighborhoods with the same Frobenius class. A proper subgroup misses a conjugacy class, by the existence of a derangement in a nontrivial transitive finite permutation action.

Here are details to combine these new conditions with the tame ramification bound, if desired. Take the first divisor as the first section of a pencil. At its finitely many ramified primes choose a second section with split reduced fibers on $C$ locally. This follows by choosing $n-1$ arbitrary local points and filling up the sum. Choose the second section generic subject to these conditions, as in the Morse pencil and irreducible branch-value construction of R2910. The first section is reduced, and its simple zeros cause no base points for a generic second section. Exceptional primes of the pencil may use whichever of the two fibers is unramified there. The open conditions on the point lifts and on the specified Frobenius classes use the first fiber at their primes. At a new odd good prime outside the fixed bad places, split in the branch-value and branch-fiber residue fields, impose simple transverse contact with one branch. Its inertia is a transposition. The first and second fibers and this transverse contact are compatible because the new prime avoids all preceding finite lists. All other new good ramification is also transposition inertia. The branch polynomial has degree $2n$ with one rational orbit of zeros, so the linear sieve on the progression meeting these conditions gives at most $4n+1$ ramified primes as in R2910. Include $2$ in the prescribed split set. The real open neighborhood makes the normal closure totally real. Alternatively, without the count or the transposition restriction away from the fresh prime, total group Hilbert irreducibility and the single transverse open condition suffice. Since every nontrivial Galois quotient of $S_n$ retains its sign quadratic field, the fresh sign ramification gives $L\cap T_\infty=\mathbf Q$.

## Unramified at every place and saturation through the constant tower

At the marked places complete splitting relative to $T_a$ was proved above. At every other finite place $v$, use the local compatible origins to identify $f_a$ with multiplication on $E/\mathbf Q_v$. The inverse image under $[p^a]$ of a point over any finite extension of $\mathbf Q_v$ is finite étale over its ring of integers by good reduction and properness. This applies separately to each $P_i$ over its field of definition, including when $L/\mathbf Q$ ramifies. Base change and composition preserve the unramified assertion. It proves the assertions about ramification for $W_a/LT_a$ and the one-fiber extension of $KT_a$.

It remains to prove the *exact* geometric group at every depth; adjoining infinitely many trace constants could otherwise destroy the independence found at the first level. The group
$$
 \operatorname{Gal}(W_1\cap LT_\infty\,/\,LT_1)
$$
is an $S_n$-equivariant quotient of $V_1$. The $S_n$-action on it is trivial, since on the other side $L$ and $T_\infty$ are linearly disjoint over $\mathbf Q$, and the $S_n$-action fixes all the constants. More explicitly lift any permutation to the joint compositum fixing $T_\infty$; its action on the intersection over $LT_1$ is trivial. Its induced action on the abelian translation group from $W_1$ is independent of the chosen lift. On $V_1$ the coinvariants vanish: for three distinct indices a transposition carrying $i$ to $k$ and fixing $j$ sends $(e_i-e_j)t$ to $(e_k-e_j)t$, for every $t\in A_1$. Their differences generate the whole augmentation kernel. This argument applies also in characteristic dividing $n$. Thus
$$
 W_1\cap LT_\infty=LT_1.
$$

Choose compatible trace roots $D'_a$ and coherent lifts of the $P_i$ whose sum is $D'_a$. At each stage the last coordinate can be adjusted by a torsion point to achieve this, and the maps between the resulting sets are surjective, as multiplication maps the kernels $V_{a+1}$ onto $V_a$. Over $LT_\infty$ the image on these lifts is a closed additive subgroup of
$$
 V=\ker((T_pE)^n\to T_pE).
$$
Reduction modulo $p$ is full by the intersection calculation. A closed additive subgroup is a $\mathbf Z_p$-submodule and compact Nakayama yields the whole $V$. Its finite images are $V_a$. These already attain the upper bound for the images over $LT_a$. Since $\operatorname{Gal}(LT_a/T_a)=S_n$ and $\operatorname{Gal}(W_a/T_a)$ embeds in $V_a\rtimes S_n$ using the trace root, orders give (2). Projecting to the first coordinate gives the whole $A_a$ for the single fiber over $KT_a$, and likewise $T_pE$ in the limit. At each finite stage ordinary unramified abelian class field theory gives the asserted class-group quotients.

Finally all finite inertia of $L$ injects into its sign group. Hence $LT_a/FT_a$ is everywhere unramified, and the same holds after adjoining the lifts. For $n\ge7$ the group $A_n$ is perfect and $[A_n,V_a]=V_a$, using a three-cycle moving $i$ to $k$ while fixing $j$ in the difference argument. This proves the perfect group claim.

## Scope and comparison

For a class of exact order $n$ prime to $p$, a compatible sequence exists inside the cyclic group generated by this class. For the $p$-primary part, a nonzero element of a divisible subgroup yields the required sequence as well. Even the zero class supplies a significant instance: the auxiliary trace tower then consists of the $p$-power torsion and roots of one rational point. Thus the lower bounds alone do not establish an upper bound for a usual Tate–Shafarevich group. In particular $T_a$ varies with $a$; finiteness of each of the finite class groups is consistent with (2).

The use of an étale cover with local specialization to manufacture ordinary unramified extensions is related to Bilu and Gillibert, *Chevalley–Weil theorem and subgroups of class groups*, especially their absolute specialization theorem. The use of actual division points over torsion fields and of the one-dimensional rational local group at $p$ to estimate class numbers also occurs in work of Sairaiji and Yamauchi and of Hiranouchi. Here the original point lies on a prescribed possibly nontrivial usual torsor, the trace fiber carries $n\eta_a$, the degree-$n$ point is fixed at all levels, and the complete integral augmentation module persists after the whole affine trace base change. R2910 supplies the symmetric-field specialization with its optional quantitative ramification control. R2918 uses narrow $2$-class characters of the resulting degree fields; the translations in (2) come from the actual compatible elliptic covering maps.

* Yuri Bilu and Jean Gillibert, [Chevalley–Weil theorem and subgroups of class groups](https://arxiv.org/abs/1606.03128).
* Fumio Sairaiji and Takuya Yamauchi, [On the class numbers of the fields of the $p^n$-torsion points of elliptic curves over $\mathbf Q$](https://doi.org/10.5802/jtnb.1056).
* Toshiro Hiranouchi, [Local torsion primes and the class numbers associated to an elliptic curve over $\mathbf Q$](https://arxiv.org/abs/1703.08275).
