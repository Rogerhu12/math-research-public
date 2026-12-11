# A Laurent coefficient bound independent of the level for the inert binary direction test

Use [the inert binary direction test](R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md) with its three branches, $u=2w$, $r=1+2x=(w-1)^3/w$, and its local coefficient ring $R$. Write $v(2)=1$ even if $K'$ is ramified. Define the logarithmic derivative in the chosen cocharacter coordinate by
$$
               B(u)=u\,d\log U/du,\qquad
               B(2w)=\sum_{n\in\mathbf Z} b_n w^n,\qquad
               h=\min_n v(b_n).
$$
The vector projection to this coordinate takes place after logarithmic differentiation. Put
$$
 a=\lfloor h/2\rfloor,\quad b=\lfloor h\rfloor,\quad
 d=\max(0,2a-2,b-1),\qquad M_0=4+3d .
$$

**Claim.** On each branch the number of solutions for any one prescribed direction is at most
$$
                 \max\{n\ge1:n-1-v_2(n)\le M_0\}.               \tag{1}
$$
Here $h$ is finite even when the Laurent slope vanishes, and $h\le v(m)$. If $h<2$ the bound improves to **five** per branch and to four if $v(m)=h$. If $v(m)>0$ and the first Laurent coefficient $A$ is a unit, there are at most **five across all three branches**, or at most **two** if also $v(m)\le1$.

The bound uses the two-sided derivative on the original annulus. It does not require that an eigen-differential normalized at a cusp be primitive at the supersingular point.

## 1. Reduction on the circle

The single pullback differential on $Y$ is nonzero as in §4 of the inert test, and the annulus is not constant, so $B$ is not identically zero. The Laurent unit of each lift has integral logarithmic derivative on the annulus, with coefficients at $u^j,(8/u)^j$ integral for $j>0$. Indeed use the geometric expansion of its inverse after removing the constant and the slope monomial. The normalized unit is one plus a function strictly smaller than one on each closed subannulus. The coefficient bounds follow by approaching the two ends. The constant term of the logarithmic derivative contributed by this unit is zero, by differentiating its convergent logarithm on each closed subannulus. In particular
$$
          b_0=m,\quad v(b_j)\ge j,\quad v(b_{-j})\ge 2j
                               \qquad(j>0).
$$
Choose $\eta\in R$ of valuation $h$. The reduction of $B(2w)/\eta$ is a nonzero Laurent polynomial $B_0(w)$ supported in $[-a,b]$.

The sum of the logarithmic differentials on the three branches is zero, since the sum of the three points $B(P)$ of the inert test is zero (here $B(u)$ denotes the derivative and not that point). On reduction the three coefficients relative to $dr$, after division by $\eta$, are
$$
              q_i=B_0(w_i)\frac{w_i}{(w_i+1)^2}
$$
by differentiating $r=(w-1)^3/w$. They are regular at the three branches over $r=1$ and have sum zero. These identities can be checked formally using the Hensel series in $r-1$ with integral coefficients, **before** substituting $2x$.

The splitting curve of the residual equation has a rational parameter $z$ over the algebraic closure of the residue field:
$$
 \begin{aligned}
  w_1&=1/(z(z+1)),& w_2&=z^2/(z+1),&w_3&=(z+1)^2/z,\\
  r&=(z^2+z+1)^3/(z^2(z+1)^2).
 \end{aligned}
$$
Substitution verifies the equations, and $z\mapsto z+1$ and $z\mapsto1/z$ give transpositions generating the full permutation group. The rational map has degree six and is étale at $r=1$ (the derivative is nonzero there). Thus an identity of these functions in the local series is also a rational identity. In particular $\sum q_i=0$ on this curve.

Every nonzero combination of the three $q_i$ with sum-zero coefficients is nonzero as a rational function. The sum-zero plane in characteristic two is absolutely irreducible under $S_3$: a three-cycle has two distinct primitive eigenvalues, exchanged by a transposition. The combination map on that plane is equivariant and cannot be zero since otherwise all three functions would be equal and hence zero by their sum, whereas $B_0\ne0$.

