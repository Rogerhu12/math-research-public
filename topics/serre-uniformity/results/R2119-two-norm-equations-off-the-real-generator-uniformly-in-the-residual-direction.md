# The two norm equations away from the real generator, uniformly in the residual direction

**Proved.** Let $p$ be a large prime and $d$ a fixed positive integer with $p\nmid d$. For any line $\mathcal L\subset\mathbf F_p^2$ through the origin, let $N(H)$ count integral quadruples with
$$
        x^2+p y^2=u^2+d v^2\le H^2,\qquad y\ne0,\qquad
                   (u,v)\bmod p\in\mathcal L .
$$
For $\sqrt p\le H\le p^{1+1/32}$ one has uniformly
$$
                N(H)\ll_{d,\epsilon} H p^{-1/16+\epsilon}.           \tag{1}
$$
In particular the bound does not deteriorate for directions containing an anomalously short vector. The condition $y\ne0$ is essential to the proof.

For the [class-twist partial series](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md), take an actual fixed class-number-one rotation field $K=\mathbf Q(\sqrt{-d})$ with $d$ square-free, $p$ inert there and $p\equiv3\bmod4$. Let $k=\mathbf Q(\sqrt{-p})$, $R=kK$. Consider integral ideals $\mathfrak A$ of $R$ prime to $2p$ with principal norm to $k$. Write
$$
 N_{R/k}\mathfrak A=((x+y\sqrt{-p})/2),\qquad
 N_{R/K}\mathfrak A=((u+v\sqrt{-d})/2).
$$
For any single direction for the latter generator modulo $p$, the sum of $(N\mathfrak A)^{-1/2}$ on the part with $y\ne0$, $2\sqrt{N\mathfrak A}\le p^{1+1/32}$, is $\ll_{d,\epsilon}p^{-1/16+\epsilon}$. One may take the union over the bounded number of unit choices. This is the size of the absolute central weights of the algebraic weight-one Hecke character on ideals in these partial sums.

## 1. Two lattices at most

Modulo $p$, choose a nonzero vector $(u_0,v_0)$ on the line. For $(u,v)=t(u_0,v_0)$ we have $x^2=t^2(u_0^2+dv_0^2)$. Thus $(u,v,x)$ lies on one of at most two lines modulo $p$. If the coefficient is a nonsquare only the zero triple is possible and we may use any one isotropic line, for example $(1,0,1)$. The inverse image $\Lambda$ of any line used is a lattice of determinant $p^2$ and
$$
              Q(u,v,x)=(u^2+d v^2-x^2)/p
$$
is integer valued on it. Two independent lattice vectors have cross product divisible by $p$ in all coordinates and hence of length at least $p$.

Take a reduced basis $z_1,z_2,z_3$ with lengths comparable to the successive minima $\lambda_1\le\lambda_2\le\lambda_3$. In fixed dimension such a basis follows, for example, by choosing a shortest primitive vector, projecting orthogonally, and recursively lifting a reduced basis with longitudinal error at most half the first length. To see comparability, the projected minima are bounded above by the next original minima, and the first projected minimum is at least $\sqrt3\,\lambda_1/2$ by lifting. Lifting independent projected short vectors conversely bounds the next original minima. This gives the stated comparison by induction. By Minkowski's second theorem and the cross-product observation,
$$
         \lambda_1\lambda_2\lambda_3\asymp p^2,\qquad
         \lambda_1\lambda_2\gg p.
$$
Cramer's rule bounds each coefficient of an admissible vector by $O(H/\lambda_i)$.

## 2. Slices taking nonzero square values

On any primitive direction $z$ of the chosen basis, with the remaining vector $w$ fixed in the span of the other two, write
$$
                 Q(tz+w)=A t^2+B t+C.
$$
All relevant coefficients are of polynomial size in $p$. This follows since $\Lambda$ contains $p\mathbf Z^3$, $H$ is polynomial, and only basis vectors of bounded multiples of these sizes are used. If $A\ne0$ and $\Delta=B^2-4AC\ne0$, the number of solutions $y^2=Q(tz+w)$ in the box is $O_{d,\epsilon}(p^\epsilon)$. Indeed
$$
                         (2At+B)^2-A(2y)^2=\Delta .
$$
For square $A$ factor over $\mathbf Z$. Otherwise use the quadratic field $\mathbf Q(\sqrt A)$: the principal ideal of the factor $2At+B+2y\sqrt A$ divides $(\Delta)$, giving at most $\tau(|\Delta|)^2$ possibilities by prime factorization. Each gives $O(\log(2p))$ elements of that norm in the box since both conjugates have polynomial upper bounds and reciprocal polynomial lower bounds. Imaginary quadratic units are bounded in number, and any expanding real quadratic unit is at least the golden ratio in absolute value by its integral trace and norm. This proves uniformity without fixing the quadratic field.

For $w\ne0$ no independent slice can be an identically squared rational linear polynomial, including a nonzero constant square. Otherwise the restriction of $Q$ to the plane spanned by $z,w$ is a square of a rational linear form by homogenizing. Its graph would give a two-dimensional totally isotropic rational space for
$$
                  u^2+d v^2-x^2-p y^2.
$$
The determinant $dp$ is nonsquare. A nondegenerate four-dimensional form admitting such a plane has square determinant: in a basis beginning with this plane the matrix has upper blocks $0,B$ and lower blocks $B^t,C$ with determinant $\det(B)^2$. In particular for $A\ne0$ and $\Delta=0$ there are no solutions with $y\ne0$ when $w\ne0$, as a single such solution would make $A$ a rational square. When $A=0$, a nonconstant linear slice gives at most $O(H/\sqrt p)$ possibilities, by counting $y$, and a constant slice gives none. The line $w=0$ always has $O(H/\sqrt p)$ solutions by this same count for nonzero $y$.

## 3. The number of slices

If $\lambda_2\ge H p^{-1/8}$, slice in the first direction. There are $O(p^{1/4})$ choices of the other two coefficients, each contributing $O_{d,\epsilon}(p^\epsilon H/\sqrt p)$ or less, by §2. This suffices.

Otherwise the span of $z_1,z_2$ contains a direction $z$ with $Q(z)\ne0$ amongst $z_2,z_1,z_1+z_2$. A nondegenerate ternary form cannot vanish identically on a plane. If the first direction is used, the number of choices of the other two coefficients is at most
$$
        O\big((1+H/\lambda_1)(1+H/\lambda_3)\big).
$$
The same holds if the second or the sum is used, since the change of coefficients for the sum leaves a first coefficient bounded by $O(H/\lambda_1)$. We have
$$
 \lambda_1\gg p/\lambda_2\gg p^{3/32},\qquad
 \frac{H^2}{\lambda_1\lambda_3}\ll
 \frac{H^2\lambda_2}{p^2}\le H p^{-1/16}.
$$
Thus there are $O(Hp^{-1/16})$ slices. Only the line through the origin can cost more than $O_{d,\epsilon}(p^\epsilon)$, and its $O(H/\sqrt p)$ cost is admissible. This proves (1).

For the ideal assertion the two principal relative norms have the same absolute norm $N\mathfrak A$. Hence the equation above holds with common value $4N\mathfrak A$. At a given norm $m$ there are at most $\tau(m)^4$ ideals in a quartic field, by rational prime factorization. On each dyadic interval $2\sqrt m\asymp H$ the weight is $O(1/H)$ and the multiplicity is $O_\epsilon(p^\epsilon)$, so (1) gives the result after decreasing $\epsilon$ and summing. No a priori distribution of the directions is needed.
