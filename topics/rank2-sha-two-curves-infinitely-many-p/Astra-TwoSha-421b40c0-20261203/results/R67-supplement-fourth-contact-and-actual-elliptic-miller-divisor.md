**已证明（中间结论）。**

# R67 supplement. Exact fourth-order contact and an elliptic Miller function for the first quotient divisor

In R67 write $s=1,\ell$, $b=1,3$. The two true weight-two primitives $J_s$ on each chart have **exact** order four. For the torsion row $s=\ell$ this supplies an algebraic function on its actual elliptic target with a divisor read by the first marked quotient fiber.

## The remaining fixed central values

The finite vector and the archimedean raise in the proof of R67 give a nonzero local and archimedean factor multiplying $L_{bs}(4)L_{5b}(3)$ in the squared period for $j_{s,4}$. R25 proves $\kappa_{\theta,4}\ne0$; the same-vector Waldspurger product in R23 thus gives $L_b(4)L_{b\ell}(4)\ne0$. It remains to check the two adjacent values $L_n(3)=L_I(\bar\psi_n^7,4)$ for $n=5,15$. They are strictly positive. We give a small exact rational certificate, independently of the eventual weight nonvanishing theorem.

The Euler series of the weight-eight eigenform is $\sum a_k k^{-s}$. At odd $k$ coprime to $2n$, sum $(n/k)\operatorname{Re}(u+iv)^7$ over all Gaussian primary generators $u+iv$ of norm $k$, so $v$ is even and $u+v\equiv1\bmod4$. This follows from the primary Gaussian character of $E_1$ and the norm twist $\chi_n$; conjugating the infinity convention leaves this real sum unchanged. If $k$ has no such primary ideal generator or is not coprime to the conductor the term is zero. In these two cases every rational prime dividing $2n$ is entirely omitted in the primitive Hecke Euler product: $2$ ramifies, and a split odd rational divisor of $n$ divides both character conductors. The weight-eight conductor is $32n^2$ because the seventh power preserves the conductor of the original finite character of order dividing four on units. The sign is $+1$, the adjacent sign proved in R67 §1.

At $x=2\pi/\sqrt{32n^2}$, splitting the completed Mellin integral at $1/\sqrt{32n^2}$ and applying its functional equation gives
$$
   L_n(3)=2\sum_{k\ge1}\frac{a_k}{k^4}
           e^{-kx}P(kx),\qquad P(z)=1+z+z^2/2+z^3/6.
$$
The polynomial is the integer-weight incomplete gamma factor $\Gamma(4,z)/6$. Since $|a_k|\le \tau(k)k^{7/2}$ and $\tau(k)\le2\sqrt{k}$, the absolute error after $K$ terms is bounded by $4\sum_{k>K}q_+^k(1+kx_+)^3$, where $x_-<x<x_+$, $q_-<e^{-x}<q_+$. For $k=K+1+j$, $1+kx_+\le (1+(K+1)x_+)(1+1/(K+1))^j$. The exact rational geometric bound used below follows. The bounds on $x$ use $333/106<\pi<22/7$ and $140/99<\sqrt2<99/70$. The alternating exponential series on this interval bounds the two $q$'s. The check proves
$$
                23/10<L_5(3)<12/5,\qquad
                    1/6<L_{15}(3)<1/4 .
$$
The standard-library computation contains only exact integer and rational operations.

~~~python
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt

def jacobi(a, b):
    a %= b
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if b % 8 in (3, 5):
                sign = -sign
        if a % 4 == b % 4 == 3:
            sign = -sign
        a, b = b % a, a
    return sign if b == 1 else 0

