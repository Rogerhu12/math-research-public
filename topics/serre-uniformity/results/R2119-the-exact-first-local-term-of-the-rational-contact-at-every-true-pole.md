# A nonzero vertical projection of the rational bitangent from its first local term

We keep the notation and the hypotheses of [the rational contact calculation](R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift.md), in particular $J$ nonintegral and $n>1$. Put
$$
       b=\lfloor n/2\rfloor,\qquad l=\min(l_1,l_2),\qquad
       \lambda=\min(b,l).
$$
Assume $b\ne l$. All lengths here use units of $h/p$ at a pole $q$, where $h=-v_qJ$. In particular the normalized valuation $v$ on the local algebraic closure used below has $v(Q)=p$ for the Tate parameter $Q$.

**Theorem (proved).** No hypothesis on lifting the contact is needed. At each true pole the point $[2]f'(D)$ on the third elliptic twist has a multiplicative representative $u$ on the split Tate curve such that
$$
                            v(u-1)=\lambda .                        \tag{1}
$$
In particular $f'(D)$ is nontorsion for sufficiently large actual $p$. If $D$ does admit a bounded-degree lift through the odd quotient, the resulting third coordinate is nontorsion of canonical height $\ll H/p$.

The exclusions cost only $O_\eta(p^\eta)$ classes. The exclusions from the preceding calculation already satisfy this estimate. In particular $r<40$ costs $O(1)$ classes by reduction and the determinant condition. For the possible tie let $U=k_{12}$, $L=\min(k_{13},k_{23})$, $V=\max(k_{13},k_{23})$. Then $2p=UL+(U+L)V$. For $b=l$ one has $U=2L+e$ with $e=1$ or $3$, hence
$$
                         18p+e^2=(3L+e)(6L+e+9V).
$$
The divisor bound applies. The three $k$'s determine the reduced form up to boundedly many choices, since they are $s,r-s,t-s$ in some order. Also $l_1\ne l_2$ by (1) of the preceding calculation.

## 1. The local model and the two orders of approximation

Abbreviate the vertices by $A,B,C$. Order the two $AC$ edges with the shorter first. By §1 of the preceding calculation, after local ordering the point $V$ retracts to the interior of $BC$ at distance $b$ from $B$. Use the tree through the short $AC$ edge and $CB$. Lift the Abel map to the torus on this tree and let $g$ denote its $e_0$ character. At the other edges use continuation from the two ends, so the branches there may differ by constant period factors. On the short $AC$ and $BC$ annuli $g$ is a unit of constant norm one after a scalar normalization. Choose the scalar to make the constant Laurent coefficient at $BC$ equal to one in a node parameter there. Its reduced function is then one on $C$. On $A,B$ its reductions are degree-one coordinates $\bar x,\bar y$ as in §2 of the preceding calculation. Let $x,y$ denote the functions $g$ on the respective component domains.

The continuation from $A$ to $C$ across the longer $AC$ annulus differs from the chosen branch on $C$ by the exact factor
$$
                              \Xi=\mathcal Q(e_0,e_3)^{\pm1}.
$$
Indeed the loop is the double circuit $e_3$ up to sign, and its integrated valuations identify its period uniquely. In particular $\Xi^p=1$ in the local field itself and its residue has order $p$. The reduced $AC$ attachments on $A$ are at $1,\overline\Xi$ and the reduced $BC$ attachment on $B$ is at one. On both $A,B$ the $AB$ attachments are at $0,\infty$, with their order reversed on $B$.

Work after a sufficiently large finite extension at $q$, with complete discrete valuation ring $R$ and residue field $k$. Pass to such an extension whenever needed to split the stable model and sections used below. All computations denoted by $\equiv$ are in
$$
                           S=R/\{z:v(z)>\lambda\}.
$$
This retains the term of valuation exactly $\lambda$. The nilpotent ideal of $S$ is its maximal ideal. In particular an element of valuation $\lambda$ can be multiplied by an element of $k$ using any lift. The ordinary reduction map to $k$ is denoted by a bar.

