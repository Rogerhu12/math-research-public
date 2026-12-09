# The supersingular residual prime and the elliptic Wieferich alternative in the four original Mordell sequences

Fix $d=19,43,67$ or $163$, $k=\mathbf Q(\sqrt{-d})$, and the rational CM reference $A=A_d$ of discriminant $-d^3$ with endomorphism ring $\mathcal O_k$. Put $j_0=j(A)$. In this note the level is a prime $p$ inert in $k$. Exclude the fixed finite set dividing $6d j_0(j_0-1728)$. Write $H=h(j(E))$ for the absolute logarithmic height. Constants may depend on the fixed reference and can be taken simultaneously for the four choices.

Suppose $E/\mathbf Q$ is non-CM and there is a genuine $G_{\mathbf Q}$-linear isomorphism $f:E[p]\simeq A[p]$. If $s=v_p(j(E)-j_0)\ge2$, then
$$
                  1+H\ \gg_d\ (s-1)p^2\log p.                    \tag{1}
$$
Thus for each fixed $D>0$, $H\le Dp^2$ implies $s\le1$ at all sufficiently large $p$. There is no integrality assumption on $j(E)$ and no restriction on the number, size or depths of its poles.

For the four fixed original Mordell sequences $M_d:y^2=x^3+(3d)^3$, $G=G_d$, and $B_r$ the positive denominator of $x([r]G)$ after taking its square root, suppose $B_r=Z^p>1$ with sufficiently large primes $r,p$. If $s=v_p((-4x([r]G)/d)^3-j_0)\ge2$, then
$$
                         r\gg_d p\sqrt{(s-1)\log p}.                \tag{2}
$$
In particular, for the same-index case $r=p$, $p\equiv5\bmod6$, all sufficiently large candidates satisfy
$$
                     v_p(B_{p+1})=1.                              \tag{3}
$$
This eliminates the elliptic Wieferich alternative at the original point and the scalar-one case of [R1387](R1387-original-all-scalar-one-unramified-division-growth.md). The finite logarithm and the two half-logarithms in [R1368, (HU.1)](R1368-original-four-half-points-and-half-logarithm-condition.md) must satisfy their displayed zero and equality respectively. No nonvanishing of a finite logarithm at a fixed argument for all large primes is assumed.

## 1. Pairing the actual $p$-torsion at depth two

Use $v(p)=1$. For $J=j(E)$ and $j_0$, take the two good curves from the family
$$
        y^2=x^3-3c(t)x-2c(t),\qquad c(t)=t/(t-1728).
$$
Their coefficients agree modulo $p^s$. They induce an isomorphism of the entire elliptic schemes over $\mathbf Z_p/p^s$. Locally they become the actual $E,A$ after at most two quadratic twists. Work over a finite local extension trivializing both twists and use the actual points under these identifications. Its inertia subgroup inside $I_p$ has bounded index, at most four if taken to be the compositum of the two quadratic splitting fields. All subsequent Hensel computations and depths are equivariant for this subgroup, also after enlarging the field to contain the torsion. The good reduction of the reference at an inert $p$ is supersingular, hence the two families have the same supersingular special fibre.

Use $z=-x/y$ at the origin. Both formal group laws and the two multiplication series $[p]_1,[p]_2$ agree coefficientwise modulo $p^s$, by functoriality of the chosen Weierstrass parameter over the truncated base. The leading linear term in both series is exactly $pz$. Every geometric $p$-torsion point specializes to the origin. In particular for any nonzero parameter $z_1$ of a source $p$-torsion point, $v(z_1)>0$ and
$$
       v([p]_2(z_1))=v\bigl([p]_2(z_1)-[p]_1(z_1)\bigr)
                              \ge s+2v(z_1)>2.                     \tag{4}
$$
The derivative $[p]'_2(z_1)$ has valuation exactly one. Indeed pullback of the integral invariant differential under $[p]$ multiplies it by $p$ and its coefficient in this open unit ball is a unit before and after multiplication. Newton's Hensel inequality for the convergent integral power series gives a root $z_2$ with
$$
                     v(z_2-z_1)\ge s-1+2v(z_1)>s-1.               \tag{5}
$$
One may work inside the complete finite extension containing $z_1$ and the models. Newton's successive corrections stay in its maximal ideal, and from (4) their errors gain strictly each time. The root near $z_1$ is unique in $v(z-z_1)>1$. In fact an integral one-dimensional formal group has no nonzero $p$-torsion parameter of valuation $>1$, since in $[p]w=pw+O(w^2)$ the linear term then has strictly lowest valuation. On the open ball the valuation of the group difference equals the valuation of the difference of parameters, since the former series is $(x-y)$ times a unit. Match the origin to itself.

The procedure in both directions is inverse by uniqueness. The two integral addition laws coincide to depth $s$; thus sums of matched pairs again match to depth strictly greater than $s-1\ge1$. Uniqueness gives an additive bijection $\psi:E[p]\to A[p]$ on the actual level structures. Every matched mark lies on the graph of the chosen good-model isomorphism modulo thickness $s-1$. The strict gain $2v(z_1)$ in (4) permits $s=2$, where a test using only the non-strict estimate $v([p]_2(z_1))\ge s$ would fail. No congruence of divisions at ordinary reduction is asserted.

## 2. One global graph supplies the whole local weight

