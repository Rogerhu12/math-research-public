# A weighted many-target jet inequality on the four-point line

**Proved.** Use the curve of elliptic curves with a specified point of order four and a full $p$-basis of fixed primitive Weil pairing $\zeta$, $p>7$ prime. Work on the smooth affine parameter line below with coordinate $b$, and put $n=p(p^2-1)$, $k=\mathbf Q(\zeta)$. Choose finitely many target sets $Z_i$ of geometric points, each stable over $k$, allowing overlaps, with weights $a_i>0$. Let $\mathcal T$ be any finite set of **distinct** algebraic test points disjoint from the targets. Suppose
$$
 \sum_i |Z_i|a_i\le n/3,\qquad
 h(b_z)\le H_0\ (z\in Z_i),\qquad h(b_x)\le H_1\ (x\in\mathcal T),
 \qquad H_0,H_1\ge\log p.
$$
Take a common number field containing all data with normalized place weights $n_v=[M_v:\mathbf Q_q]/[M:\mathbf Q]$. For each $x$ use any finite collection of finite places $v$ over $q\nmid 2p$, **at most one record per place for this $x$**. A record consists of a target $z\in Z_{i(x,v)}$ and a depth $d_{xv}>0$, measured with $v_q(q)=1$, such that the two good marked curves are isomorphic modulo the ideal of elements of valuation at least $d_{xv}$. This may be checked after a finite local extension. Require $\sum_v n_v d_{xv}\log q\le H_1$ at each $x$. Then
$$
 \boxed{\displaystyle
  \sum_{x,v} n_v\,a_{i(x,v)} d_{xv}\log q\ \ll\
   (|\mathcal T|+n)H_1+
    \frac{|\mathcal T|}{n}\,H_0
                       \sum_i |Z_i|(a_i+a_i^2).}                     \tag{1}
$$
The constant is absolute. In particular no common field degree, maximum target weight or common test fibre enters the right side.

## 1. The coordinate at good reduction

Use the Tate normal equation
$$
      y^2+xy-by=x^3-bx^2,\quad P=(0,0),\quad
      \Delta=b^4(1+16b),\quad c_4=1+16b+16b^2.
$$
It works over every local good base occurring in the records. Indeed translate $P$ to zero and take its tangent to be $y=0$. In a Weierstrass equation this makes $a_4=a_6=0$ and $a_3$ a unit since the reduction is not two-torsion. The third intersection $(-a_2,0)$ is $-2P=2P$, hence $a_2$ is a unit and $a_3=a_1a_2$. Scaling by $a_1$ gives the equation above. These choices are unique, since after the point and tangent are fixed there remains only scaling. They commute with reduction to any of the indicated truncated rings. Thus the target and test coordinates and both basis sections agree to the specified depth. Conversely the equation has a point of order four on its smooth locus by the same calculation. The rational function $j=c_4^3/\Delta$ has degree six, so
$$
                          6h(b)=h(j)+O(1)
$$
by the elementary fixed-map height formula.

The full basis cover is geometrically connected of degree $n$. Over the $j$-line with the three special values removed the projective monodromy is the full projective special linear group by complex uniformization and surjectivity of reduction, as in [the two-torus interpolation proof](R2119-small-auxiliary-sections-tested-on-a-two-torus-orbit.md). Restricting to the parameter line gives index at most six in that group, and lifting to the linear group at most twelve. More directly the projective index is one since an action on at most six letters kills every elementary unipotent of order $p$ and these generate. The same argument rules out index two in the linear group.

## 2. Heights of all rows

For monomials of $b$-degree at most $L$ and total affine basis-coordinate degree at most $B$, write $\mathbf v_j$ for the row of their divided derivatives of order $j$ in $b$. The proof of [the uniform divided derivative bound](R2119-uniform-divided-derivatives-at-full-level-on-a-weierstrass-parameter-line.md) gives
$$
             h(1:\mathbf v_j(z))\ll(L+B+j)(h(b_z)+\log p)             \tag{2}
$$
for $L+B\ge1$, and integral Taylor coefficients at all good records. We spell out the changes. At finite $b$ there are no coordinate poles by the division polynomial with constant leading coefficient $p$. At infinity the substitution $X=b^{-2}x,\ Y=b^{-3}y$ is integral. Multiplication of the divided derivatives by $\Delta^j$ clears all finite poles, since the only possible finite ramification lies over the zeros of $\Delta$. The pole bound downstairs for these products is $L+3B+5j$. For every finite Gauss norm $\Delta$ is a unit, so the integral implicit series with scaling $s=p^2 S$ in the cited proof gives the identical coefficient bound $|p|^{-3B-2j}$ before multiplication by $\Delta^j$. This includes the Gauss norm at two. The unit circle stays away from both roots of $\Delta$ and the compact period estimate there is unchanged. Taking the polynomial over all sheets and bounding its $i$-th coefficient by the corresponding $i$-th powers, then using the root bound of that proof, proves (2). At records, the integral expansions agree throughout the residue disk by étaleness of the full basis scheme.

## 3. The sum over the first nonzero derivatives

Choose $n$ monomials $M_l$ of basis-coordinate degree at most $n$ forming a generic basis as in §1 of the two-torus proof. Use the $N=n(L+1)$ independent monomials $b^j M_l$ for $0\le j\le L$. Impose order at least $m_i=\lfloor L a_i\rfloor$ at each point of $Z_i$. There are at most $nL/3$ equations and the kernel is defined over $k$. The maximal minors of independent rows have projective height at most
$$
         C H_0\sum_i |Z_i|\,m_i(L+n+m_i)+O(N\log N)
$$
by (2) and expansion of the minors. The integral small-vector argument in §2 of the two-torus proof, using the same cyclotomic field and kernel dimension at least $2N/3$, gives a nonzero combination $F$ with one coefficient normalized to one and vector $\mathbf c$ satisfying
$$
 \limsup_{L\to\infty} L^{-1}h(1:\mathbf c)
       \ll \frac{H_0}{n}\sum_i |Z_i|(a_i+a_i^2).                     \tag{3}
$$
Here all data except $L$ are held fixed. Vanishing orders at coincident targets need not be added.

At each test point let $r_x$ be the actual order of $F$. Since its pole degree is at most $n(L+3n)$,
$$
                       \sum_x r_x\le n(L+3n).                        \tag{4}
$$
For $u_x=\partial_{r_x}F(x)\ne0$ the integral expansion at each target gives
$$
           |u_x|_v\le \max_j |c_j|_v\,
                         q^{-d_{xv}(m_{i(x,v)}-r_x)_+}.
$$
Indeed after division by a local largest coefficient the Taylor series is integral, and divided differentiation costs only integral binomial coefficients. Applying the product formula and (2) gives
$$
 \sum_v n_v\,m_{i(x,v)}d_{xv}\log q
     \le 2h(1:\mathbf c)+O((L+n+r_x)H_1+\log N)+r_x H_1.
$$
The last term accounts for the possible loss at the first nonzero derivative using the imposed bound on total depth at $x$. Sum this inequality, divide by $L$ and let $L$ tend to infinity. Equations (3) and (4) give (1).
