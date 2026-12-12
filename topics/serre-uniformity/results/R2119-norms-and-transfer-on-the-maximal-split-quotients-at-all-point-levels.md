# Norms and transfer at every depth of the actual point fields

Keep the hypotheses and notation of [the infinite torsion calculation](R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower.md). In particular $E/\mathbf Q$ is non-CM, $p>37$ has full nonsplit-normalizer image, and locally a quadratic twist has good supersingular reduction. Choose one primitive vector $P$ of the Tate module and take its reductions $P_n$. Write
$$
 B_n=K(P_n),\qquad A_n=\mathbf Q(P_n),\qquad A_n^x=\mathbf Q(x(P_n)),
 \qquad H_\infty=\mathbf Q(E[p^\infty]).
$$
For any of the three fields let the quotient in question be the Galois group of its largest abelian subextension inside $H_\infty$ everywhere unramified and completely split at $p$. It is a quotient of the ordinary ideal class group. Put
$$
 d_n=\begin{cases}
         \min(n,T-h)& n\le h,\\
         \min(n,\max(n,T)-h)& n\ge h ,
       \end{cases}
 \qquad r_n=\min(n,h,T-h)
$$
with $h$ the attained depth and $T$ the minimum pole depth, possibly infinite. Let $C(u)=\mathbf Z/p^u$.

**Theorem (proved).** One can use the same coordinates for all $n$, giving $C(d_n)\oplus C(r_n)$ for $B_n$ and just $C(d_n)$ for either rational field. On these quotients the class norm from $n+1$ to $n$ is reduction in each coordinate and extension of classes from $n$ to $n+1$ is
$$
                                    z\longmapsto p^2 z .
$$
In particular the norm inverse limit for $B_n$ is $\mathbf Z_p\oplus C(\min(h,T-h))$ with positive and negative signs, respectively, for the local reflection. For each rational tower it is $\mathbf Z_p$. The direct limits for extension are all zero. These are statements about the indicated quotients only.

## 1. Compatible coordinates

Use the basis $(P,JP)$ of the infinite torsion calculation with $J^2=D$ a nonsquare unit. Put $\mathcal C=\mathbf Z_p[J]$, and let $U_n$ be the Galois group of $H_\infty/B_n$. The formulas on the common subgroup $1+p^{\max(h,n)}M_2(\mathbf Z_p)$ and, for $n\ge h$, on all of $U_n$, are
$$
     \alpha(g)=p^{-h}\log(g_{22}/g_{11}),\qquad
     \beta(g)=p^{-h}(g_{12}-Dg_{21})
$$
reduced to the respective lengths. For $n\le h$ use these formulas on $1+p^hM_2$ and extend by zero on $1+p^n\mathcal C$. Indeed modulo $p^n$ the first formula on $1+p^hM_2$ is just the normalized diagonal difference. Together the two differences identify the quotient by the Cartan on the two matrix coordinates used there, since $2$ and $D$ are units. At $n=h$ the choices therefore coincide. It follows that inclusion $U_{n+1}\subset U_n$ induces exactly the two reductions. By class field functoriality these are the class norms. Equivalently the assertion follows by checking Frobenius on prime ideals unramified in both finite class fields. The lengths are nondecreasing and increase by at most one.

## 2. Transfer on the point stabilizers

The inclusion $U_{n+1}\subset U_n$ is normal of index $p^2$, with quotient elementary abelian. In fact $g\mapsto p^{-n}(gP-P)\bmod p$ is a homomorphism on $U_n$ since all its elements are the identity modulo $p$. The index follows already from the degrees of the point fields, so the map is onto.

Transfer gives extension of ideal classes in the abelian class-field quotients. To check that it descends as asserted, work first on the whole stabilizer and evaluate its transfer in the quotient at $n+1$. For $g\in U_n\setminus U_{n+1}$ the permutation on cosets consists of $p$ cycles of length $p$. The transfer is the product of $p$ conjugates of $g^p$ by elements of $U_n$. We claim that all these conjugates have identical images at $n+1$.

For $n<h$, elements of $U_n$ are congruent to $1+p^n\mathcal C$ modulo $p^h M_2$, and $g^p$ to an element of $1+p^{n+1}\mathcal C$ modulo $p^{h+1}M_2$. The latter follows by expanding the power at $1$; the term of degree $p$ also gains at least one power on replacing a factor by the error. Commutativity of $\mathcal C$ gives
$$
                  [U_n,g^p]\subset 1+p^{h+n+1}M_2 .
$$
This is killed in the quotient at $n+1\le h$.

For $n\ge h$ the first and second columns of $u-1$ for $u\in U_n$ are divisible by $p^n,p^h$, respectively. For $g^p-1$ both bounds increase by one by the binomial theorem. Thus $u g^p-g^p u$ has first column divisible by $p^{n+h+1}$ and second column divisible by $p^{2h+1}$. Its lower-right entry is also divisible by $p^{n+h+1}$ since diagonal products there cancel. On right multiplication by $u^{-1}g^{-p}$ these bounds persist: its lower-left entry is divisible by $p^n$ and its upper-right entry by $p^h$. Thus the commutator has both diagonal increments divisible by $p^{n+h+1}$ and off-diagonal increments divisible by $p^{2h+1}$. This is enough for both readings at $n+1$.

Consequently the transfer image is $p$ times the reading of $g^p$ at $n+1$. Reduction of that reading to level $n$ gives $p$ times the reading of $g$. Since each length increases by at most one, multiplication by $p$ kills the ambiguity in lifting back. This proves the claimed $p^2$ rule on the complement of $U_{n+1}$. That complement generates $U_n$ (any element of the subgroup is a product of two elements outside it). The result follows on the whole group by multiplicativity. This transfer computation can equally be made in a finite quotient through which the target factors. The correspondence with class extension follows by the cycle formula for Frobenius on ideals, using primes away from the finite ramification set.

## 3. The two rational towers

The quotient map from the $B_n$ side to either rational side given by norm is projection to the first coordinate, by the reflection and scalar calculation in the infinite torsion theorem. The two horizontal degrees are $[B_n:A_n]=2$ and $[B_n:A_n^x]=4$. In particular horizontal extension followed by norm is multiplication by the same unit $2$ or $4$ at every level. Norms down the towers commute, proving the reduction description also on the rational sides. For extension, first extend horizontally, then vertically on the $B$ side, then take the horizontal norm. This gives $p^2$ times the corresponding horizontal degree on the indicated coordinate. By transitivity of extension this same map is vertical extension on the rational side followed by multiplication by the horizontal degree. Cancelling it gives the claimed rule. Equivalently the first coordinate of the horizontal transfer is fixed by the norm identity and the second, when present, is killed by projection.

Finally $d_n$ tends to infinity and $r_n$ stabilizes. This proves the inverse limits. Extension across $k$ levels multiplies by $p^{2k}$ while the lengths grow by at most $k$, proving the direct-limit assertion.