At the primitive cube roots of unity each $q_i$ has a pole of order at most two, since $w_i+1$ has a simple zero. At $0,1,\infty$ the $w_i$ have zeros of order two or poles of order one. Hence the pole order there is at most $d$. There are no other poles. A nonzero combination as above has vanishing order at most $M_0$ at our point over $r=1$.

## 2. Returning to the direction equation

Put $f_D=\det(C(x),d_D)$ for a primitive integral generator $d_D$ of the required line. In a splitting coefficient field the integral trace-zero lattice is the sum-zero plane of the three embeddings, also on reduction since the cubic is unramified. Its determinant functional extends uniquely by zero on the constants, so its three coefficients reduce to a nonzero sum-zero triple. Up to the unit three, $f_D'(x)/\eta$ is exactly the corresponding combination of the normalized logarithmic derivatives relative to $dr$, evaluated at $r=1+2x$. The factor $dr/dx=2$ cancels the two in the logarithm normalization. The normalized derivative before substitution thus has integral series coefficients and at least one unit coefficient of index $j\le M_0$.

Consequently if $f_D=\sum c_n x^n$, then
$$
    v(c_n)\ge h+n-1-v_2(n)\quad(n\ge1),\qquad
    v(c_{j+1})=h+j-v_2(j+1)\le h+M_0 .
$$
Strassmann gives (1), with the constant coefficient allowed to dominate as well.

For $h<2$ the reduced Laurent polynomial is $a_0+a_1 w$. Put $y_i=w_i+1$, so that $y_i^3=r(y_i+1)$. Then
$$
           q_i=\big((a_0+a_1)y_i+a_1 y_i^2\big)/r,\qquad
                      dy_i/dr=(y_i+y_i^2)/r .
$$
On any two distinct branches the $y_i$ and their derivatives have invertible two-by-two matrix at $r=1$: its determinant is $y_i y_j(y_i+y_j)/r$. Thus any nontrivial sum-zero combination of the $y_i$ has order at most one, since their sum is zero and any two form a basis for their span. For the $y_i^2$ the corresponding bound is two by taking square roots of the coefficients. If $a_0(a_0+a_1)\ne0$, the two functions $q_i,q_j$ also have invertible matrix of values and derivatives, since $dq_i/dr=a_0 y_i^2/r^2$. If $a_0=a_1\ne0$ the $q_i$ are a common invertible factor times $y_i^2$. In either case $M_0$ can be replaced by two, giving at most four zeros.

If $a_0=0$ one must allow a higher order:
$$
                          q_i=a_1 y_i^4/r^2 .
$$
Thus the order is at most four, by taking fourth roots of the coefficients as above. Moreover the entire reduced combination is a square, so every odd $j$ in its expansion at $r=1$ has zero coefficient. Thus for odd $j=n-1$ the lower bound for $v(c_n)$ in §2 is strict. For $n>5$ one has $n-1-v_2(n)>4$ except at $6,8$ where equality holds but $n-1$ is odd. This proves the bound five.

Finally if $v(m)>0$ and $A$ is a unit then (3) of the inert test requires exactly one of the three conjugate reduced directions $\alpha^2$ and its rotations. These directions are distinct, so at most one branch is possible. We have $h\le1$ since $b_1/2\equiv A$ modulo the maximal ideal: in the Laurent unit every term containing a negative power in a contribution to the coefficient at $u^1$ carries a factor eight. This proves the combined bound five. When $v(m)\le1$ the constant coefficient $a_0$ is nonzero. At $r=1$ on the allowed branch $1/(w+1)^2$ is evaluated at $w=\alpha^5$ in the formula for $q_i$, giving
$$
                         a_0\alpha^4+a_1\alpha^2.
$$
The trace subtraction leaves this unchanged and it is not proportional to $\alpha^2$. Thus $j=0$ works in §2, giving at most two zeros.

This test is uniform once a bound for $h$ is given. The nonzero differential alone supplies no absolute bound here on the normalized sizes of the annulus coefficients.
