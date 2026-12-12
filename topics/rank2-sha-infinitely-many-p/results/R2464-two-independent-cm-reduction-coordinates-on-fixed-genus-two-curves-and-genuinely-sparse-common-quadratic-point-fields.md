# R2464 — Two independent CM reduction coordinates on fixed genus-two curves and sparse common quadratic point fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-independent-cm-reduction-coordinates-on-fixed-genus-two-curves-and-genuinely-sparse-common-quadratic-point-fields.md)。以下保留全部证明正文。

# Two independent CM reduction coordinates on fixed genus-two curves and sparse common quadratic point fields

Put $E_D:y^2=x^3+D$. The original curve $E_{225}$ and its inverse $E_{1/225}$ admit the following simultaneous construction. Fix an odd integer $M$ and a finite set of sufficiently large good rational primes $\ell\nmid M$, with $\ell>C M^8$ for an absolute constant after the fixed bad primes are omitted. Prescribe independently any two classes in the reduction quotients modulo $M$ of these two curves at each prime. There exist infinitely many linearly disjoint real quadratic fields, each carrying one actual non-torsion point on each original curve, both anti-invariant under quadratic conjugation, realizing all the prescribed data at common degree-one places. The union of all rational primes ramifying in this family can have natural density zero.

For the Gaussian curves $G_A:y^2=x^3-A^2x$ and $G_B:y^2=x^3-B^2x$ with fixed positive rational $A,B$, the same finite simultaneous realization and linear disjointness hold, with the finitely many old primes depending on $A,B$. In particular this applies to the two original curves $A=137,B=219$. If $A=B$, the two points are independent on each resulting quadratic twist for sufficiently large parameter. The zero-density ramification assertion in this note is for the pair $E_{225},E_{1/225}$.

## The maps and the actual odd division covers

Use the smooth genus-two curve
$$
                 C:\ y^2=u^6+225 .
$$
Its first map is $(u^2,y)$ to $E_{225}$. The second initially has coordinates $(z,v)=(u^{-2},y/u^3)$ with $v^2=1+225z^3$. Multiplying each coordinate by $225$ gives a point of $E_{225^2}$, since $(225v)^2=(225z)^3+225^2$. This curve is rationally isomorphic to $E_{1/225}$ by scaling, since $225^2/(1/225)=15^6$. All maps extend to the smooth projective curves.

For the Gaussian pair set $e=A/3$, $k=3B/(2A^2)$, and take
$$
                C_{A,B}:\ y^2=(ku^2+e)^3-A^2(ku^2+e).
$$
Its sextic is separable since the three roots $-A,0,A$ are distinct and different from $e$. The first map is $(ku^2+e,y)$. To check the second put $z=u^{-2}$, $v=y/u^3$, $c=e^3-A^2e$, $b=(3e^2-A^2)k$. Then $(X,Y)=(cz+b/3,cv)$ gives $Y^2=X^3-B^2X$. Indeed the three branch values $z=k/(r-e)$ for $r=-A,0,A$ map respectively to $X=0,B,-B$, and the resulting monic cubic has precisely these roots.

In either model the involution $u\mapsto-u$ fixes the first map $f_1$ and negates the second $f_2$. They each have degree two. The two cross homomorphisms $f_{i,*}f_j^*$ vanish, because the involution changes their sign and the group of homomorphisms of abelian varieties is torsion-free. Thus the map from the Jacobian onto the product of the two elliptic curves, composed with its polarized dual, is $[2]$ on that product. Both have dimension two, so this is an isogeny with kernel killed by two.

For either curve $C$ and any pair of local representatives $R=(R_1,R_2)$ in the product $B(\mathbf F_\ell)$, form the cover
$$
                       [M]Q=(f_1(c),f_2(c))-R,\qquad c\in C .
$$
It is geometrically connected and finite étale of degree $M^4$. Indeed over the algebraic closure the translation is immaterial. The Abel–Jacobi map induces an isomorphism on the geometric maximal abelian fundamental group modulo $M$, equivalently on its characters by the Jacobian description of $\operatorname{Pic}^0[M]$. The following isogeny induces an isomorphism modulo $M$ since $M$ is odd. Hence the full deck group of the multiplication cover occurs. The same calculations hold at good reduction away from the fixed primes and $2M$. Its genus is $1+M^4$ by Riemann–Hurwitz. The Weil bound gives an $\mathbf F_\ell$-point away from $u=0,\infty$ and the branch points if $\ell>C M^8$: the excluded fibers have at most $10M^4$ points. The resulting finite $u_\ell$, ordinate $y_\ell\ne0$, and its pair of images give the required local tuple. The construction imposes no relation between the two target coordinates, even when the target curves are identical.

