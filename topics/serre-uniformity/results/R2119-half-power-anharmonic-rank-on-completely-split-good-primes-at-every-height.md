# Half-power rank with specified specializations on completely split good primes

Let $U_r,t,t',A,B,g,b,g_r$ be as in [the anharmonic test](R2119-an-anharmonic-test-for-complete-splitting-and-its-first-term-at-all-poles.md), for $p$ an actual exceptional prime of a non-CM elliptic curve $E/\mathbf Q$. Write $K$ for the Cartan sign field, $F=K\mathbf Q(E[2])$, $H=h(j(E))$, $H_\infty=\log^+|j(E)|$.

**Theorem (proved).** At every height and for every sufficiently large $p$, outside at most a bounded number of profiles the $U_r$ are defined and nonzero. In any subfamily of size $M\ge p^\nu$ with $\nu>0$ fixed, the matrix of valuations of the defined $U_r$ at primes $q>7$, $q\nmid fp$ splitting completely in $F$, good for a single quadratic twist of $E$, has rational rank
$$
                                  \ge M p^{-o(1)} .
$$
Use one prime of $K$ per rational prime. Thus there is a matching of size $p^{1/2-o(1)}$ on the full family. At each matched prime, either the triple of individual ratios or the triple of their inverses has a projective ratio of differences in the reduced orbit of $3$ or $4$. The result neither assumes nor asserts a theta-null at the matched primes.

## 1. Three simultaneous expansions

Suppose $H_\infty\ge c_0 p$ with $c_0>0$ fixed. Use the common archimedean convention of [the all-height rank proof, §§1–2](R2119-half-power-rank-in-the-actual-cartan-field-at-every-height-and-every-prime.md), with $T$ real, $|T|\le t_0<1$, $L=-\log|T|$ and $Z=Z_r=\zeta_p^{1/(2f\gamma)}$. Write $F_1,F_2,F_3$ for the three summands of its formula (2), **each including** the multiplier $32$, in the order $(0,0),(0,1),(1,0)$. That proof before multiplication gives
$$
              R_i=1+T^b F_i(T,Z)+O_{c_0}(|T|^{2b}).                \tag{1}
$$
The functions are holomorphic in $Z$ on a fixed annulus about the unit circle and continuous up to $T=0$, using the fixed fractional powers separately for either sign. Put $s=g_r$ and define
$$
     a=T^{-s/2}(F_1-F_2),\qquad y=F_1-F_3,\qquad c=F_3-F_2 .
$$
The first function also extends to $T=0$. Indeed for the integral $k$ sums, terms with $k$ odd have relative exponent at least $s/2$ after removal of $b$, and those with $k$ even occur in the difference multiplied by a difference of reciprocal vertical denominators of order at least $f/2$. The least odd term is the one with $z=z_o$ in the anharmonic test. Consequently $a(0,Z)=64(Z^{2z_o}-Z^{-2z_o})$. For every nonzero $T$ the coefficient of this frequency remains nonzero since it is
$$
                      32(A_{0,0}^{-1}+A_{0,1}^{-1})
$$
in the notation of the all-height rank proof. No opposite representative occurs since $f\nmid2\mu$, and $A_{0,0}+A_{0,1}=2\sum_{k\ {\rm even}}T^{fk^2/2}$ never vanishes by the Jacobi triple product. Meanwhile the frequency $f-2\mu$ of $F_3$ is odd with nonzero coefficient at all parameters, whereas both other functions have only even frequencies. Thus $a,y,c$ are individually nonzero as functions of $Z$ on each fibre. Moreover for $T\ne0$ the meromorphic function $T^{s/2}a/y$ is nonconstant by parity of frequencies.

## 2. An identity without small difference denominators

Define the binary forms
$$
  N(X,Y)=256(X^2-XY+Y^2)^3,\quad D(X,Y)=X^2Y^2(X-Y)^2,\quad
                       P_d=N-dD .
$$
The expression
$$
 \mathcal H(X,Y,V)=
 \frac{N(X,Y)D(VX,Y)-D(X,Y)N(VX,Y)}{X^2(V-1)}
$$
is a polynomial and $\mathcal H(0,Y,1)=512Y^{10}$. Set
$$
 a_*=(R_1-R_2)/T^{b+s/2},\quad Y=(R_1-R_3)/T^b,\quad
 c_*=(R_3-R_2)/T^b,\quad X=T^{s/2}a_*,\quad V=R_3/R_2.
$$
Then $t=X/Y$, $t'=VX/Y$, and exact subtraction gives
$$
 U_r-1=(A-B)T^{b+s}
       \frac{a_*^2 c_*\mathcal H(X,Y,V)}
                {R_2 P_B(X,Y)P_A(VX,Y)}.                             \tag{2}
$$

Replace $(a_*,Y,c_*,V)$ by $(a,y,c,1)$ in every factor, so $X$ becomes $x=T^{s/2}a$. On every fibre the product
$$
                      a y c\,\mathcal H(x,y,1)P_A(x,y)P_B(x,y)
$$
is a nonzero holomorphic function of $Z$. This follows at zero from the value of $\mathcal H(0,y,1)$ and $P_d(0,y)=256y^6$. Away from zero it follows from nonconstancy of $x/y$, since each of the last three factors is a nonzero binary form on that ratio. All factors are uniformly bounded above on a closed annulus about the circle.

The compact-annulus argument of §2 of the all-height rank proof applied to this product bounds its absolute value below by $p^{-C}$ outside $1/p$ disks about $O_{c_0}(1)$ points, with $C$ depending only on $c_0$. There are only finitely many $f,\mu$ and signs, and the $Z_r$ have spacing $\gg1/p$, so the cost is $O_{c_0}(1)$ profiles. Each individual factor then has a polynomial lower bound. By (1) replacing these limiting inputs by the actual ones costs $O_{c_0}(|T|^{b-s/2})$ in all factors, including both evaluations of each $P_d$. This is smaller than any negative power of $p$ since $b\asymp\sqrt p$ and $s$ is bounded. Thus all ratios are defined, with distinct $R_i$, and (2) gives
$$
                          \log|U_r-1|=-(b+s)L+O_{c_0}(\log p).     \tag{3}
$$

## 3. Rank

Use $H\gg p$ from [the unconditional height bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md). If $H_\infty\ge H/2$ apply (3), and otherwise use (1) of the anharmonic test at all true poles. The integer $b+s$ has bounded multiplicity since it determines $r$ for fixed $f,\mu$. Keep one per depth and the largest residue class of depths modulo $G=\lceil(\log p)^2\rceil$, obtaining $m\gg M/G$ values. For small absolute $c_1>0$ put $B_*=\lfloor \exp(c_1GH/p)\rfloor$. Products with exponents $0,\ldots,B_*-1$ are distinct modulo torsion. In the archimedean case (3) separates the small logarithms by factors at least $B_*^3$ and bounds the first by $B_*^{-3}$, so a first active term dominates and no nonidentity quadratic root of unity can occur. In the other case the first active integer coefficient in a relation would be divisible at every pole by $q^{G(-v_q(j(E)))/p}$ by the local logarithm. The product of these powers exceeds $B_*$, which is impossible.

The $U_r$ have height $O(H)$. Packing the logarithmic vectors as in §3 of the all-height rank proof gives $B_*^m\le(1+C m B_* H)^\rho$ for multiplicative rank $\rho$, whence $\rho\ge(1-o(1))m$. In the imaginary quadratic field valuations detect this rank. Only boundedly many rows need to be removed by the anharmonic test, and every remaining row has the asserted splitting and reduction properties. A nonzero determinant term yields the matching.
