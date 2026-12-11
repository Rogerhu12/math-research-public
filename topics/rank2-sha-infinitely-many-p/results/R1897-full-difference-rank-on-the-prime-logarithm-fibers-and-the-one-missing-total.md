# R1897 — Full difference rank on the prime logarithm fibers and the one missing total

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-full-difference-rank-on-the-prime-logarithm-fibers-and-the-one-missing-total.md)。以下保留全部证明正文。

# Full difference rank on the prime logarithm fibers and the one missing total

Use the rational sources of discriminant $-w$ and the common modulus of [the single closed CM path](../notes/2026-12-11-one-closed-cm-isogeny-path-for-all-rational-sources-and-their-actual-positive-logarithm-sums.md). Thus $K=\mathbf Q(\sqrt{-w})$ has maximal order $\mathcal O$, and
$$
           T=(\mathcal O/q)^\times/\mathbf F_q^\times
$$
is the nonsplit torus of order $q+1$. Choose one of the rational sources $x$ and a prime $p>5$ dividing the common squarefree modulus $n$ for which the actual list of positive Frobenius projections at its $q$-quotients is nonconstant, as ensured in Section 1 there. Fix the same projection to $E(\mathbf F_w)[p]$ and identify this group with $\mathbf F_p$. In particular our notation $f(y)$ below means this projection of $[d_w](Y(y)+\pi_w Y(y))$. Let $\ell:T\to\mathbf F_p$ be the corresponding nonzero additive logarithm.

Put $l=11$, away from the sufficiently large $w,q,p$, with $p>11$ if necessary. Then $l\nmid N=24300$ and $a_l(E)=0$. For every sufficiently large even $h$ use all CM classes of the order $\mathcal O_h=\mathbf Z+l^h\mathcal O$, with the same old marking root. The old orientation is transported at the unchanged primes. At $q$ the orientation uses $\mathcal O_h/q=\mathcal O/q$. For each class $C$ and each line $U$ on its reduction put
$$
            F_C(U)=f(y_{C,U})
$$
at the actual marked quotient. The list has sum zero by $a_q(E)=0$ and the clearing of the cuspidal constants. This definition also makes sense at sources not themselves rational over $\mathbf F_w$. The marked supersingular reductions and their prime-to-$w$ cyclic quotients are defined over $\mathbf F_{w^2}$.

For origins $U_C$ to be fixed by the construction, form the **entire fibers**
$$
      B_C(j)=\sum_{\substack{z\in T\\ \ell(z)=j}} F_C(zU_C),
             \qquad j\in\mathbf F_p,\qquad
      M_q(C)=\sum_j j B_C(j).
$$
There are exactly $(q+1)/p$ individual lines in each fiber. Changing an origin translates $B_C$ and leaves $M_q(C)$ unchanged. Write $S_h=\sum_C M_q(C)$ and use $S_0$ for the original total of discriminant $-w$.

**Theorem.** One can use a single closed path through every conductor-$l^h$ class, with a single initial $q$-line, taking all observation paths of equal degree prime to $2Nwq$. Only the starting position varies. At each start, add over **all** classes and all lines of each common prime logarithm value $j$, with the original logarithm weights kept fixed. Let $A_i\in\mathbf F_p^{\mathbf F_p}$ be the resulting rows. Then
$$
        \boxed{\quad
          \operatorname{span}_i(A_{i+1}-A_i)
                 =\{b:\mathbf F_p\to\mathbf F_p:\ \sum_j b(j)=0\},
          \qquad
          \operatorname{rank}(A_i)_i=p-1+\mathbf1_{S_0\ne0}.
                   \quad}                                          \tag{1}
$$
Here the differences between consecutive starts without the final wrap suffice. For origins transported anew at each start the two corresponding ranks are $p-2$ and $p-2+\mathbf1_{S_0\ne0}$. No individual lines or classes are retained as separate outputs.

## 1. The elementary representation calculation

