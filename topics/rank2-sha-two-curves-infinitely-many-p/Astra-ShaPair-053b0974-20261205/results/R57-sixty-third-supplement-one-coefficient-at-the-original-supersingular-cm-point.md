# A single coefficient at the original supersingular CM point

Use the fixed conductor-one principal mark and the three honest signed primes of R57.59. The curve has good reduction at the study prime. Thus $Q:J[p^a]\twoheadrightarrow E[p^a]$, $E:y^2=x^3-x$, is the actual finite-flat signed quotient there. Use the Hilbert class field $H$ of $k=\mathbf Q(\sqrt{-30003})$. Take a sufficiently large study $p$ inert in $k$. The prime $(p)$ of $k$ is principal, so each completion $L$ of $H$ over it is the unramified quadratic extension of $\mathbf Q_p$. Impose the central-trivial congruence $p\equiv\pm1$ at the fixed fine marking, or use the original prime-to-$p$ marked trace when it is defined at that level. Both splitting types of $p$ in $\mathbf Q(i)$ can be imposed, for instance by the corresponding dyadic congruence and the conjugation class in $H/\mathbf Q$. The Hilbert class field is unramified at $2$, so its intersection with the dyadic cyclotomic field is $\mathbf Q$. The auxiliary signed primes are chosen after $p$ by R57.59 (1).

Let $m=p^a$, $\sigma$ the Frobenius of $L/\mathbf Q_p$, and $A_p=a_p(E)$. On each framed integral residue disk of the principal mark $x$ choose the parameter described below. It vanishes at the actual characteristic-zero CM lift. Write the Abel–Jacobi pullback of an integral lift of the one-dimensional Lie quotient coordinate as
$$
               \ell=\sum_{n\ge1}c_{n-1}u^{n-1}\,du .
$$
There is a $U$ of $p$-valuation one, determined by this coordinate and the actual $p$-neighbors of $\sigma x$. If a fixed fine trace or old toric projection is present, write $\mathrm{Tr}_{\rm old}$ for its given linear combination of the expressions at these marks. The actual $Q$-Kummer reading $z\in\mathcal O_L/m$ of the degree-corrected principal point satisfies
$$
 (1+p-A_p\sigma)z
   =-\mathrm{Tr}_{\rm old}\sum_{r\ge1}
       \frac{c_{r(p+1)-1}\,U^r}{pr}
                 \quad\bmod m.                                             \tag{1}
$$
The operator on the left is invertible. In particular the first digit is determined by one coefficient on each actual finite marked branch,
$$
 (1-A_p\sigma)\bar z
    =-\mathrm{Tr}_{\rm old}\bigl((U/p)c_p\bigr)\pmod p .                   \tag{2}
$$
On the original signed global packet $z$ reads $\mathrm{res}_L Z/40$ in the local Kummer coordinate, as in R57.59 (1). The original old projection and the componentwise degree correction are part of this assertion.

## The local finite-class coordinate for both study types

Use the isogeny $v:B=J/\ker Q\to J$ with $v\pi=[m]$. Its kernel is $E[m]$. For all sufficiently large $p$,
$$
   \#E(\mathbf F_{p^2})=(p+1)^2-A_p^2\ \in\mathbf Z_p^\times .
$$
Indeed the rational $2$-torsion implies $A_p$ is even, and $|A_p|\le 2\sqrt p$ excludes $A_p\equiv\pm1\bmod p$ for large $p$. This includes $A_p=0$ at the inert Gaussian primes. In the special fiber over $\mathbf F_{p^2}$, the map $v$ is an isomorphism on rational points. Its rational kernel is zero and the two isogenous abelian varieties have the same point count. This argument covers an ordinary target with a nontrivial étale kernel as a group scheme. A Jacobian point $D\in J(\mathcal O_L)$ therefore has a unique special preimage, and smoothness supplies any lift $b_0\in B(\mathcal O_L)$. The normalized finite Kummer coordinate is
$$
              \ell(p^{-1}\log_J(D-vb_0))\in\mathcal O_L/m .
$$
The invariant-differential sequence gives one nonunit elementary divisor $m$ for $dv$, and the formal logarithms are isomorphisms on the unramified formal kernels. This is exactly the boundary for $v$, or $Q_*\mathrm{Kum}_m$. Choose the coordinate over $\mathbf Z_p$ so its Galois action is the action on $\mathcal O_L$. The equality of point counts is needed only on the final projected $L$-rational point. Intermediate integrals or lifts at individual old marks may be made over the completed maximal unramified ring.

