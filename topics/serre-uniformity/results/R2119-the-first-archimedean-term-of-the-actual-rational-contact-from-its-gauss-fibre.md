# The first archimedean term of a rational contact from its Gauss fibre

Let $E/\mathbf Q$ be non-CM with actual exceptional prime $p$ tending to infinity. Write $J=j(E)$ and suppose
$$
              \log |J|_\infty\ge c p
$$
for fixed $c>0$. In particular this applies to **every integral** $J$ by the [all-height bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md). Uniformize $E(\mathbf C)$ by the real nome $Q$ of small absolute value with $j(Q)=J$, and put
$$
     L=p^{-1}\log |Q|^{-1}=p^{-1}(\log|J|_\infty+O(1)).
$$
Thus $L$ is bounded below by a positive constant. It need not tend to infinity.

Use all rational polarizations from the [exact graph of order $2p$](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md), and the [unique rational bitangent](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md) of each associated quartic. Keep the lengths $n=d_{12}$ and $l_i=d_{i3}$ of the [period lattice calculation](R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md), with $l_1<l_2$ after labeling. These are numbers attached to a binary form, also defined when there are no finite poles.

**Theorem (proved).** Outside $O_{c,\epsilon}(p^\epsilon)$ polarizations for every $\epsilon>0$, the bitangent has two distinct contacts $U,V$. Put $D=[U-V]$, and let $f'$ be the homomorphism of [the rational line calculation](R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift.md), equal to $2p$ times the third coordinate on the original product. In a complex uniformization of the indicated twist, the point $S=[2]f'(D)$ has a representative $u$ satisfying
$$
    u\ne1,\qquad
    \log|u-1|=-L\min\{(n+1)/2,l_1,l_2\}+O_c(L+\log p).            \tag{1}
$$
It is nontorsion. The proof sums one elliptic theta function exactly. This avoids expanding in a quantity of size $\exp(-L)$ as if it tended to zero.

## 1. Periods and the characteristic

We use the lattice of §§1–2 of the period lattice calculation over $\mathbf C$. Here are the details of the transfer. On the intermediate cube the integral polarization is $P$ of that calculation and the odd kernel has trivial intersection with $\mu_p^3$ since the graph operator has no eigenline. In the analytic torus $(\mathbf C^\times)^3$ the period lattice is the inverse image of the odd kernel under projection modulo $Q^{\mathbf Z^3}$. The original angular lattice is primitive by that trivial intersection, so is a maximal primitive isotropic summand for the principal polarization. Its dual periods are indexed by the character lattice. On the old periods $Q^d$ the index is $Pd$, by the alternating form on the old cube. Consequently for a character $f$ the period $\pi_f$ satisfies $\pi_f^p=Q^{pP^{-1}f}$. The multiplicative pairing is $\mathcal Q(f,g)=g(\pi_f)$, symmetric by the Riemann relations. Choose symmetric logarithms divided by $2\pi i$ to form the period matrix $\Omega$ in the basis $e_0,e_1,e_3$ there. Integral changes of logarithms are allowed. Thus
$$
 \Im \Omega=\frac L{2\pi}G,\qquad
 G=\begin{pmatrix}
  2&-1&0\\
  -1&1+n+l_1&-l_1\\
  0&-l_1&l_1+l_2
 \end{pmatrix},\qquad \det G=p .
$$
In particular $l_1+l_2$ is odd. Write
$$
           \tau=\Omega_{00},\qquad w=\Omega_{01},\qquad v=\Omega_{03},
           \qquad \Lambda=\mathbf Z+\tau\mathbf Z.
$$
Take real parts bounded by one. We have $\Im\tau=L/\pi$, $\Im w=-\Im\tau/2$, $v$ real. Both $v$ and $2w+\tau$ have exact order $p$ modulo $\mathbf Z$. Indeed use the Tate basis $(\zeta_p,Q^{1/p})$ and the formula there for $\pi_{e_0}$. On $e_3$ and $2e_1+e_0$ it gives respectively $\zeta_p^{y_3/\gamma}$ and $\zeta_p^{2y_1/\gamma}$, with $y_i$ the second entries of the binary vectors $v_i$ and $\gamma\ne0$ the lower left entry of the graph operator. Also
$$
                         2w+\tau+v\notin\mathbf Z.                 \tag{2}
