# Counting the two norms up to the four-thirds scale by primitive directions on isotropic slices

**Proved.** Let $p$ be a large prime, $d,w$ positive integers, $p\nmid dw$, and $\mathcal L$ any projective direction over $\mathbf F_p$. For $H\ge\sqrt p$ count integral solutions of
$$
 w(x^2+py^2)=u^2+dv^2,\qquad x^2+py^2\le H^2,\qquad
                y\ne0,\quad (u,v)\bmod p\in\mathcal L
$$
including zero residues. If $d,w,H\le p^A$ for fixed $A$, the count satisfies
$$
 N(H)\ll_{A,\epsilon}p^\epsilon
  \left(\frac{\sqrt w H}{\sqrt p}+\frac{wH^2}{p^{4/3}}
                           +\frac{dwH^2}{p^{3/2}}\right).            \tag{1}
$$
For fixed $d,w$ the central dyadic cost $N(H)/H$ saves a power up to $p^{4/3-\epsilon_0}$ for each fixed $\epsilon_0>0$. The improvement over [the earlier bound](R2119-two-norm-equations-off-the-real-generator-uniformly-in-the-residual-direction.md) comes from slicing along a shortest vector even when its ternary value is zero. The coefficient $w$ allows moving ideal classes.

## 1. The lattice and nonzero shortest values

Modulo $p$, triples $(u,v,x)$ lie on at most two lines given by $\mathcal L$ and $u^2+dv^2=wx^2$. If only the zero triple occurs take any isotropic line, which exists since $u^2$ and $w-dv^2$ each run through $(p+1)/2$ values. The inverse image $\Lambda$ of a line has determinant $p^2$, and $Q=(u^2+dv^2-wx^2)/p$ is integer-valued on it. Write $\lambda_i$ for successive minima in increasing order, and choose a reduced basis starting with a shortest vector $z$ as in §1 of the earlier proof. Then $\prod\lambda_i\asymp p^2$, $\lambda_1\lambda_2\gg p$ by cross-product divisibility, $\lambda_2\gg\sqrt p$ and $\lambda_1\ll p^{2/3}$. At $H'=\sqrt w H$ the slice count parallel to $z$ is
$$
   \ll (1+H'/\lambda_2)(1+H'/\lambda_3)
             \ll 1+H'/\sqrt p+(H')^2\lambda_1/p^2.                  \tag{2}
$$
If $Q(z)\ne0$, apply §2 there to the square-valued polynomial $wQ=(wy)^2$. Each slice off the line through zero gives at most $p^{o(1)}$ solutions by the quadratic norm divisor estimate. The coefficients are polynomial in $p$ for this fixed $A$, and the repeated-root obstruction applies since the four-dimensional determinant has nonsquare class $dp$. On the line through zero count $y\ne0$ directly at cost $O(H/\sqrt p)$. This proves (1) here.

## 2. Projecting from a zero

Suppose $z=(u_0,v_0,L)$ with $u_0^2+d v_0^2=wL^2$, choosing $L>0$. This vector is primitive in $\mathbf Z^3$ because it has length less than $p$ and division by any common factor prime to $p$ preserves the lattice. On $\Lambda$ put
$$
 s=(u_0u+d v_0v-wLx)/p,\qquad t=(u_0v-v_0u)/p .
$$
Both are integers since $z$ spans the residue line. The kernel is $\mathbf Zz$. Denote the image lattice by $\mathcal P$. In a fixed row $s$ the spacing of $t$ is at least $L/d$, since
$$
          u_0t\equiv-v_0s,\qquad d v_0t\equiv u_0s\pmod L
$$
and $\gcd(u_0,dv_0,L)\mid d$. Further, a vector primitive **in $\mathcal P$** has no prime outside $pdwL$ dividing both entries. Indeed the numerator matrix has signed minors $wLz$ up to overall sign. Locally away from $pwL$ it is surjective on the full lattice, and division by $p$ is invertible.

For a solution the norm identity and Cauchy–Schwarz give
$$
  w^2 L^2 y^2=2wLxs+p(s^2+dt^2),\qquad |s|,|t|\ll B:=wLH/p.           \tag{3}
$$
In particular $s=0$ is impossible as $dp$ is nonsquare and $y\ne0$.

## 3. Count all multiples of a primitive direction together

Write a nonzero projected pair uniquely as $m(s,t)$ with $m\ge1$ and $(s,t)$ primitive in $\mathcal P$, retaining both signs. From now on $s,t$ denote this primitive pair. Let $M_{s,t}$ be the largest multiplier having any lift in the triple box, omitting directions without lifts. Then
$$
      \sum M_{s,t}\ll 1+H'/\sqrt p+(H')^2\lambda_1/p^2.              \tag{4}
$$
Indeed, identify $\mathcal P$ with $\mathbf Z^2$ by the last two coefficients of the reduced basis. The bounding rectangle has coordinate sizes $O(H'/\lambda_i)$ for $i=2,3$. Whenever it contains the largest admitted multiple, it contains all smaller multiples. Now apply (2).

Write $Y=H/\sqrt p$, $|s|=s_0s_1$, $m=m_0m_1$, separating parts supported on primes of $pdwL$ (subscript zero) from coprime parts. The number of possibilities for either $s_0$ or $m_0$ is $p^{o(1)}$: for every fixed $\xi>0$ the Rankin product $\prod_{\ell\mid pdwL}(1-\ell^{-\xi})^{-1}$ is $p^{o(1)}$ by $\omega(pdwL)=O_A(\log p/\log\log p)$, and all variables have polynomial bounds.

Substituting $ms,mt$ into (3) shows $m_1\mid y^2$. Write $m_1=ab^2$ with $a$ squarefree, and $y=ab r_0$. After division by $m_1$ one has
$$
           a(w^2L^2r_0^2-p d m_0^2 b^2t^2)\equiv0\bmod s_1 .
$$
Here $t$ is a unit modulo $s_1$. At most $2^{O(\omega(s_1))}\gcd(s_1,ab)$ residue classes of $r_0$ occur. Divide the modulus by $\gcd(a,s_1)$. At each remaining prime power $\ell^j$ the square is a unit times $b^2$, giving at most $4\gcd(\ell^j,b)$ roots by extracting $\ell^{v_\ell(b)}$ if $2v_\ell(b)<j$ and counting roots of zero otherwise. Lifting gives the stated bound. Now $|r_0|\le Y/(ab)$, and $y$ determines $x$ by (3), hence also $u,v$. This costs
$$
           \ll p^{o(1)}\gcd(s_1,ab)(1+Y/(ab s_1)).
$$
Summed over all multipliers for this primitive direction the cost is
$$
                       \ll p^{o(1)}(M_{s,t}+Y/s_1).                 \tag{5}
$$
Indeed allow $ab\le M_{s,t}$ instead of $ab^2\le M_{s,t}$ and group by $j=ab$ with multiplicity at most $\tau(j)$. Use $\gcd(s_1,j)\le\sum_{r\mid s_1,\ r\mid j}r$ and the ordinary and harmonic counts over multiples of $r$. The $m_0$ choices were already bounded.

The first term of (5) sums by (4). For the second, each $s$ has $O(1+dB/L)$ possibilities for $t$ by §2. The sum of $1/s_1$ over $0<|s|\ll B$ is $p^{o(1)}$ by the $s_0$ bound and a harmonic sum. Thus this term costs $O(p^{o(1)}Y(1+dwH/p))$. Combining these proves (1), retaining even the sharper middle term $wH^2\lambda_1/p^2$ on each lattice.