The special-fiber Eichler–Shimura relation on the given central marking gives $QT_p=(F_E+V_E)Q=A_pQ$. Equality extends from the special fiber of the morphisms of finite-flat group schemes to the generic fiber here: a difference reducing to the zero morphism sends integral geometric points to formal coordinates of valuation at least one. The formal logarithm is injective on that ball for $p>2$ and the images are torsion. Thus the equality holds integrally. Consequently the operator $\sigma^2-T_p\sigma+p$ on the projected Kummer point acts as $1+p-A_p\sigma$, whose determinant is the displayed $p$-unit. The good old $T_3$ acts by $a_3(E)=0$ on the same quotient.

## The full orbit in the marked deformation disk

At $p$ inert in $k$, the conductor-one CM mark is supersingular. The completed fine QM deformation ring, after unramified base change, is the framed deformation ring $W[[u]]$ of the one-dimensional height-two formal $\mathbf Z_p$-module obtained with the matrix idempotent at $p$. Its full unramified quadratic CM order gives the canonical lift. This is Serre–Tate deformation with the matrix idempotent and the fixed prime-to-$p$ labels. The transported center on the target disk after relative Frobenius is the canonical lift of the transported CM order and CM Lie type. It agrees with $\sigma^2x$; on the projected marking this is $x$. If a representative is taken on a finer unramified cover, make the calculation there with the transported mark and take the specified old trace. Equivalently choose conjugation at its fixed prime-to-$p$ marking so the square fixes that representative.

The $p+1$ cyclic subgroups of order $p$ in the generic Morita factor at $\sigma x$ have the same reduction, the unique subgroup of rank $p$ of the supersingular elliptic formal group. The corresponding isogenies reduce to relative Frobenius on the Morita factor, with all prime-to-$p$ labels transported by this isogeny. The targets are exactly the framed level-one quasi-canonical lifts. The index-$p$ over-lattices of the canonical quadratic lattice have end order $\mathbf Z_p+p\mathbf Z_{p^2}$. Gross, *On canonical and quasi-canonical liftings*, Inventiones 84 (1986), 321–326, Proposition 5.3 (2), (3) and proof, gives their simply transitive orbit of size $p+1$ and valuation $1/(p+1)$ for the formal modulus in every regular parameter centered at the canonical lift. These are framed local lifts. At a mark with extra global automorphisms the fine computation followed by the actual prime-to-$p$ trace preserves the multiplicities of $T_p$.

Here the orbit can be linearized simultaneously over $W$. Teichmüller units of $\mathbf Z_{p^2}$ on the source permute the $p+1$ index-$p$ lines in its Tate lattice transitively. The isomorphism of two quotient lifts so induced is framed by the Frobenius conjugate of the Teichmüller unit on the common special target, since their quotient isogenies all reduce to relative Frobenius. Hence the special target's cyclic group $\mu_{p^2-1}/\mu_{p-1}$ permutes this orbit. Central $\mathbf Z_p^\times$ already acts on every deformation, so acts trivially on its framed parameter space. The tangent character of the quotient group is faithful. In a height-two $p$-typical parameter, the first-order modulus is the coefficient of $X^p$ in the $p$-series, whereas the special-fiber linear action on $X$ is multiplication by a Teichmüller unit $d$. Thus the modulus transforms on the tangent by $d^{p-1}$ or its inverse, according to the convention for changing framing. Denote its lifted character by $\lambda$. From any parameter $u_0$ vanishing at the canonical lift take the average of $\lambda(g)^{-1}g^*u_0$ over the cyclic group, divided by $p+1$. This is an integral parameter $u$ with unit linear term and $g^*u=\lambda(g)u$. Thus the neighbor parameters are precisely the multiset $\{\zeta u_*:\zeta^{p+1}=1\}$, and $U=u_*^{p+1}$ has $v_p(U)=1$. Either orientation of the orbit gives the same result. For a second linearizing parameter $u'=d_0u+O(u^{p+2})$, $c'_p=d_0^{-p-1}c_p$ and $U'/p\equiv d_0^{p+1}U/p\bmod p$.