Put $X=\mathbf P^1(\mathbf F_q)$ and $V=\{u\in k^X:\sum u=0\}$ over $k=\overline{\mathbf F}_p$. Because $p\mid q+1$, constants $I=k\mathbf1$ lie in $V$. We need both simplicity of $V/I$ under $G=\mathrm{PSL}_2(\mathbf F_q)$ and nonsplitting of $0\to I\to V\to V/I\to0$.

Under translations of the affine line, $V/I$ has each nontrivial additive character exactly once and no trivial character. In fact the invariant line of $V$ consists of constants, as follows by comparing the common affine value and the value at infinity. The translation group has order prime to $p$. The multiplicative group acts transitively on the nontrivial characters, proving simplicity for $\mathrm{PGL}_2$. For restriction to $G$, let $g$ be a generator of a nonsplit projective torus. Its determinant class is nonsquare since the norm of a multiplicative generator of $\mathbf F_{q^2}$ generates $\mathbf F_q^\times$. A proper nonzero $G$-submodule and its translate by $g$ would have full sum and zero intersection, as both are invariant under $\mathrm{PGL}_2$ after taking sum and intersection. The two summands would be interchanged by $g$, giving trace zero. But the permutation trace on $k^X$ is zero since $g$ fixes no point, and each of $I$ and $k^X/V$ contributes one to that trace. Thus the trace on $V/I$ is $-2\ne0$, a contradiction.

For nonsplitting, any invariant linear functional on $V$ is represented by the dot product with some $v\in k^X$. Its invariance means that $\gamma v-v$ is a constant vector for every $\gamma\in G$. These constants define a homomorphism to the additive group of $k$. It vanishes because upper and lower unipotents generate the group and have order prime to $p$. Thus $v$ is invariant, hence constant, and the original functional is zero. A splitting would give a projection to $I$, contradicting this. Consequently the orbit of **every** nonconstant member of $V$ spans $V$ itself. Indeed the image of its span in the quotient is full and a proper such span would be a complement. For vectors defined over $\mathbf F_p$ the identical spanning assertion over $\mathbf F_p$ follows by rank under field extension.

## 2. Returning paths at a fixed old prime

At an individual maximal-order source the CM descendants of exact conductor $l^h$ are obtained by $l$-isogeny paths that begin off the horizontal lines and never immediately reverse. At $l$ the initial number of horizontal lines is $1+\chi_K(l)$, where $\chi_K$ is the quadratic character of $K$. At positive conductor the local order has a unique ascending line and the other $l$ lines go down. This follows from the rank-two local CM lattice model for $\mathbf Z_l+l^j\mathcal O_l$ by taking its index-$l$ superlattices. The same count and the bijection follow from the ideal-class exact sequence since the kernel over the original class group is
$$
         (\mathcal O/l^h\mathcal O)^\times/
                    (\mathbf Z/l^h\mathbf Z)^\times
$$
of order $(l-\chi_K(l))l^{h-1}$, with only scalar global units. Locally the descending cyclic subgroups are the primitive generators modulo $l^h$ which are units of the quadratic algebra, taken up to scalar units. In particular the individual descending paths from each fixed class give distinct CM classes before reduction. Reduction preserves the markings, all kernels at $l$ and their transports at $q$, since $w\ne l,q$.

We recall why descendants of the chosen $x$ returning to that marked supersingular vertex give all projective determinant-one transports at $q$, for every sufficiently large even $h$. Let $B$ be the rational endomorphism algebra of the supersingular source, definite and ramified at $w$, and use its Eichler order of marking-preserving endomorphisms. Its norm-one group is simply connected and split at $l$. The local tree there is the tree of $l$-isogenies, with vertices given by homothety classes of rank-two lattices. Rational norm-one elements integral in the order away from $l$ act on this tree. Strong approximation away from $l$ realizes every determinant-one action at $q$ while requiring an extra principal congruence at another fixed good odd prime, so that stabilizers are trivial in the effective action. Here the local order at $q$ is the full matrix order.