The local $\psi$ commutes with the inertia subgroup $I'$ fixing the local twist identifications. The image on $A[p]$ of inertia at $p$ contains the full nonsplit Cartan. For clarity, over the unramified quadratic CM completion the good formal group is of height two, with its $\mathcal O_{k,p}$-action. Inertia therefore acts through $(\mathcal O_k/p)^\times$. The nonzero roots all have valuation $1/(p^2-1)$: in the multiplication series all coefficients below degree $p^2$ vanish modulo $p$ by height two, the linear coefficient is $p$, and the coefficient at degree $p^2$ is a unit. The Newton polygon of $[p](z)/z$ gives the stated single positive root valuation and multiplicity $p^2-1$. A field containing any such root over the unramified base has ramification index divisible by $p^2-1$. This gives equality with the full group. In particular the image of $I'$ has order at least $(p^2-1)/4>p-1$ and contains a nonscalar multiplication. Its centralizer in $\mathrm{GL}(A[p])$ equals the same nonsplit Cartan.

The actual linear map $\psi f^{-1}$ centralizes $I'$, so it belongs to $(\mathcal O_k/p)^\times$. The entire image of $G_k$ on $A[p]$ lies in this abelian group. Thus $\psi$ is globally $G_k$-equivariant, although its construction used one local embedding and its own local twists. At every place of a common normal marking field above the unique $p$-place of $k$, conjugate the good truncated model and its chosen twists. The same graph of $\psi$ still matches. The sum of the absolute normalized local weights equals one. There is no orbit of $p+1$ different graphs in this calculation.

Apply the directional jets on $E\times A$ in [the directional determinant, §§1–4, (4), (10), (13)](R2119-directional-jets-and-many-primes-in-the-original-quadratic-contact-factor.md). For even line degree $l$, vertical jet order $j$, $l\ge8j$, and
$$
                 j(p^2-l)>3l^2+\sqrt2pl+l,
$$
the cost of this single graph at $p$ per rank is $\gg l(s-1)\log p$. The product-formula budget per rank is $\ll_d 1+H+(j+1)\log(2l)$. These estimates allow a finite extension over $k$ and colliding specializations of different marked sections. The Smith calculation restricts the graph ideal separately to the directional jets at each section. It uses exactly the pointwise congruences (5) with the one good truncated model. The generic fibres $E$ and $A$ are geometrically nonisogenous because only the latter has CM.

Choose a sufficiently small fixed effective $\varepsilon_d>0$ and set $j=\lfloor\varepsilon_d p^2\rfloor$, $l=2\lfloor p\sqrt j/8\rfloor$. For all sufficiently large $p$, $l\asymp\sqrt{\varepsilon_d}\,p^2$, and the two numerical tests hold by taking $\varepsilon_d<1/4096$. The two sides just found give
$$
             c\sqrt{\varepsilon_d}\,p^2(s-1)\log p
                   \le C_d(1+H)+C'_d\varepsilon_d p^2\log p .
$$
Since $s-1\ge1$, choose $\sqrt{\varepsilon_d}<c/(2C'_d)$ and absorb the last term. This proves (1). The cutoffs and constants are effective to the extent of the cited directional bounds.

## 3. Consequences for the actual original denominator

[R1336, (PM.1)–(PM.2)](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) supplies the actual $G_{\mathbf Q}$-isomorphism from the single perfect-power hypothesis and gives $j(F_r)=(-4x([r]G)/d)^3$. [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md) identifies the integral free generator up to sign with the original CM point, so $(-4x(G)/d)^3=j_0$. On the fixed curve,
$$
                  h(j(F_r))=6r^2\widehat h(G)+O_d(1).
$$
This follows from the height difference for $x$ and functoriality for the fixed degree-three map on the $x$-line. It proves (2), and in particular excludes $s\ge2$ throughout every fixed window $r\le Dp$ for sufficiently large $p$.

For $r=p$ with $p\equiv5\bmod6$, cubing is bijective on $\mathbf F_p$, hence $\#M_d(\mathbf F_p)=p+1$ at each good prime $p$. Therefore $[p]G$ reduces to $-G$ and $[p+1]G$ is in the rational formal group. Since $G$ has integral coordinates with $x(G)y(G)\ne0$, the map $P\mapsto(-4x(P)/d)^3$ is étale at the reduction of $-G$ after deleting a fixed finite set of primes. Its differential on the tangent line is a unit (the factors other than a constant are $x(G)^2y(G)$). Translation by $G$ identifies this disk with the disk at the origin. It follows that
$$
                s=v_p(j(F_p)-j_0)=v_p(B_{p+1})\ge1 .
$$
Here in a good integral equation a point reducing to the origin satisfies $v_p(x)=-2v_p(z)$. The point $[p+1]G$ is nonzero because $G$ has infinite order. Equation (2) implies (3).

To record exactly what is removed, take the actual labelled three-isogeny preimage $Q$, the residue $z=\overline{(1+Y(Q))/2}$, $L=p^{-1}\log((1+Y(Q))/2)\bmod p$, and the scalar $c=-9b$ of [R1366, (TU.5)–(TU.6)](R1366-original-three-isogeny-preimage-units-and-elliptic-second-digit.md). The marked elliptic second digit $\tau$ is nonzero by (3): the change $M_d\to E_0$ and the three-isogeny have unit differential at $p$, and the formal logarithm on the unramified depth-one disk preserves valuation. The two identities in (TU.6) give $c\ne1$, $L\ne0$, and $h(z)=-\sum_{i=1}^{p-1}z^i/i=0$; the last conclusion is also the contrapositive of (TU.2). [R1378](R1378-original-equal-index-Fermat-zero-scalar-exclusion.md) already excludes $c=0$. Thus the surviving scalar belongs to $\mathbf F_p\setminus\{0,1\}$. The half-point identities of [R1368](R1368-original-four-half-points-and-half-logarithm-condition.md) apply with their nonzero-second-digit premise now proved. These conditions do not exclude the surviving scalars or all unbounded indices $r$.