There is also a normalization that evaluates the residue of $U/p$ at every mark. In a Honda framing of the special canonical object choose the Lubin–Tate canonical law $F$ over the unramified quadratic ring with $[p]_F(X)=pX+X^{p^2}$ and linear Teichmüller action. Let $\lambda$ be any nonzero $p$-torsion coordinate and put $\varpi=\lambda^{p-1}$; then $\varpi^{p+1}=-p$. The subgroup generated by $\lambda$ has coordinates zero and $a\lambda$ for $a\in\mu_{p-1}$. Use the norm coordinate $f(X)=\prod_{h}(X+_F h)$ for its quotient as in Gross (5.1). The coefficient $f_1$ is the product of the nonzero $h$, hence $-\varpi$; the reduction of $f$ is $X^p$. Factor $[p]_F=g\circ f$. Then $g_1=p/f_1=\varpi^p$, and $\bar g=X^p$. Both isogenies commute with the linear $\mu_{p-1}$ actions, since $f(aX)=a^pf(X)=af(X)$. They have no terms of degrees $2,\ldots,p-1$. The $X^p$-coefficient of $[p]_{F'}=f\circ g$ on the quotient is therefore $f_1g_p+f_pg_1^p\equiv-\varpi\bmod\varpi^2$. In a framed deformation, the first-order $X^p$-coefficient of the $p$-series is independent of a coordinate change equal to the identity on the special formal group: modulo $\varpi^2$ it is the coefficient of the least-degree nonzero first-order term of $[p]$, since $p=0$ there and the special series starts at degree $p^2$. Choose the tangent of the linearizing parameter $u$ to be this modulus; the integral projection onto its Teichmüller character retains that tangent. Centering at the canonical lift changes a lift of the parameter by an element of $pW$, also zero modulo $\varpi^2$. This proves $u_*=-\varpi\bmod\varpi^2$ and
$$
                        U/p=-1\bmod p .
$$
Indeed this unit is unramified and its reduction is $(-1)^{p+1}\varpi^{p+1}/p=-1$. In these compatible tangent normalizations, (2) has right side $\mathrm{Tr}_{\rm old}(c_p)$. The full-precision $U$ in (1) is retained unchanged.

## The finite sum in the Kummer coordinate

For one mark $x$, $D'=(\sigma^2-T_p\sigma+p)[x]$ has componentwise degree zero and trivial reduction, by the preceding description, the conjugation marking and the central-trivial $p$-diamond. Its logarithmic reading is the negative sum of formal primitives of $\ell$ from the canonical center to the $p+1$ neighbors. The original degree correction is $1-4^{-d}T_3^d$, with the original component exponent $d$. It commutes with $D'$, and its second term gives zero after applying the finite Kummer coordinate on the already degree-zero $D'$. Thus there is no extra Hodge or cusp term. Integrate over the complete orbit. The sum of $n$-th powers is zero unless $p+1\mid n$, and is then $(p+1)U^{n/(p+1)}$. Dividing by $p$ gives precisely (1). The formal abelian logarithm over the tame extension is used only to evaluate these convergent primitives. Their sum is the logarithm of the unramified formal point.

The $r$-th contribution in (1) has valuation at least $r-1-v_p(r)$, so only finitely many terms are needed at any precision. For $a=1$ every $r\ge2$ vanishes. For arbitrary $a$ every $r\ge2a+1$ vanishes, since $v_p(r)\le(r-1)/(p-1)$. An arbitrary integral lift of $\ell$ gives the same truncated result. The formula detects the order of the actual local class, which is a lower bound on the order of the global class. It gives no general nonzero lower bound for $c_p$ at this specified CM mark.

## A canonical principal part and the effect of changing the CM lift

In the geometric special fiber put $s=\bar x$, and let $\partial_s$ send a principal part at $s$ to the corresponding class in $H^1(X,\mathcal O_X)$. Choose its sign so that Serre pairing with a regular differential is the residue of their product. The local class
$$
      \Xi_x=\partial_s\bigl(\overline{U/p}\,\bar u^{-p-1}\bigr)
$$
is independent of the linearizing parameter. Indeed the change $u'=d_0u+O(u^{p+2})$ gives identical principal parts after multiplying by the transformed scalar. Its Serre pairing with $\bar\ell$ is $\overline{(U/p)c_p}$. This construction uses the framed quadratic CM lift at the actual supersingular point. For the signed output use the same finite old trace and the actual $\omega_Q$.

There is a relative identity on the full geometric Lie algebra. Suppose two unramified quadratic canonical lifts $x,y$ in the same disk, with possibly different embedded CM orders, are both defined with their given labels over $L$. Assume their Frobenius-transported stars have the central-trivial labels as above. Identify $H^1(X,\mathcal O_X)$ with the special Jacobian Lie algebra. Then
$$
 \Xi_y-\Xi_x=-(1-T_p\sigma)\,
       \overline{p^{-1}\log_J([y]-[x])}.
$$
Indeed applying the calculation of the entire star to any regular differential, before the signed projection and with no use of its eigenvalues, gives the negative pairing with $\Xi_x$ for $p^{-1}\log_J(D'([x]))\bmod p$. Every special regular differential lifts on the smooth proper integral curve. Subtract the formula at $y,x$, use $\sigma^2=1$ on $L$ and $p=0$ on the reduced Lie algebra, and use perfect Serre duality. The tangent on the right is the Abel–Jacobi image of the displacement of the two lifts modulo $p^2$. This identity does not ensure the existence of two distinct global marks on the original packet in a common disk.

Primary sources: R57.33 and R57.59 for the marked finite-flat quotient and Kummer normalization; B. Gross, Proposition 5.3, https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf (appendix, §5); B. Poonen and A. Buium, §§4.4–4.5, https://math.mit.edu/~poonen/papers/local.pdf, for Serre–Tate deformation of the QM object, as also used in R57.59.