Pass to the kernel of the $q$ action as well. Its quotient of the tree is finite by compactness of the anisotropic arithmetic quotient, connected, bipartite and regular of degree $l+1$. The directed nonbacktracking graph is strongly connected of period two by the elementary argument in [the equal-length path calculation, Section 1](../notes/2026-12-11-large-rank-after-the-final-lattice-sum-on-equal-length-paths-with-one-actual-initial-edge.md). Prescribe one first edge off the horizontal lines. At every sufficiently large even length one can then reach each of the indicated lifts of the initial vertex. Lifting back, a rational norm-one element effecting that return has elementary divisors $l^{h/2},l^{-h/2}$ at $l$. Multiplication by $l^{h/2}$ gives a marking-preserving integral endomorphism of degree $l^h$ with cyclic kernel. Its projective action at $q$ is unchanged. The path is the chain of that kernel, with the equivalent inverse convention giving the same full set of transports. The extra marking congruence eliminates choices of an endpoint automorphism in this construction.

Fix one origin $U_x$ at $x$ and transport it to the descendants along these descending paths. At the returning classes the lists $z\mapsto F_C(zU_C)$ are the projective determinant-one translates of the original $q$-line list at $x$, in the coordinate $z\mapsto z U_x$. The transported CM action makes this identification $T$-equivariant even when the embedded order on the supersingular endpoint varies. Section 1 shows these lists span the whole sum-zero space of functions of $z$. Summing over the fibers of $\ell$ maps this space **onto**
$$
                \mathcal B=\{b\in\mathbf F_p^{\mathbf F_p}:
                                           \sum_j b(j)=0\},         \tag{2}
$$
since one can lift each coordinate on any one line of its fiber. Therefore the actual lists $B_C$ at returning classes span (2). This uses no division by the orbit or fiber size.

## 3. One circuit realizing those same origins

For each conductor-$l^h$ class $C$ take the path from the original $x$ to its maximal-order ancestor given by a square ideal of norm $b_C^2$ prime to $2Nwql$, then its actual descending path. Such a square ideal exists by oddness of the maximal-order class number, just as in the closed CM path calculation. Use the identity in the first part for descendants of $x$ itself. Let $\gamma_C$ be the composite, of square degree $b_C^2l^h$. Set $U_C=\gamma_C U_x$. This agrees with the origins of Section 2. The maps intertwine the CM action restricted to $\mathcal O_h$ and respect the old marking. The orientations on $q$-lines use this unchanged local order.

Enumerate the classes $C_0,\ldots,C_{m-1}$ with the last one outside the descendants used to span (2), possible since the original class number is greater than one. Use the edge
$$
                        \gamma_{C_{i+1}}\widehat\gamma_{C_i}
$$
from each class to the next, using indices cyclically. Its projective action carries $U_{C_i}$ exactly to $U_{C_{i+1}}$. On the last edge append multiplication by $\alpha^2$ at $C_0$, for $\alpha\in\mathcal O_h$ congruent to one modulo $2Nwl\mathcal O_h$ with projective class generating $T$ at $q$. Such an element exists by the Chinese remainder theorem. Monodromy then acts by $t=[\alpha]^2$, with $a=\ell(t)\ne0$. As before, fill out the square degrees by scalar multiplications to a common degree $D^2$ prime to $2Nwq$. A prefix of $j$ steps can be followed by multiplication by $D^{m-1-j}$ for equal observation degree $D^{2(m-1)}$. The edges here can pass through the maximal-order ancestor, so the common degree is allowed to involve $l$. The entire path and all of its origins are now fixed.

Write $B_i=B_{C_i}$ and $W_i(j)=j B_i(j)$. Starting at $C_i$ with the initial line obtained by the first traversal from $C_0$, one meets $C_k$ with the unshifted label for $k\ge i$ and with shift $a$ for $k<i$. Summing all lines of the common **input** logarithm $j$ therefore gives, with logarithms fixed at the original origins,
$$
       A_i(j)=\sum_{k\ge i} W_k(j)+\sum_{k<i}W_k(j+a).
$$
With origins transported in the new traversal one gets instead
$$
       A'_i(j)=j\left(\sum_{k\ge i} B_k(j)+\sum_{k<i}B_k(j+a)\right).
$$
In both formulas the total over $j$ is $S_h$ since each $B_k$ has sum zero. Neither calculation omits any conductor class or any part of any fiber.

