# Uniform divided derivatives at full level on a Weierstrass parameter line

**Proved.** Use the family
$$
   \mathcal E_u:\quad y^2+xy=x^3+u,\qquad
   D(u)=-u(1+432u),\quad c_4=1,\quad j=1/D(u).
$$
Let $p\ge5$, and on the full basis cover with a fixed primitive Weil pairing write $X_1,Y_1,X_2,Y_2$ for the affine coordinates of the two basis points. Work in characteristic zero over $\overline{\mathbf Q}$. On the smooth affine locus $D\ne0$ write $\partial_r$ for the coefficient of $s^r$ on the branch over $u+s$ through the given point. Thus $\partial_r=(d/du)^r/r!$.

Let $F$ be a linear combination of distinct monomials of $u$-degree at most $L$ and total basis-coordinate degree at most $B$, with coefficient vector $\mathbf a$, and $L+B\ge1$. For a point $z$ above a finite algebraic value $u$ with $D(u)\ne0$,
$$
    h(\partial_r F(z))\ \le\ h(1:\mathbf a)
                 + C(L+B+r)\big(h(u)+\log p\big).                  \tag{1}
$$
More precisely if $\mathbf v_r(z)$ is the vector of the values of $\partial_r$ on **all** these monomials, then
$$
        h(1:\mathbf v_r(z))\le C(L+B+r)\big(h(u)+\log p\big).         \tag{2}
$$
The constant is absolute. The assertion holds for every branch, without a degree factor from the full level. In addition, for any nonarchimedean place with $|p|=1$, $|u|\le1$, $|D(u)|=1$, these Taylor coefficients are integral for every $r$.

## 1. Pole control

Write $n=|\mathrm{SL}_2(\mathbf F_p)|$. The finite étale basis scheme over $D\ne0$ has degree $n$. For a monomial $M$ as above put $G=D^r\partial_r M$. At finite points of the normalized complete curve the basis coordinates have no poles. Indeed the $x$-coordinate satisfies the division polynomial with constant leading coefficient $p$, and $y$ is integral over the $x$-coordinate ring. This is the usual division polynomial formula, e.g. J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, 2009, Chapter III, Exercise 3.7. At a finite branch of ramification index $e$, each differentiation can reduce order by at most $e$, by the chain rule in a uniformizer. The only possible finite ramification is above the simple zeros of $D$, so $G$ still has no finite pole.

At infinity set $w=1/u$, $X=w^2 x$, $Y=w^3 y$. The equation $Y^2+wXY=X^3+w^5$ has integral coefficients there and the same division-polynomial argument applies to $X,Y$. Thus $M$ has pole order at most $e(L+3B)$ and differentiation in $u$ does not increase it. The polynomial over all sheets
$$
      \prod_z(T-G(z))=T^n+\sum_{i=1}^n a_i(u) T^{n-i}
$$
therefore has polynomial coefficients, with $\deg a_i\le i A$ for $A=L+3B+2r$. Indeed each product of $i$ roots has at most that pole order measured in the downstairs valuation. This bound by $iA$ will allow an $i$-th root.

## 2. A single good Gauss point at each finite place

Use the Gauss absolute value on the rational function field in $u$ with radius one at the place in question. The key feature of the family is $|D|=1$ at **every** such valuation, also above two and three. Over a completed algebraic closure of this valued field the elliptic equation is good. We claim that on all sheets the coordinates of either torsion point, continued over $u+s$, have Taylor coefficients of order $j$ bounded by
$$
                              |p|^{-3-2j}.                           \tag{3}
$$
If the point specializes away from zero, choose a one-dimensional affine smooth coordinate in its residue disk. Together with the base parameter $s$ this gives integral power series for the coordinates and for multiplication by $p$ into a formal parameter at zero. The equation cutting out the torsion section is $H(s,t)=0$ with $H(0,0)=0$ and $|H_t(0,0)|=|p|$, by pullback of the nowhere-vanishing invariant differential. Here $t$ is centered on the chosen point. Integral formal series follow directly by solving the Weierstrass equation with a unit partial derivative and using that multiplication is a morphism of the good elliptic scheme. Put $s=p^2 S$, $t=p T$, divide by $p^2$ and solve formally. All coefficients remain integral and the linear coefficient of $T$ is a unit, giving an integral solution $T(S)$ of zero constant term.

If the point specializes to zero, use $b=-x/y$ in the formal group. This can happen only when $|p|<1$. The nonzero root $b_0$ satisfies $|b_0|\ge |p|$ by the integral series $[p](b)=pb+O(b^2)$. Center at $b_0$ and apply the same substitution to obtain $b=b_0+p T(S)$. The reciprocal of $b/b_0$ is integral as a series in $S$, and $x,y$ are respectively $b^{-2},b^{-3}$ times integral power series regular at zero. Translation by $b_0$ is convergent since $|b_0|<1$. This proves (3) in both cases. The same calculation at a fixed good point with $|p|=1$ gives the last assertion of the theorem.

It follows by the nonarchimedean triangle inequality that the Gauss norm of $G$ on any branch is at most $|p|^{-3B-2r}$. Thus **every** coefficient of $a_i$ has norm at most $|p|^{-i(3B+2r)}$ by the Gauss norm equality. This argument bounds the full vector of monomials at once by the same local constants.

## 3. The common complex bound and specialization

On a fixed compact annulus about $|u|=1$ avoiding the zeros of $D$, use finitely many simply connected disks with holomorphic period bases. The normalized lattices range over compact subsets of the upper half-plane and the differential scalings and changes of Weierstrass coordinates are bounded. Every nonzero $p$-torsion point has distance at least $c/p$ from the lattice in these coordinates. The poles of orders two and three in the Weierstrass parametrization give $|X_i|,|Y_i|\le C_0p^3$ on all sheets there. Disks of fixed smaller radius suffice about every point of $|u|=1$. Cauchy's formula therefore bounds $|G|$ on the circle by $(C_1p)^{C_1(L+B+r)}=:U$. Every coefficient of $a_i$ is at most $\binom ni U^i\le(nU)^i$ by a second application of Cauchy's formula.

At any given $u$, use the polynomial now bounded. A root of a monic polynomial is bounded by $\max_i|a_i(u)|^{1/i}$ at finite places and by twice that maximum at infinity, as follows by a geometric series. For finite places this bounds $|G(z)|$ by $|p|^{-3B-2r}\max(1,|u|)^A$. At infinity it gives $2(1+A)nU\max(1,|u|)^A$, since $(1+iA)^{1/i}\le1+A$. Divide by $|D(u)|^r$ and take the maximum over the monomials and $1$ at each place. Summing gives (2) by $h(D(u))\le2h(u)+O(1)$ and $n\le p^3$. Finally the scalar product with $\mathbf a$ costs $h(1:\mathbf a)$ and the logarithm of the number of monomials, absorbed in (1).