$$
In fact the relevant binary vectors $v_3,2v_1,2v_1+v_3=v_1-v_2$ are nonzero of norms less than $p$ after discarding reduced minima $r<40$, since their norms are at most $9(r+t)$ with $t$ the other reduced diagonal and $r+t\le 2p/r+5r/4$. Modulo $p$ the norm is a unit times the square of the second entry. This proves the assertions. The numbers $p\tau,pw,pv$ all belong to the additive period lattice of $E$.

Write the rational odd theta function in the convention
$$
 \theta(z)=\sum_{a\in\mathbf Z^3+\alpha/2}
       \exp\big(\pi i a^t\Omega a+2\pi i a^t(z+\beta/2)\big)
$$
with binary vectors $\alpha,\beta$. Then
$$
                     \alpha=(1+n,0,1)\pmod 2.                    \tag{3}
$$
Indeed the change of parity under translation by a real half-period $b/2$ is $\alpha^tb$. In the original torus coordinates the corresponding quadratic refinement on angular two-torsion is $b^tPb$, by the orthogonal sum of three copies of the unique odd elliptic refinement in the rational bitangent theorem. In the character basis with matrix of columns $T=(e_0,e_1,e_3)$, the matrix for this refinement is $T^{-1}PT^{-t}=pG^{-1}$. Equivalently $x^tG\alpha=x^tGx\bmod 2$ for all $x$, giving (3) by inspection. No choice of $\beta$ beyond oddness is needed.

