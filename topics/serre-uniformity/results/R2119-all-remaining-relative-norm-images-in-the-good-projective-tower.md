# All remaining relative norm images in the good projective tower

Use the fields $F_i$, completed localized points $B_i$, formal filtration $B_i^d$, rational torsion $C$ and local groups of [the even-step theorem](R2119-the-exact-norm-image-across-every-even-number-of-steps-in-the-good-projective-tower.md). Take $s_i=p^{i-1}$, $n=p+1$, $e_i=ns_i$, $d_i=2e_i$, and
$$
                         D_i=2(1+p+\cdots+p^{i-1}),\qquad D_0=0.
$$
The hypothesis is good reduction of the exceptional curve at $p$ up to twist. The receiver $t$ is arbitrary admissible.

**Theorem.** For every $i\ge1$ put $L_i=N_{i+1/i}B_{i+1}$. Then
$$
            B_i/L_i\simeq(\mathbf Z/p)^{4s_i},\qquad C\cap L_i=0.           \tag{1}
$$
The subgroup $L_i$ contains $B_i^{D_i+1}$. Up to that cutoff its only nonzero grades are the full grades $p,2p,\ldots,pD_{i-1}$. A set of generators modulo the cutoff is given by the norms of the points with parameters $\beta\pi_{i+1}^a$ for $1\le a\le D_{i-1}$ and $\beta$ ranging over lifts of a residue basis over $\mathbf F_p$.

For every $l\ge0$ one has
$$
                        N_{i+2l+1/i} B_{i+2l+1}=p^l L_i.                    \tag{2}
$$
The missing even distances starting at level one are given, for $l\ge1$, by
$$
                        N_{1+2l/1}B_{1+2l}=B_1^{ln+1}.                      \tag{3}
$$
Consequently the quotients by the norms in (2) and (3) are respectively
$$
     C\oplus(\mathbf Z/p^l)^{d_i-4s_i+1}\oplus
                     (\mathbf Z/p^{l+1})^{4s_i-1},\qquad
     C\oplus\mathbf Z/p^{l-1}\oplus(\mathbf Z/p^l)^{d_1-1}.                 \tag{4}
$$
Together with the even-step theorem this computes the local norm quotients at every pair of distinct positive indices.

## 1. One step and tame coordinates

The one-step assertion on grades follows from §§2–3 of the even-step theorem with target $F_i$. For input depth $a\le D_{i-1}$ the term $f(z^p)$ has depth $pa<2s_i+a$ and gives an isomorphism on residue grades, where $z$ is the ordinary norm of the parameter. For $a>D_{i-1}$ the depth is at least $D_i+1$. The proof there that every deep grade is filled works also at $i=1$: use input depths $D_{i-1}+1$ through $p s_i-2$ for the Hasse term and then depths $p(q+1)+1$, $q\ge s_i-1$, for the linear trace. This proves the assertions on generators and shows that the quotient has order $p^{2(D_i-D_{i-1})}=p^{4s_i}$. It is killed by $p$ by taking norms of lower points.

For the rest of the proof use the uniformizers and formal coordinate of §1 of the even-step theorem with an additional tame normalization. Write $\eta_\sigma=\sigma(\varpi)/\varpi$ for a tame rotation $\sigma\in I$. We can arrange
$$
                   \sigma\pi_i=\lambda_{i,\sigma}\pi_i,
                  \qquad \lambda_{i,\sigma}^{s_i}=\eta_\sigma
$$
with $\lambda_{i,\sigma}$ a Teichmüller root of unity of order dividing $n$. Indeed at the top project a reflection-fixed uniformizer to its leading tame character by averaging, which preserves its leading residue. The result is still reflection-fixed since conjugation inverts both the rotations and their residue characters. Take ordinary norms down and scale as before. Then $\pi_1/\varpi$ lies in $1+p\mathbf Z_p$, being fixed by the rotations and reflection. By the ordinary norm estimate of §2 there,
$$
                  \pi_i^{s_i/s_k}/\pi_k\equiv1\bmod\mathfrak m_i^{2s_i}
                                               \qquad(k\le i).             \tag{5}
$$
Here $\mathfrak m_i$ denotes the maximal ideal of $F_i$.

The formal coordinate $X$ can be chosen so that
$$
                       X(\sigma P)=\eta_\sigma^{-1}\sigma X(P).