def a_coeffs(n, kmax):
    a = [0] * (kmax + 1)
    t = isqrt(kmax)
    for u in range(-t, t+1):
        for v in range(-t, t+1):
            k = u*u + v*v
            if not 1 <= k <= kmax or gcd(k, 2*n) != 1:
                continue
            if v % 2 or (u+v) % 4 != 1:
                continue
            re = sum((-1)**(j//2) * comb(7,j) * u**(7-j) * v**j
                     for j in (0,2,4,6))
            a[k] += jacobi(n,k) * re
    return a

def exptrunc(x, r):
    return sum((-x)**j / factorial(j) for j in range(r+1))

def poly(v):
    return 1 + v + v*v/2 + v**3/6

for n, lo_test, hi_test in [(5, F(23,10), F(12,5)),
                            (15, F(1,6), F(1,4))]:
    K = 400
    lo_x = F(333,106) / (2*n*F(99,70))
    hi_x = F(22,7) / (2*n*F(140,99))
    scale = 100000
    lo_q = F((scale*exptrunc(hi_x,7)) // 1, scale)
    hi_q = F(-((-scale*exptrunc(lo_x,8)) // 1), scale)
    a = a_coeffs(n, K)
    lo = hi = F(0)
    for k in range(1,K+1):
        if not a[k]:
            continue
        c = F(2*a[k],k**4)
        m, M = lo_q**k*poly(k*lo_x), hi_q**k*poly(k*hi_x)
        if c < 0:
            m, M = M, m
        lo += c*m
        hi += c*M
    ratio = hi_q*(1+F(1,K+1))**3
    assert ratio < 1
    tail = 4*hi_q**(K+1)*(1+hi_x*(K+1))**3/(1-ratio)
    assert lo-tail > lo_test and hi+tail < hi_test
~~~

R67's finite-vector action of $\beta=1+i$ gives $J_s(iX)=J_s(X)$: its entire dyadic torus type and all other unit types multiply to one for this principal element because $\xi_{s,0,\infty}=1$. Its determinant-normalized weight-two archimedean action is pullback of the differential; integration fixes the constant at $i$. Together with $j_{s,4}\ne0$ just proved this gives exact order four at the actual mark. In particular the fixed fourth jet is a unit at all sufficiently large primes.

## A principal divisor on the original elliptic target

Take the torsion numerator $s=\ell$, and the honest map $P=d_0(f_{\ell,1}+[i]f_{\ell,2}-f_{\ell,1}(O)-[i]f_{\ell,2}(O))$ as in the divided-norm supplement. Enlarge $d_0$ once to clear its denominators, the torsion images of the cusps of its fixed modular map, and the torsion image of this center. Thus the full $p$-isogeny sum of the based $P$ is zero in $A_\ell$, since $T_p$ kills its differential at inert $p$ and the constant unbased map is torsion at a cusp (R67 companion). All enlargements are fixed independently of $p$. Work at any sufficiently large inert $p$, with $M=p+1$.

In an integral formal uniformizer $w$ of the target, write $w(P(t))=c t^4(1+O(t))$. Here $c$ is a unit and the entire series is integral, since $P$ is algebraic and the marked chart is smooth. The coordinate $v=t(w(P(t))/(c t^4))^{1/4}$ is integral with integral inverse by formal Hensel and unit tangent. It is an analytic isometry on the full open residue disk, and $w(P(t))=c v^4$ there. The true order-four Gaussian angular action sends $v$ to $iv$ for its generator of tangent $i$: the fourth power is unchanged by invariance of $J_\ell$. This invariance is an equality of maps into the formal group near the center by its characteristic-zero formal logarithm and thereafter on the disk by analytic continuation. Therefore the $M$ first nodes $t_C$ have exactly $M/4$ distinct elliptic images $Q_i=P(t_C)$, each repeated exactly four times; distinct fourth roots in the $v$-coordinate are precisely one such orbit. They are nonzero since $t_C\ne0$. By the full outgoing trace, $4\sum_i Q_i=0$. Multiplication by four is injective on the formal group over this disk for odd $p$, so $\sum_i Q_i=0$. All $Q_i$ are algebraic CM-isogeny images on the fixed elliptic curve.

The elliptic divisor criterion now gives an algebraic Miller function $g_p$ on $A_\ell$, over a finite field of definition of the points in characteristic zero, with
$$
               (g_p)=\sum_{i=1}^{M/4}[Q_i]-(M/4)[0].
$$
Its multiplicative normalization is irrelevant. Define a rational function on the fixed fine source, with the same algebraic data, by
$$
                         H_p(t)=t^{M(M-1)}\,g_p(P(t))^M .
$$
On the disk before the first even shell, it has pole order $M$ at $O$, zero order $M$ at each of the actual first nodes, and no other zeros or poles. Indeed on the residue disk the fiber of $P$ over each $Q_i$ consists of precisely the four specified preimages, where it is unramified; above zero it is ramified of order four at the center. The Gaussian period expression $\Phi=pX^{-M}$ has exactly the same divisor there by R24/R27. Thus after fixing the leading constant, $\Phi/H_p$ is an analytic unit equal to one at the center on the entire pre-even disk. For $V=P_MJ_\ell$, both $Vd\log H_p$ and $Vd\log(\Phi/H_p)$ are regular on the first disk (indeed $V$ vanishes at the center and all first nodes). The actual secondary value at a chosen first node therefore satisfies the exact split
$$
 K_{*,\ell}=\int_0^{t_C} V\,d\log H_p
                 +\int_0^{t_C} V\,d\log(\Phi/H_p).
$$
These are analytic based primitives on the disk; averaging this equality over the marked nodes is also valid. It does not replace $V=P_MJ_\ell$ in either term by a single unaveraged elliptic logarithm. The true algebraic Miller divisor has been realized on the elliptic target itself. A contribution from the analytic unit remains, and no nonzero assertion for $K_{*,\ell}$ at infinitely many primes follows from the divisor equality.