# R1313. Recovery of the first-shell class polynomial from a single fixed Picard–Fuchs series

Use $Y=j$ and the original algebraic CM frame, not a new algebraic model of the Heegner points. Let $d=p+1$, $N=d/3$ and $H(Y)=H_{-3p^2}(Y)=Y^N-pU(Y)$ as in R1312. Put
$$
 a(Y)=A(t),\quad Y=6912t^3/(27+4t^3),\qquad
 a(0)=1,\qquad c_m=[Y^m]\frac1{a(Y)} .
$$
The fixed rational Picard–Fuchs solution $A(t)$ only has powers of $t^3$. Thus all $c_m$ are rational and are independent of $p$. The recurrence for $A(t)$, its finite inverse Taylor series and substitution $t^3=27Y/(6912-4Y)$ compute this sequence. Below, $U_i=[Y^i]U$ for $0\le i<N$.

For every integer $h\ge1$ define
$$
 M^{(h)}_{ji}=p^h c_{hN+j-i},\qquad b_j^{(h)}=p^{h-1}c_{(h-1)N+j},
 \qquad 0\le i,j<N.
$$
This is an integral Toeplitz matrix and an integral column at $p$. The matrix is invertible over $\mathbf Z_p$. With
$$
                   s(h)=h-\left\lfloor\frac{(h+1)N-1}{Np}\right\rfloor ,
$$
the actual first-shell polynomial is given by
$$
          (U_0,\ldots,U_{N-1})^{\mathsf t}
           \equiv (M^{(h)})^{-1} b^{(h)}\pmod {p^{\,s(h)}} .            \tag{1}
$$
In particular each prescribed precision is reached using finitely many coefficients of the same rational series. For the third digit of the original Heegner derivative only $h=2$ is needed, so the last index used is $3N-1=p$.

## The fixed period and the complete denominator bound

The first-shell zeros of $a(Y)$ are precisely the simple roots of $H(Y)$, with the original $d$ fine roots grouped in threes. This uses the canonical and opposite CM eigenlines of the Gross–Hopkins period, the first-shell simple zeros of $A$ with $B/t$ a unit, and the quasi-canonical valuations as in R1304 and R1312. On the disk $v_p(Y)>1/(Np)$ no further eigenline preimage occurs beyond the canonical center and first shell. The constant at the canonical center is $a(0)=1$. Hence
$$                         E(Y)=a(Y)\frac{H(0)}{H(Y)}
$$
has $E(0)=1$ and is a zero-free analytic unit on this disk. The norm of $E$ and its inverse on any smaller closed disk containing zero is one. Letting the radius tend to $p^{-1/(Np)}$ shows
$$ v_p\bigl([Y^m]E^{-1}\bigr)\ge-\left\lfloor\frac{m}{Np}\right\rfloor .
 \tag{2}
$$
Here and below integer rounding holds over the unramified coefficient field. The proof only requires the disk before the second shell, even if one of the periods has further continuation.

Write $U_*=U(0)$, a $p$-adic unit because $H$ is Eisenstein. Expanding a unit with constant one gives a formal identity
$$
 \frac1{a(Y)}=E(Y)^{-1}
 \sum_{k\ge0}\frac{Y^{kN}}{(pU_*)^k}
                     \left(\frac{U(Y)}{U_*}\right)^{-k-1}.            \tag{3}
$$
The last factor in each summand is integral. In the coefficient of $Y^m$ one has $0\le k\le\lfloor m/N\rfloor$. Its valuation is at least $-k-\lfloor(m-kN)/(Np)\rfloor$, in particular at least $-\lfloor m/N\rfloor$. When $m=hN$ and $k<h$, the bound is $-k-\lfloor(h-k)/p\rfloor>-h$. The single summand with $k=h$ has constant units on either side and contributes $(pU_*)^{-h}$. Therefore
$$           p^h c_{hN}\equiv U_*^{-h}\pmod p.                       \tag{4}
$$
All entries in (1) are now integral. If $i>j$, then $hN+j-i<hN$ and the matrix entry is a multiple of $p$. Equation (4) supplies a unit on the entire diagonal. This proves invertibility for arbitrary $h$, including $p\mid h$.

The exact coefficient identity
$$
 c_{m-N}-p\sum_{i=0}^{N-1} U_i c_{m-i}
          =H(0)[Y^m]E(Y)^{-1}