For the geometric interpretation we use Riemann's theta theorem and the usual gradient description of theta hyperplanes, with the characteristic convention of [Grushevsky–Salvati Manni, *Gradients of odd theta functions*, §1](https://arxiv.org/abs/math/0310085). Here is the fibre argument. On a nonhyperelliptic genus-three curve every effective divisor $D'$ of degree two has $h^0(D')=1$. The theta divisor is the translated symmetric square and its tangent hyperplane at $D'$ is annihilated by the unique differential vanishing along $D'$. Indeed the differential of the Abel map pairs with restrictions of regular forms to $D'$, using value and first derivative at a double point. The annihilator has dimension one by Riemann–Roch. At the origin the effective theta characteristic $N$ cuts out the canonical divisor $2N$. Thus any other point on the theta divisor with the same projective gradient corresponds to a degree-two subdivisor of $2N$ other than $N$. Its existence forces $N=U+V$ with $U\ne V$ and the other point must be $\pm[U-V]$.

## 2. Three leading terms and the adjacent terms

Let $M=\lceil(\log p)^2\rceil$. We may discard all forms with
$$
 \min\{n,l_1,l_2,|l_1-l_2|,|(n+1)/2-l_1|\}\le M .              \tag{4}
$$
To count them use $X=2n+1$, $Y=2l_1$, $Z=2l_2$, so $XY+YZ+ZX=2p$. A fixed small entry $X$ costs only $p^{o(1)}$ choices by $(X+Y)(X+Z)=2p+X^2$, and likewise for the others. For $Z=Y+e$ use $(2Y+e)(2Y+e+4X)=8p+e^2$. For $X=2Y+e$ use $(3Y+e)(6Y+e+9Z)=18p+e^2$. In each case there are $O(M)$ choices of the small parameter, and the divisor bound applies. The entries are the three numbers $s,r-s,t-s$ up to permutation in the reduced binary notation and determine the form up to bounded multiplicity. This proves the cost asserted in the theorem, including the boundedly many small minima.

Call a quantity controlled above if bounded absolutely by $\exp(C(L+\log p))$ for a constant depending at most on $c$. Call it controlled on both sides if the same holds for its reciprocal. Fixed sums and products preserve upper control, and the factor $e^{-ML}$ absorbs any fixed number of such losses. In estimates below $\mathcal B$ denotes a possibly changing positive upper bound of this kind.

For the elliptic theta function $\vartheta$ of modulus $\tau$ with binary characteristic $\alpha_0,\beta_0$, put
$$
 \begin{aligned}
   A(x)&=\vartheta(x+v/2), & C(x)&=(-1)^{\beta_3}\vartheta(x-v/2),\\
   B(x)&=\vartheta(x+w+v/2), & B_-(x)&=\vartheta(x+w-v/2).
 \end{aligned}
$$
Let $h$ represent the simple zero of $\vartheta$ modulo $\Lambda$, a half-period, with coefficients in $\{0,1/2\}$. Set
$$
                         x_* =h-w-v/2 .
$$
Then $B(x_*)=0$. All of
$$
 A(0),\ B(0),\ B'(x_*),\ A(x_*),\ C(x_*),\ B_-(x_*)
$$
are controlled on both sides. To check nonvanishing use respectively $v\ne0\bmod\Lambda$, (2), simplicity, the imaginary parts of $w,w+v$, and again $v\ne0\bmod\Lambda$. All the arguments relative to the zero are torsion with denominator dividing $2p$ in $\mathbf C/\Lambda$. A nonzero one stays at distance $\gg_c1/p$ from $\Lambda$. The bounds follow from the elliptic theta product. More explicitly, after translation by a half-period to the odd theta and by bounded periods to $|\Im x|\le\Im\tau/2$, the exponential factors and inverses are at most $\exp(O_c(1+L))$. The odd product has a simple sine factor, a nome prefactor of size $\exp(-O(L))$, and factors $1-e^{2\pi i m\tau}$ and $1-e^{2\pi i(m\tau\pm x)}$ for $m\ge1$, with product bounded above and away from zero since $\Im\tau\gg_c1$. This gives the bounds, also for the derivative at zero. Fixed derivatives at points with imaginary parts $O(1+L)$ have upper control by the series or Cauchy estimates.

One more quantity controlled on both sides is
$$
 R(x_*)\quad\text{where}\quad R(x)=\frac{A'(x)}{A(x)}
             -\frac{C'(x)}{C(x)}-2\frac{A'(0)}{A(0)} .            \tag{5}
$$
Indeed $C(x)=-A(-x)$ by oddness. This elliptic function is even with a double zero at zero and just two simple poles at the distinct points $h\pm v/2$, of residues $\pm1$. These account for its whole divisor. As $2x_*\equiv-2w-v\bmod\Lambda$, (2) gives nonvanishing. For the quantitative bound write it as a constant times
$$
 \frac{\vartheta_{\rm odd}(x)^2}
      {\vartheta_{\rm odd}(x-h-v/2)\vartheta_{\rm odd}(x+h+v/2)}.
$$
The divisor agrees since $2h\in\Lambda$, and the displayed quotient is elliptic. Compare residues at one pole and use the same product bounds.

Use additive arguments $(x,z_1,z_3)$ and put $y=e^{2\pi i z_1},\,z=e^{2\pi i z_3}$. Define
$$
 s_0=\exp(\pi i(\Omega_{11}+\Omega_{13}+\beta_1)),\quad
 a=e^{-(n+1)L/2}=|s_0|,\quad b=e^{-l_1L},\quad d=e^{-l_2L},
                   \qquad Y=s_0 y .
$$
Multiply $\theta$ by $z^{1/2}$ and a nonzero constant normalizing its $(0,1/2)$ Fourier coefficient to $A(x)$, using the indices of $z_1,z_3$. Denote the resulting function by $F$. Its expansion near $x_*$ is
$$
 F=z A(x)+C(x)+YzB(x)+Y b_0 B_-(x)+
                       O\big(\mathcal B (d+a^2)\big),
       \qquad b_0=(-1)^{\beta_3}e^{-2\pi i\Omega_{13}},\quad |b_0|=b. \tag{6}
$$
This holds with derivatives through order three for $|x-x_*|\le1$ and $Y,z$ in any annuli with fixed two-sided control as above.

For verification, the term indexed by $i\in\mathbf Z$, $j\in\mathbf Z+1/2$ is a phase times $Y^i z^{j+1/2}\vartheta(x+iw+jv)$ times $\exp(-L R_{ij})$, where
$$
  2R_{ij}=(n+1)i(i-1)
       +l_1((i-j)^2-1/4)+l_2(j^2-1/4).
$$
Here $iw$ denotes the integer $i$ times $w$. The first three exponents zero come from $(0,\pm1/2),(1,1/2)$. The fourth displayed term comes from $(1,-1/2)$. The other terms with $i=0,1$ cost at least $l_2$, while $i\notin\{0,1\}$ costs at least $n+1$. The elliptic factor and derivatives have size at most $\exp(O_c((1+i^2)L))$ by completing the square in the elliptic series. The annulus bounds and derivatives cost at most $\exp(O_c((1+|i|+|j|)(L+\log p)))$ with the annulus constants fixed. After subtracting the stated minimum for each tail, $R_{ij}$ has a lower bound $\gg M(i^2+j^2)$ outside a fixed box, by the nonnegative summands. Summation proves (6).

At the origin in additive coordinates write
$$
      k=\frac{\partial_x F}{z\partial_z F},\qquad
      \ell=\frac{Y\partial_Y F}{z\partial_z F}
                         \quad\text{at }(x,Y,z)=(0,s_0,1).
$$
In this region the exponent in the series has $i^2$ in place of $i(i-1)$. Pairing opposite indices by oddness gives
$$
 k=2A'(0)/A(0)+O(\mathcal B(a+b)),\qquad
 \ell=\frac{2s_0 B(0)}{A(0)}(1+O(\mathcal B(a+b))).              \tag{7}
$$
Indeed $z\partial_z F=A(0)+O(\mathcal B(a+b))$, and the numerator for $\ell$ has no $i=0$ term. The two terms $(1,1/2),(-1,-1/2)$ contribute equally to that numerator. All other terms with $i\ne0$ cost an additional factor at most $a+b$ after removing $a$. The tail estimates are as for (6).

## 3. Solving the Gauss equations

Consider the three equations
$$
      Y F_Y-\ell zF_z=0,\qquad F=0,\qquad F_x-kzF_z=0.              \tag{8}
$$
On $F=0$ these prescribe the projective gradient at the origin, since multiplication by the normalizing function only scales the gradient there and at any other zero. Use as initial system $F_0=zA+C+YzB$, $\ell_0=0$, $k_0=2A'(0)/A(0)$. It has the solution
$$
 x=x_*,\qquad z=z_*=-C(x_*)/A(x_*),\qquad
 Y=Y_*=-A(x_*)R(x_*)/B'(x_*) .
$$
Both new coordinates are controlled on both sides by §2. In variable order $x,z,Y$ the Jacobian of this system at the solution is lower triangular with diagonal
$$
                 Y_*z_*B'(x_*),\qquad A(x_*),\qquad z_*B'(x_*).
$$
Thus the inverse is controlled above. Also $z\partial_z F_0=z_*A(x_*)\ne0$ there.

There is a solution of (8) at distance at most $\mathcal B(a+b)$ from this initial solution. Indeed take a ball about the latter of radius $\min(1,|Y_*|,|z_*|)/4$. On it (6)–(7) give upper control of second derivatives of the system and a change of at most $\mathcal B(a+b)$ in value and first derivatives relative to the initial system. Subtract from the variable vector the inverse initial Jacobian times the new system. The resulting map at the centre has displacement $\le \mathcal B_1(a+b)$ for an upper bound $\mathcal B_1$ of our kind. In the ball of radius $2\mathcal B_1(a+b)$ its derivative has norm $\le\mathcal B(a+b)<1/2$ for large $p$, by (4). This ball is inside the preceding one. Contraction gives the assertion, and $zF_z$ stays nonzero.

Expansion of the **first** equation of (8) now gives
$$
 Y_*z_*B'(x_*)(x-x_*)=
     \frac{2s_0B(0)}{A(0)}z_*A(x_*)-Y_* b_0 B_-(x_*)
                      +O\big(\mathcal B((a+b)^2+d)\big).           \tag{9}
$$
Indeed the other two derivatives of $YzB(x)$ vanish at the centre. The two displayed terms have magnitudes $a$ and $b$ respectively times factors controlled on both sides. By (4) the lesser of $a,b$ is at most $e^{-ML}$ times the greater, and $d\le b e^{-ML}$. The error and the smaller term together are therefore less than half the larger term for large $p$. In particular
$$
        0<|x-x_*|,\qquad \log|x-x_*|
                   =-L\min\{(n+1)/2,l_1\}+O_c(L+\log p).          \tag{10}
$$

In these coordinates the homomorphism $f'$ is $p$ times the additive $e_0$ coordinate $x$ into the elliptic torus of $E$, up to sign. This follows on the intermediate cube, and $p\tau,pw,pv$ are elliptic periods as observed above. Since $2h\in\Lambda$, $2px_*$ is also an elliptic period. Thus $[2]f'$ of the solution is represented by
$$
                         u=\exp(4\pi i p(x-x_*))
$$
up to inversion. It is nonidentity since $0<p|x-x_*|=o(1)$ and the elliptic nome has absolute value tending to zero. In particular the solution is different from the origin. By §1 it is the contact difference in one order and the line is ordinary. Equations (9)–(10) prove (1).

Finally this nonzero image is a rational point on the twist by the product of the Torelli, contact permutation and Cartan characters, as in the rational line calculation. No twist has nonzero rational torsion for these sufficiently large exceptional pairs, since that would give a rational prime-order isogeny, excluded by Lemos as used in [the integral rank argument](R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count.md). This proves the theorem.