## Specialization and independence

Choose an integer $u$ in the indicated residue classes by CRT, taking $u$ arbitrarily large and positive. The sextic value is then positive, since its leading coefficient is positive. For either fixed separable sextic, to obtain a new independent quadratic field choose a rational prime $q$ unramified in all previous fields and outside the tests and old denominators, where the sextic has a simple root. Such primes exist by Chebotarev in its splitting field. Lift the root modulo $q^2$ so the sextic value has valuation exactly one; this is compatible with every test by CRT. The new quadratic field is ramified at $q$ and linearly disjoint from the preceding compositum. Its two possible ordinate signs give opposite points on both curves; at each chosen prime take the sign from the prescribed local point.

The elliptic images have infinite order for large $u$, since their abscissae are nonconstant rational functions of $u$, and on each fixed curve $\hat h(P)=h(x(P))/2+O_E(1)$ for algebraic points. Both points lie in the anti-invariant group and thus give rational points on the corresponding quadratic twists. For $A=B$ the maps $f_1+f_2$ and $f_1-f_2$ have the same degree by $u\mapsto-u$, and these degrees sum to $2\deg f_1+2\deg f_2=8$ by the theorem of the square. In particular both maps have degree four. Their abscissae factor through the hyperelliptic parameter $u$ and are rational functions of degree four; those of each $f_i$ have degree two. Consequently the two individual canonical heights are $h(u)+O(1)$ and both sum and difference heights are $2h(u)+O(1)$. The height pairing off-diagonal is bounded and the determinant is positive for large $u$. This proves actual rank at least two on these twists while retaining the prescribed finite pair of reductions.

## Simultaneous sparse ramification for the original Eisenstein pair

Fix the preceding finite set of test primes. Choose a squarefree $h$ supported on odd primes avoiding $2,3,5$ and every $\ell(\ell-1)$ in that finite list. Replace $u$ by $v^h$. This is a bijection on each $\mathbf F_\ell^\times$, so the previously found residues can still all be realized. The actual common quadratic field is $\mathbf Q(\sqrt{v^{6h}+225})$. Every ramified rational $q\nmid30h$ satisfies that $-225$ is an $h$th power modulo $q$. Indeed $q$ divides the sextic value and $v$ is a unit there.

The latter set of primes has natural density exactly $\varphi(h)/h$. For each $r\mid h$ use the splitting field of $X^r+225$. Over $\mathbf Q(\mu_h)$ its relative degree is $r$, since $3$ is unramified in this cyclotomic field and $-225$ has valuation two there. The relative extensions have mutually coprime degrees. Therefore their compositum over $\mathbf Q$ has order $\varphi(h)\prod_{r\mid h}r=\prod_{r\mid h}r(r-1)$ and its Galois group is the full product of the affine groups on $\mathbf F_r$. In one affine group, each element with nonidentity linear part has one fixed point, and among translations only the identity has a fixed point. Thus $(r-1)^2$ elements have a fixed point out of $r(r-1)$. Having a root in every factor is equivalent to being an $h$th power in the cyclic group $\mathbf F_q^\times$. Chebotarev gives the product density.

Now take $h_j$ to be the successive products of all allowed primes, so $h_j\mid h_{j+1}$ and $\varphi(h_j)/h_j\to0$. Construct one new independent quadratic field at each step by the simple-root condition for $v^{6h_j}+225$, taking the extra ramified prime outside the preceding fields. For any fixed $k$, all ramification from the fields with $j\ge k$, outside $30h_k$, satisfies the fixed $h_k$th-power condition: divisibility of the value always gives this conclusion even if the ramified prime divides a later $h_j$. Only finitely many primes come from $j<k$. The upper natural density of the whole ramification union is at most $\varphi(h_k)/h_k$ for every $k$, hence is zero.

This differs from [the common sextic twist construction](../notes/2026-12-07-common-sextic-twists-with-two-independent-points-and-fixed-local-characters.md): the present fields are actual quadratic point fields, and both finite quotient reductions can be freely prescribed in the same field. The fixed finite tests do not force a uniform quadratic field or the original usual primary group to be finite.