Choose a differential $\omega$ as in §2 of the preceding calculation, requiring also two distinct reduced zeros on $A$. This is possible by taking the numerator of a rational differential with the four prescribed simple poles on $A$ to be a generic quadratic, then giving the compatible residues to the other two components. The conditions are nonempty open conditions, including that the sum of the two $AB$ residues be nonzero. Denote its divisor by $Z$, and the zero sections by $Z_{A,1},Z_{A,2},Z_B,Z_C$ according to their reductions. By (3) of the preceding calculation a representative of $[2]f'(D)$ is
$$
 u=\left(\frac{x(Z_{A,1})x(Z_{A,2})y(Z_B)g(Z_C)}
                          {g(V)^4}\right)^p .                     \tag{2}
$$
We will prove
$$
                 x(Z_{A,1})x(Z_{A,2})y(Z_B)g(Z_C)
                     \equiv \Xi(1-2\epsilon),                     \tag{3}
$$
where $\epsilon=0$ in $S$ if $b<l$ and $v(\epsilon)=l$ if $l<b$.

We record the local calculation conventions. At a node with parameters $z,w$ at the two ends, $zw=t$ with $v(t)$ the edge length. A bounded function on the formal node has expansion
$$
                 C+\sum_{i\ge1}a_i z^i+\sum_{i\ge1}b_i w^i,
                   \qquad C,a_i,b_i\in R.                         \tag{4}
$$
The same holds for a dualizing differential divided by $dz/z=-dw/w$. This follows by reducing mixed monomials using $zw=t$ in the completed local ring. The Laurent expansion at the first end modulo $S$ is obtained by inserting $w=t/z$. Only finitely many negative powers survive. In particular a unit with constant reduction at the other end has all $b_i$ in the maximal ideal.

For clarity these computations apply to the analytic lifts used here. On the formal open consisting of two components away from all nodes except their chosen common node, the skeleton is a tree. A bounded analytic function there is integral on the formal model. On an affine formal chart with reduced special fibre this follows by writing the function in its generic affinoid algebra as an integral element divided by a power of a uniformizer. An integral numerator whose reduction is nonzero has norm one at a point reducing to its nonvanishing locus. Dividing out common uniformizer factors gives the assertion. The same argument works on the smooth part of one component. Its reduction modulo $S$ has coordinate ring
$$
         S[x,x^{-1},(x-X_1)^{-1},(x-X_2)^{-1}]
$$
on $A$, where $X_1,X_2$ are any lifts of $1,\overline\Xi$. On $B$ use $y$ and just the extra puncture $1$. Indeed the smooth open in the special fibre is affine, its nilpotent thickenings are affine, and the displayed coordinate maps are isomorphisms modulo the maximal ideal because $\bar x,\bar y$ have degree one. They remain isomorphisms by flatness over $S$ and induction on its nilpotent filtration. These coordinates have invertible differential on the smooth opens. The expansions from the node completions and these rings agree on the Laurent germs of the punctures, by restriction to the punctured completed neighborhoods modulo each power of the uniformizer.

## 2. Transport at the long edges

Write $c,d$ for the nonzero residues of the reduced differential on $A$ at its short and long $AC$ attachments. Choose coordinate $a$ on the reduced $C$ with short $AC$, long $AC$, $BC$ at $0,\infty,1$ respectively. At the short node choose parameters $z,w$ on the $A,C$ sides reducing to $\bar x-1,a$, respectively, in the two completed branches. There is no obstruction to this simultaneous choice. Starting with $z_0w_0=t_0$, use $z=z_0 U$, $w=w_0 u/U$ with $U$ a unit of the node ring and $u$ a scalar unit. Choose the two restrictions of $U$ on the reduced branches as required, making their constant terms equal by choosing $u$. Such a pair lifts to a unit of the node ring. Put $\epsilon=zw=u t_0$ in $S$. This has the two alternatives stated after (3) and satisfies $\epsilon^2=0$.