For consecutive starts $0\le i<m-1$ one has
$$
 \begin{split}
       A_{i+1}(j)-A_i(j)&=(j+a)B_i(j+a)-jB_i(j),\\
       A'_{i+1}(j)-A'_i(j)&=j\big(B_i(j+a)-B_i(j)\big).
 \end{split}                                                        \tag{3}
$$
The first operator on $\mathcal B$ is invertible. Its image has sum zero. In its kernel $j b(j)$ would be constant, necessarily zero at $j=0$, leaving $b$ supported at zero and thus zero by (2). The second operator takes values in $\mathcal B\cap\{v:v(0)=0\}$ and its kernel consists of constants. Indeed $b(j+a)=b(j)$ except possibly at $j=0$ still joins the whole additive cycle with one edge deleted. The constants do belong to $\mathcal B$ in characteristic $p$. Thus its rank is $p-2$ and its image is exactly that intersection. The inputs with $i<m-1$ already span $\mathcal B$ by construction. Every $A'_i$ vanishes at zero. Adding one row to the span of differences consequently gives ranks $p-1+\mathbf1_{S_h\ne0}$ and $p-2+\mathbf1_{S_h\ne0}$ respectively.

## 4. Exact descent of the total

Let $S_j$ denote the full one-logarithm total at conductor $l^j$, for every depth including zero. The line logarithm can be transported along each edge at $l$ because the order at $q$ is unchanged. Any change of origin is killed by the full $q$-sum. At a fixed $q$-line the $l$-isogenies commute with the $q$-quotient, and the full $l$-sum of $f$ vanishes by $a_l(E)=0$. At depth zero the $1+\chi_K(l)$ horizontal choices permute the maximal-order classes, so
$$
              S_1=-(1+\chi_K(l))S_0 .
$$
At depth one there is one ascending edge at each class. Its parent occurs $l-\chi_K(l)$ times. At all subsequent positive depths the parent occurs $l$ times. An edge and its reverse compose to scalar multiplication and return the same $q$-line. Consequently
$$
           S_2=-(l-\chi_K(l)) S_0,\qquad
           S_{j+1}=-l S_{j-1}\quad(j\ge2).
$$
In particular
$$
                      S_h=-(l-\chi_K(l))(-l)^{h/2-1}S_0 .          \tag{4}
$$
For $l=11$ and the indicated $p$ this is a unit times the original total. This proves (1) and the statement for transported origins.

## 5. The restriction on character shifts

The changes of starting position in (3) are observations of the fixed path. They do not assert a character of the CM class group. For comparison, choose a base class to identify the conductor classes with their ring class group. For a homomorphism $\chi$ from that group to $\mathbf F_p$, the change of the sum of second moments under shifts by $\chi(C)$ is
$$
 \sum_{C,j}\big((j+\chi(C))^2-j^2\big) B_C(j)
                         =2\sum_C\chi(C)M_q(C),                     \tag{5}
$$
using $\sum_jB_C(j)=0$. Since $l\ne p$, every such homomorphism already factors through conductor $l$, by the $l$-power kernel of the intervening ring class group map.

There is also an orientation restriction at the ramified reduction prime $w$. Inertia acting by the nontrivial automorphism of $K$ induces the class reflection $C\mapsto C_*C^{-1}$ after restoring the selected marking by full Fricke. Indeed conjugation on ideal classes is inversion, and the base class and the fixed old Fricke ideal contribute a constant translation. The reduction of the inertia action on points and prime-to-$w$ lines is trivial. The conjugated CM action reverses the torus logarithm up to a constant, and full Fricke negates $Y$ with the cuspidal images cleared. Thus $M_q(C_*C^{-1})=M_q(C)$, with the additive constant killed by the unweighted $q$-sum. In particular
$$
                 \sum_C\big(\chi(C)-\chi(C_*)/2\big)M_q(C)=0 .
$$
This is the cancellation for the centered, reflection-odd shift. The path differences in (3) cannot be used as a nonvanishing assertion for that mixed moment. In (1) the remaining rank increment is exactly the original unobserved total.
