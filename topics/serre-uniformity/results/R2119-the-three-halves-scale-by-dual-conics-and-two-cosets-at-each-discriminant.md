# The three-halves scale by dual conics and two cosets at each discriminant

**Proved.** Fix positive integers $w,d$. For every large prime $p$, every line $\mathcal L\subset\mathbf F_p^2$ and $\sqrt p\le H\le p^{3/2}$, the number of integral solutions
$$
 w(x^2+py^2)=u^2+dv^2,\quad x^2+py^2\le H^2,\quad
            y\ne0,\quad (u,v)\bmod p\in\mathcal L
$$
satisfies
$$
       \frac{N(H)}{H}\ll_{d,w,\epsilon}p^\epsilon
                  \left(p^{-1/3}+(H/p^{3/2})^{2/3}\right).             \tag{1}
$$
This saves a power up to $H=p^{3/2-\eta}$ for every fixed $\eta>0$. We use the hyperplane method of T. D. Browning and D. R. Heath-Brown, [*Counting rational points on quadric surfaces* (2018 preprint), Lemmas 2.5 and 2.6](https://arxiv.org/pdf/1801.00979). The new estimate at individual dual values uses the isotropic congruence defining our lattice.

## 1. Normalization

For $H\le p$ use [the four-thirds bound](R2119-the-four-thirds-scale-for-two-norms-by-primitive-directions-on-isotropic-slices.md). Use either of its lattices $\Lambda$ reducing onto an isotropic line $\ell$ for $A=\operatorname{diag}(1,d,-w)$ in three variables. If its first minimum $\lambda_1\le\sqrt p$, the sharper term retained at the end of that proof gives
$N_\Lambda(H)\ll p^{o(1)}(H/\sqrt p+H^2/p^{3/2})$, sufficient. Otherwise put
$$
  L=p^{-1/2}\Lambda\oplus\mathbf Z,\quad
  G=\operatorname{diag}(A,-w),\quad R=H/\sqrt p,\quad
  Y=(R/\sqrt p)^{1/3}.
$$
Count zeros of $G$ in $L$ of length $\ll R$, where $\sqrt p\le R\le p$ and $1\le Y\le p^{1/6}$. The bilinear form on $L$ is integral with determinant $dw^2p$, and $\det L=\sqrt p$. The least length in $L$ is at least one. Start with vectors primitive in $L$.

Each such $z$ lies in a hyperplane $c^\perp$ for a primitive $c\in L^*$ with $0<|c|\ll Y$. Indeed $L^*\cap z^\perp$ has covolume $|z|/\sqrt p$ by primitivity, so apply Minkowski in dimension three. Use the Euclidean dual and set
$$
                         n(c)=dw^2p\, c^tG^{-1}c .
$$
This is the integral determinant of the ternary restriction to $L\cap c^\perp$: choose a basis of $L$ adapted to the primitive functional $c$ and take the last cofactor. The covolume of that section is $\sqrt p |c|$.

## 2. One section

If $n=0$, the section is tangent and the only rational isotropic direction there is the radical. Another direction would give a totally isotropic plane for a form of nonsquare determinant. Rationality here refers to lattice coordinates. Thus at most two primitive vectors occur. For $n\ne0$ let $D_2$ be the gcd of all two-rowed minors of the ternary matrix. Then $D_2\mid dw^2p$ by expanding the bordered determinant and $D_2^2\mid n$ by Smith form. Since $|n|\ll pY^2\ll p^{4/3}$, we have $D_2\ll_{d,w}1$.

By Browning–Heath-Brown Lemma 2.6 the primitive zeros in the ternary coordinates are covered by $p^{o(1)}$ sublattices of index $\gg |n|$, using the divisor bound and bounded $D_2$. In each such lattice use a reduced basis with minima $\mu_i$. If $\mu_3$ exceeds the radius, all relevant points lie in a plane, giving at most four primitive vectors since the conic is nonsingular. Otherwise the coefficient bounds are $O(R/\mu_i)$ and the vectors are primitive also in the smaller lattice. Lemma 2.5 bounds their number by $O(1+R/(\mu_1\mu_2\mu_3)^{1/3})$. Hence the cost for one $c$ with $|c|\asymp C$ and $n\ne0$ is
$$
                      \ll p^{o(1)}\left(1+\frac R{(\sqrt p C |n|)^{1/3}}\right).
                                                                         \tag{2}
$$

## 3. Two translated lattices

For $1\le C\ll p^{1/6}$ and every fixed nonzero integer $n$ we claim
$$
                \#\{c\in L^*:|c|\le 2C,\ n(c)=n\}\ll p^{o(1)} C .    \tag{3}
$$
For $C<1$ replace $C$ on the right by one. Assume $|n|\ll p^{4/3}$. Write $c=(a/\sqrt p,t)$, with $a\in\mathbf Z^3$ reducing into $\ell^\perp$ for the ordinary dot product and $t\in\mathbf Z$. Then
$$
                     n=dw^2(a^t A^{-1}a-p t^2/w).
$$
Modulo $p$ the form $A^{-1}$ on $\ell^\perp$ has rank one with radical $A\ell$. Thus $a$ lies in at most two translates of the lattice reducing onto $A\ell$, even for zero residue of $n$.

After division by $\sqrt p$ that lattice has determinant $\sqrt p$ and least length $\gg_{d,w}1$. Indeed multiplication by $dwA^{-1}$ takes the unscaled lattice into $\Lambda$. In a reduced basis of the scaled lattice the third minimum is $\gg p^{1/6}$. In either translate choose a representative in the ball if possible. The difference coordinates have sizes $O(C),O(C),O(1)$ for $C\ge1$. The unscaled integral basis vectors are polynomially bounded as the lattice contains $p\mathbf Z^3$.

Fix the last coordinate. Among the first two directions and their sum choose one with nonzero $A^{-1}$-value, possible by nondegeneracy in dimension three. Complete that direction to a basis of the plane lattice by one original direction. In unscaled coordinates we solve, with $j,k,t=O(C)$,
$$
       (a_0+jv+kb)^t A^{-1}(a_0+jv+kb)-p t^2/w=n/(dw^2),\qquad
                         v^t A^{-1}v\ne0 .
$$
Complete the square in $j$. For a given $k$ this is a binary norm equation in the translated $j$ and $t$ with right hand side a polynomial in $k$ of degree at most two. Clearing denominators costs polynomial factors only. That polynomial is not identically zero. If the plane has rank two its leading coefficient is nonzero. Otherwise its radical is a line, and a vanishing linear term means $a_0$ is orthogonal to that radical, hence belongs to the plane itself. Completing the square then leaves the nonzero constant from $n$. For at most two exceptional $k$ count $t$ trivially, with at most two $j$ each. For all other $k$ the quadratic norm divisor bound of [the initial count, §2](R2119-two-norm-equations-off-the-real-generator-uniformly-in-the-residual-direction.md) gives $p^{o(1)}$ possibilities uniformly, including the split case. This proves (3).

## 4. Shells near the dual cone

The dual lattice has a fundamental domain of bounded diameter since $L$ has first minimum at least one. Dualize a reduced basis and use the product of minima. Thus there are $O(\sqrt p C^4)$ vectors $|c|\le2C$ for $C\ge1$, and for $0<N\ll p C^2$,
$$
   \#\{|c|\le2C,\ |n(c)|\le N\}\ll
                   \sqrt p\,C^3\left(1+\frac{N}{p C}\right).          \tag{4}
$$
Thicken by that domain, enlarging the range of $c^tG^{-1}c$ to $O(N/p+C)$ in a ball of radius $O(C)$. After a fixed real transformation it is the difference of two squared radial coordinates in two planes. The area element in each plane is constant times the differential of the squared radius after angular integration. The resulting strip in a square of side $O(C^2)$ has area $O(C^2(N/p+C))$. Divide by the dual covolume.

For $0<C<1$ the number in the ball is $O(\sqrt p C)$ whenever it contains a nonzero point. The dual minima are bounded above and have product comparable to $p^{-1/2}$. In the product of $1+O(C/\mu_i^*)$ over those minima, at least one $\mu_i^*\le2C$ occurs. Keep one factor $C$ in the numerator and absorb all other numerator factors into constants. In particular the dyadic summation uses $O(\log p)$ scales.

## 5. Summation and imprimitive vectors

When $C\ge1$ sum $|n|^{-1/3}$ on a shell $|c|\asymp C$ excluding zero values. For $|n|\le pC$ there are $O(\sqrt p C^3)$ terms by (4), each integer repeated at most $p^{o(1)}C$ times by (3). The sum is largest on the smallest absolute integers, giving $\ll p^{1/3+o(1)}C^{7/3}$. For $p C<|n|\ll p C^2$ use (4) dyadically, obtaining $\ll p^{1/6+o(1)}C^{10/3}$. For $C<1$ rearrangement using (3) and the small ball bound gives $\ll p^{1/3+o(1)} C^{2/3}$. Thus by (2), including tangent sections, the primitive total is
$$
     \ll p^{o(1)}\left(\sqrt p\,Y^4+R p^{1/6}Y^2+R Y^3\right).
$$
Since $R=\sqrt p\,Y^3$ and $Y\le p^{1/6}$ the middle term dominates. Dividing by $H=\sqrt p R$ gives $p^{-1/3}Y^2=(H/p^{3/2})^{2/3}$.

For multiples by an integer $r$ use the primitive estimate at $H/r$ while $H/r\ge p$. For smaller scales with $H/r\ge\sqrt p$ use the four-thirds bound, giving $O(p^{-1/3+o(1)}H/r)$. Below $\sqrt p$ no nonzero $y$ occurs. Summing over $r$ proves (1).