In the Laurent expansion of $g$ at the $C$ side of this short node, the only possible negative term modulo $S$ is $\epsilon/w$, by (4) and the chosen derivative on $A$. At the two other nodes of $C$ there is no negative term, since their lengths exceed $\lambda$. Thus on $C$ modulo $S$ we have
$$
                         g\equiv 1+\epsilon(1/a-1).                \tag{4a}
$$
Here the expression multiplied by $\epsilon$ is read on the reduced component. To justify the identity, subtract $\epsilon/a$ on the smooth open using any lift. The result has no negative terms at any attachment. A function regular across all punctures modulo $S$ is constant on this rational component, as follows also by reducing to the residue field and iterating through the nilpotent filtration. The constant is fixed by the Laurent coefficient one at $BC$. In particular the $A$-side constant terms of $x$ at the short and long $AC$ nodes are $1-\epsilon$ and $\Xi(1-\epsilon)$. At the short node the $A$-side expansion has no negative powers since $g$ reduces to a constant on $C$. The $B$-side constant term of $y$ at $BC$ is one.

On $C$ the reduced differential is
$$
                         -c\frac{da}a+(c+d)\frac{da}{a-1}.
$$
Its zero is $a=-c/d$, giving
$$
                            g(Z_C)\equiv1-\epsilon(1+d/c).         \tag{5}
$$
At the short node the regular part of this differential at $a=0$ has constant coefficient $-(c+d)$ with respect to $da$. Transfer to the $A$ side by $w=\epsilon/z$ in (4) for the dualizing differential. The principal part of $\omega$ is
$$
             c_*\frac{dz}{z}+\epsilon(c+d)\frac{dz}{z^2},
                          \qquad \overline{c_*}=c .
$$
The sign of the second term is positive because $dw=-\epsilon\,dz/z^2$. In the coordinate $x$ the expansion at this end is regular with $x(0)=1-\epsilon$ and derivative reducing to one. Consequently the principal part of $\omega$ is that of a single simple pole with residue $c_*$ shifted to
$$
                           X_s=1-\epsilon+\epsilon(c+d)/c
                                      =1+\epsilon d/c.             \tag{6}
$$
Indeed expand the reciprocal of $x-X_s$ using $\epsilon^2=0$. At the longer $AC$ node and at $BC$ the corresponding poles on $A$ and $B$ are simple at $X_l=\Xi(1-\epsilon)$ and $Y=1$ respectively. Their lengths exceed $\lambda$, so (4) contributes no correction. The same pole positions apply to $\omega/d\log g$ on the smooth component domains, as the coordinates are units with invertible derivative at these attachments.

## 3. Cancellation to all needed orders across the short double circuit

The two $AB$ lengths are only one. Discarding corrections at either node separately would lose precision in (3). Instead use the scalar function
$$
                             T=\omega/d\log g
$$
on the domains at $A$ and $B$ and along the two $AB$ annuli. Multiplicative period factors of $g$ do not affect $T$. On each of these annuli we have coordinates $z,w$ with $zw=t$.

* At the node with $\bar x=0$ take $z=x$, $w=1/y$.
* At the node with $\bar x=\infty$ take $z=1/x$, $w=y$.

The product in either case is the constant transition period or its inverse and has valuation one. The respective functions extend over the formal node since each is bounded by one on the annulus and on the two adjacent component domains, continuing by the specified constant. Their reductions give parameters on opposite branches and vanish on the other branch. Hence they do give completed node coordinates, by reducing modulo the uniformizer and then using completeness and flatness. In these coordinates $d\log g$ is $dz/z$ or its negative. Thus $T$ belongs to the completed node ring, with invertible constant at the node by the choice of $\omega$.

We explain exactly which constant agrees at the two ends. For a Laurent germ in $S((z))$ with reduction in $k[[z]]^\times$, write it uniquely as
$$
            C(1+N_-(1/z))(1+P_+(z)),
$$
where $C\in S^\times$, $N_-$ is a polynomial with nilpotent coefficients and no constant term, and $P_+$ is a formal power series without constant term. Existence follows by first factoring the reduction, then at each successive nilpotent layer separating the negative, constant and positive terms of the multiplicative error. Uniqueness follows since a normalized negative polynomial of this kind and its inverse have only nonpositive powers and constant one. Call $C$ the multiplicative constant. It is multiplicative in germs.