$$
Indeed replace the old coordinate by
$$
                   \frac1n\sum_{\sigma\in I}
                                 \eta_\sigma\sigma^{-1}X(\sigma P).
$$
The derivative has residue one by the descent calculation in §3 of the even-step theorem. The new coordinate is still defined over $\mathbf Q_p(\varpi)$ by the reflection symmetry, and the signs in (4) there apply unchanged. In these coordinates the Teichmüller expansion of any $I$-fixed point at level $i$ uses only exponents congruent to $s_i$ modulo $n$. Conversely any parameter with this support is $I$-fixed.

## 2. The obstruction starting at a tame point

For $i\ge2$ write $s=s_i$. Starting with $d=s$, repeat
$$
                              d\longmapsto d'=2s+d/p                       \tag{6}
$$
until reaching $D_i-1$. The successive depths are
$$
                    p^{i-1-r}(D_{r+1}-1),\qquad 0\le r\le i-1,
$$
so all before the last are divisible by $p$. All are congruent to $s$ modulo $n$. At each such step and for a Teichmüller unit $\beta$,
$$
     N_{i+1/i}(\beta\pi_{i+1}^{d/p})
        \equiv-\beta\pi_i^d-\beta^p\pi_i^{d'}\pmod{\mathfrak m_i^{D_i}}.   \tag{7}
$$
The arguments and values here are ordinary parameters. For the proof use (5) of the even-step theorem, with $z=\beta^p\pi_i^{d/p}$ in $V(z)=f(z^p)+\varpi^2g(z)$. The precision there exceeds $D_i$. For $d>s$ one has $d\ge2s+s/p$, so all higher terms in both series, and the coefficient errors in the two linear terms, have depth at least $D_i$, using also (5). When $d=s$, the only possible extra terms below the cutoff are of depths $2s$ and $2s+2s/p$. Indeed coefficients from the good-model field have expansions in powers of $\varpi$, and $2s+3s/p>D_i$. Both possible depths are excluded by the tame support since the input is $I$-fixed. This proves (7).

Take an $I$-fixed point at level one of depth one with leading residue $\alpha\ne0$. Its restriction to level $i$ has parameter $\alpha\pi_i^s$ up to the cutoff by (5) and the tame support, using Teichmüller lifts. Subtract norms according to (7), each time matching the leading term by choosing $\beta$ equal to the negative of the current residue. At the next depth in (6) the new residue is the negative of the $p$-th power of the previous one. There are no other terms below the cutoff, since formal subtraction of parameters of depth $d$ differing first at $d'$ affects their ordinary difference only in depth at least $d+d'>D_i$. The final point has depth $D_i-1$, a grade absent from $L_i$. Thus the original point is not a norm. In particular $C\cap L_i=0$. For $i=1$ this follows from $L_1=B_1^3$, completing (1).

For $i\ge2$ let
$$
                            \chi_i:B_i\longrightarrow A_i/H_i
$$
be the character of the even-step theorem, where $A_i=B_i/C$ and $H_i$ is the image of the two-step norm divided by $p$ in $A_i$. It kills $L_i$ by taking the two-step norm of points from level $i+1$ embedded at level $i+2$. It also kills $B_i^{D_i}$ by §3 there. Therefore the same calculation shows
$$
            \chi_i(\operatorname{res}_{i/1} x)\ne0                         \tag{8}
$$
for any $I$-fixed, reflection-negative point $x$ at level one of depth one. Indeed its final residue is still negative for the reflection and nonzero, precisely the missing line at $D_i-1$. Such $x$ exist by projecting a parameter with nonzero trace-zero leading residue to the negative eigenspace.

## 3. From the bottom two steps to a norm-zero representative

For an arbitrary Teichmüller unit $\beta$ put $y=N_{3/2}(\beta\pi_3)$. This point is $I$-fixed, and (7) at level two gives
$$
                 y\equiv -\beta\pi_2^p-\beta^p\pi_2^{2p+1}
                                      \pmod{\mathfrak m_2^{D_2}}.          \tag{9}
$$
We have
$$
                 N_{2/1}y\equiv-\beta\pi_1^{n+1}
                                      \pmod{\mathfrak m_1^{n+2}}.          \tag{10}
$$
In fact replace $\pi_2^p$ by $\pi_1$ using (5) and formally subtract the point $y_0=-\beta\pi_1$. The logarithm of the difference has depth $2p+1$ with residue $-\beta^p$. Its trace has depth $n+1$ with the same residue by the grade calculation of §3 of the even-step theorem, using $D_1=2$ in that calculation. The next depth traces to at least $n+2$. The term $[p]y_0$ gives residue $-\beta+\beta^p$ in depth $n+1$ by the multiplication series. This proves (10).

These calculations also give
$$
                                  N_{3/1}B_3=B_1^{n+1}.                   \tag{11}
$$
Indeed $L_2$ is generated modulo $B_2^{D_2+1}$ by norms of inputs of depths one and two. For depth two the first output has depth $2p$ and is in the logarithm range, and its trace has depth at least $n+1$. The subgroup $B_2^{D_2+1}$ norms onto $B_1^{n+2}$ by the different and logarithm. Equation (10) fills the intervening grade.

For every $j\ge2$, the restriction of $y$ satisfies
$$
                         \chi_j(\operatorname{res}_{j/2}y)=0.              \tag{12}
$$
In fact by tame support the remainder in (9) has depth at least $2p+1+n$. Thus (5) turns the expansion at level $j$, modulo depth $D_j$, into (7) with $d=s_j$, proving (12). Every point in $B_2^{D_2+1}$ also restricts into $B_j^{D_j}$.

Choose $x$ as in (8). By (10) and the deep trace, there is an $I$-fixed reflection-negative $y'$ at level two with
$$
                   N_{2/1}y'=[p]x,\qquad
                   \chi_j(\operatorname{res}_{j/2}y')=0
                                  \quad\text{for every } j\ge2 .
$$
Indeed $[p]x$ has depth at least $n+1$. Use (10), correct by the deep subgroup, and apply the tame and negative projectors, which preserve (12). Consequently
$$
                         w=\operatorname{res}_{2/1}x-y'
$$
has norm zero to $F_1$ and $\chi_j(\operatorname{res}_{j/2}w)\ne0$ for every $j\ge2$.

## 4. The kernel of one step already detects the missing line

Use the notation and identifications in (8) of the even-step theorem. The point $w$ represents a class of $R_2=H^1(G_2,B_2)$ by evaluation at the generator of the principal rotations: it is tame-fixed, reflection-negative and of norm zero. Its inflation to $R_j$ is detected by $\chi_j$ for every $j\ge2$, by §3 and the fact that $\chi_j$ kills principal differences and $C$. In the local duality description that inflation lies on the line dual to the rational torsion $C$, with the free complement of the rational norm theorem. Indeed at level two the norm to $\mathbf Q_p$ fills precisely this free complement.

Put $H=\operatorname{Gal}(F_j/F_{j-1})$. Under local duality the image of corestriction
$$
                            H^1(H,B_j)\longrightarrow R_j
$$
contains this inflated line. The dual map is restriction of points to $B_{j-1}/L_{j-1}$. Its kernel has zero rational torsion coordinate: the free complement has depth at least $n+1$ over $F_1$ by tame support, hence restricts into $B_{j-1}^{D_{j-1}+1}\subset L_{j-1}$, whereas the torsion injects by (1). As in the final corestriction argument of the even-step theorem, the image on cohomology is represented on principal coinvariants by points of norm zero to $F_{j-1}$, using the consecutive coset representatives and then the tame and reflection projections. We have proved
$$
                        \chi_j(\ker N_{j/j-1})\ne0\qquad(j\ge2).
$$
Thus imposing the condition $\chi_j=0$ does not change any point norm to a strictly lower field.

Taking the upper $2l$ steps down to $F_{i+1}$ first in (2) proves that formula for $l>0$ by the even-step theorem. For (3) use (11) when $l=1$ and otherwise take the upper $2l-2$ steps down to $F_3$ first. The result is $p^{l-1}B_1^{n+1}=B_1^{ln+1}$ by logarithms.

Finally the projection of $L_i$ into $A_i$ is injective and has elementary quotient of rank $4s_i-1$ by (1). To obtain the first formula of (4) for $l>0$ use multiplication by $p^l$ on this projected lattice. At level one $B_1/B_1^{n+1}$ has order $p^{2n}$ and is killed by $p$, since $[p]$ sends depth one to depth at least $n+1$. Its deep subgroup intersects $C$ trivially. Thus the projection of $B_1^{n+1}$ into $A_1$ has elementary quotient of rank $d_1-1$. Multiplication by $p^{l-1}$ gives the second formula for $l>1$, and the initial cases follow directly.