$$
holds for $m\ge N$ by the definition of $E$. Taking $m=hN+j$ and multiplying by $p^{h-1}$ gives (1) from (2), since $v_p H(0)=1$. This proves the recovery with growing precision $s(h)$, without determining an unknown complex period or a moving Galois conjugate of a class root.

At $h=2$ a truncated division also suffices. Put $B(x)=\sum_{j<N}p c_{N+j}x^j$ and $A_2(x)=\sum_{j<N}p^2c_{2N+j}x^j$. They have integral coefficients and $A_2(0)$ is a unit. The lower triangular part in (1) gives $A_2U\bmod x^N$, while the entries strictly above the diagonal read $p$ times the coefficients in degrees $N+j$ of $BU$. Thus modulo $p^2$,
$$
       A_2U+p\sum_{j<N}[x^{N+j}](BU)x^j
           \equiv B\pmod{x^N}.
$$
The occurrence of $U$ inside the term multiplied by $p$ can be replaced by $B/A_2\bmod(p,x^N)$. The carry across degree $N$ is part of the formula.

## The two fixed period series and the original point map

Let $\Xi(Y)=\tau(t)^3$ as in R1312, let $\xi=\Xi'(0)\ne0$ and put $G_{\rm fix}(Y)=\Xi(Y)/(\xi Y)$. This is one further fixed rational series. Its required coefficients have $p$-integral reduction through degree $N-1$: this follows either from the first Picard–Fuchs exceptional denominators or the unit identity proved below. With $V$ as in R1312 one has
$$
           p\bigl(V(Y)-V(0)\bigr)
             \equiv G_{\rm fix}(Y)\bigl(U(Y)/U_*\bigr)^3-1
                                   \pmod {p^2,Y^N}.                   \tag{5}
$$
For its proof recall $D=\Xi H^3/Y$ and the Weierstrass division $D/D(0)=R+H^3Q_1$ in R1312. The coefficients of $Q_1$ through degree $N-1$ are integral by the larger-disk bound, so $H^3 Q_1\in p^3$ through that degree. Also $R(0)\equiv1\bmod p^3$ and $R/R(0)=P/P(0)$ for the Hermite polynomial explicitly calculated there. Since $H/H(0)\equiv U/U_*\pmod{Y^N}$, the left-hand quantity $D/D(0)$ agrees through that degree with $G_{\rm fix}(U/U_*)^3$. The formula for $P$, before or after taking the logarithm, is $P/P(0)\equiv1+p(V-V(0))\pmod{p^2,Y^N}$. These are full polynomial congruences at all the used indices. They prove (5). For example at the lower precision $U/U_*$ is exactly the truncation of $G_{\rm fix}^{-1/3}$ modulo $(p,Y^N)$, with constant term one.

In (1) of R1312, compute $U\bmod p^2$ by (1) above with $h=2$ and use (5) before division by $p$ to compute $V-V(0)\bmod(p,Y^N)$. The only other nonconstant series needed is $\ell(Y)$, the actual cubic trace of the fixed old numerator map, through degree $2N$. This evaluates the whole third digit with two fixed rational period series and one fixed algebraic map to the elliptic curve. The elliptic logarithm of that map is the series $\ell$; it is its derivative, not necessarily $\ell$ itself, which is algebraic. The method needs neither the class polynomial as input nor the classical modular polynomial as input.

There is also a shorter independent identification of the same output. The original whole-disk equality at the single positive weight $d$ gives $h_{B,d}=F(b^d-1)h_{E,d}$. Its positive canonical coefficients use the same algebraic horizontal scaling as $a,\Xi$. By integrality of $F$, $F(0)=0$, and the first-shell reference residue of R1304,
$$
        \frac{C_p}{p^2}\equiv
        -\,\frac{h_{B,p+1}}{p\,\lambda_p}\pmod p,\qquad
              \lambda_p=p[t^{p+1}]A(t)\bmod p\ne0 .                  \tag{6}
$$
Indeed $(b^d-1)/p\equiv d\log_p(b)/p\bmod p$ and $h_{E,d}\equiv\lambda_p\alpha_{\rm old}\log_A(P_0)/p\bmod p$. This argument multiplies the actual quantities and is valid even if the reference residue vanishes. In particular the complete finite class-polynomial functional of R1312 and (1), (5) give a second arithmetic computation of the original fixed coefficient on the right of (6). Neither computation presently proves the required infinite set of nonzero residues. The finite-depth criterion is sufficient, while $F'(0)\ne0$ can also hold at larger depths.