For an invertible function in the completed node ring this constant agrees on the two sides. Indeed the function modulo $S$ has a factorization
$$
                     C(1+P(z))(1+Q_1(w)),
            \qquad P(0)=Q_1(0)=0
$$
with power series in the indicated variables. Modulo the maximal ideal this follows by writing the two branch restrictions with the same value at the node. Lift one nilpotent layer at a time. At each step a multiplicative error in that layer splits into its constant, pure $z$ and pure $w$ terms, by (4). These correct the three factors since products of errors vanish in that layer. Substituting $w=t/z$ gives a negative nilpotent polynomial on the $z$ side and vice versa, proving the assertion.

Consider $T$ on $A$. In its coordinate ring over $S$ it has the form
$$
         T_A(x)= C_A\,
            \frac{(x-x(Z_{A,1}))(x-x(Z_{A,2}))}{(x-X_s)(x-X_l)}
                        (1+N_A^+(x))(1+N_A^-(1/x)),                \tag{7}
$$
with the $N_A^\pm$ polynomials with nilpotent coefficients and zero constant. Indeed multiplication by the two denominator factors removes all poles away from $0,\infty$ by §2, leaving a Laurent polynomial. For example one can see this by partial fractions since the two attachment coordinates are distinct modulo the maximal ideal. The two zero sections have distinct reductions away from all punctures and can be divided out by ordinary polynomial division. The resulting Laurent polynomial reduces to a nonzero constant by the zero and pole count on the reduced component. As above it factors into a scalar and two polynomials by separating positive and negative powers through the nilpotent layers. The same argument gives
$$
              T_B(y)= C_B\,\frac{y-y(Z_B)}{y-1}
                        (1+N_B^+(y))(1+N_B^-(1/y)).              \tag{8}
$$

The multiplicative constants of (7) at $0,\infty$ are $C_A x(Z_{A,1})x(Z_{A,2})/(X_sX_l)$ and $C_A$. Those of (8) are $C_B y(Z_B)$ and $C_B$. The reversal of the two ends gives
$$
      C_A\frac{x(Z_{A,1})x(Z_{A,2})}{X_sX_l}=C_B,
                           \qquad C_A=C_B y(Z_B)\quad\text{in }S.
$$
Multiplying gives $x(Z_{A,1})x(Z_{A,2})y(Z_B)\equiv X_sX_l$. Combining with (5)–(6),
$$
         X_sX_l g(Z_C)
             \equiv(1+\epsilon d/c)\,\Xi(1-\epsilon)
                       (1-\epsilon(1+d/c))=\Xi(1-2\epsilon).
$$
This is (3).

## 4. The contribution of the contact

On the $BC$ annulus use (4) with $z$ on the $B$ side, $w$ on the $C$ side. The constant term of $g$ is one by normalization. Its first positive coefficient in $z$ is a unit since $\bar y$ is a degree-one coordinate at the attachment. All positive coefficients in $w$ reduce to zero since $g$ is constant on the reduced $C$. At $V$ the two parameter valuations are $b$ and $n-b\ge b$, so
$$
                            v(g(V)-1)=b .
$$
If $b<l$, (3) has $\epsilon=0$ and (2) has first nonconstant term of valuation $b$ from $g(V)^{-4}$. If $l<b$, (3) contributes the nonzero first term $-2\epsilon$ of valuation $l$, and $g(V)\equiv1$. In either case the $p$-th power kills $\Xi$ and preserves the indicated valuation, because the residue characteristic $q$ is prime to $2p$. This proves (1).

A Tate point represented by such a principal unit cannot have order prime to $q$, since a period of valuation zero is trivial and reduction on prime-to-$q$ roots of unity is injective. The rational point $[2]f'(D)$ would have absolutely bounded order if torsion by the rational torsion bound used in the preceding calculation, whereas $q\ge2p-1$ at any true pole. It is therefore nontorsion for large $p$. The final height assertion follows from the pullback coefficient $2p$ of the third factor and the uniform contact upper bound.
