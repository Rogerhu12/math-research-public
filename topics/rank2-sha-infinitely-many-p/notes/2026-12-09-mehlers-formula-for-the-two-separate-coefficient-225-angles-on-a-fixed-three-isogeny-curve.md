# Mehler's formula for the two separate coefficient-225 angles on a fixed three-isogeny curve

Let $S=\sigma^{90}P_{225}(x^3)$ on $E_1:y^2=x^3+1$ be the [degree-fourteen input in its normalized frame](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). Write $u_n=S^{(n)}(0)$ in its fixed Néron coordinate $z$. In particular $u_6=35\cdot6!$ and $u_n=0$ unless $6\mid n$. We construct a fixed algebraic series $F_2(t)\in t^6\mathbf Q[[t^3]]$ with leading coefficient one. Put
$$
\begin{aligned}
 v&=-4t^3/27,\quad W=(1-v)^{-1},\\
 A(t)&={}_2F_1(1/12,7/12;2/3;v),\\
 B(t)&={}_2F_1(5/12,11/12;4/3;v),\qquad Z=tB/A.
\end{aligned}
$$
With $t$ reexpanded in $Z$ one has, for every $n\ge0$,
$$
       u_n^2=35^2\,6!\,(-540)^{n-6}n!\,[Z^n]\big(A(t)F_2(t)\big).
                                                                      \tag{1}
$$
Both derivatives on the left have order $n$. Thus for $r=p+1$ at a sufficiently large inert prime and every integer $a\ge1$, the interpolation in the degree-fourteen result satisfies
$$
 M_p(a)^2=\frac{35^2\,6!}{540^6}
 \frac{p^{2a}(a!)^2\,540^{ar}}{b_{90}^{2a}(ar)!}
              [Z^{ar}]\big(A(t)F_2(t)\big).                           \tag{2}
$$
In the algebraic coordinate $t$ the function $A F_2$ is an algebraic multiple of one period of a fixed rank-two Picard–Fuchs system. The coordinate $Z$ is the indicated quotient of its two solutions. Formula (2) preserves this coordinate and the factorials needed at every depth.

## The two Hermite indices

Choose a period basis $\Omega,\Omega\tau_0$ with $\tau_0=(-1+\sqrt{-3})/2$, $y_0=\operatorname{Im}\tau_0$, and put $d=90$. At this point the reduced degree-$d$ theta frame and the classical theta frame differ by $\exp(hz^2)$, where $h=\pi d/(2y_0\Omega^2)$. Indeed the Weierstrass quasiperiod of $\Omega$ is $\bar\Omega/A_\Lambda$, $A_\Lambda=|\Omega|^2 y_0/\pi$, and the even tensor power has trivial sigma semicharacter. The theta basis therefore gives
$$
 S(z)=C e^{hz^2}\sum_{n\in\mathbf Z}c_n
         \exp\!\left(\pi i\tau_0 n^2/d+2\pi i nz/\Omega\right),
             \qquad c_{n+d}=c_n.                                      \tag{3}
$$
Here the vector is the coordinate vector of the entire section (2) in the degree-fourteen input, up to a common scalar. One may fix it algebraically by the finite theta structure: choose the lifts of the two ordered $d$-torsion generators acting in this theta basis by cyclic shift and by the standard character, respectively. The finite-order lifts and the section in its algebraic line are defined over $\overline{\mathbf Q}$. Their intertwiner with the shift and character representation is unique up to scalar, so the homogeneous coordinates $[c_0:\cdots:c_{d-1}]$ are algebraic. This also gives a finite method to obtain them from the displayed polynomial and the fixed marked torsion. The underlying irreducibility and projective coordinates are [Mumford, *On the equations defining abelian varieties I*, Theorem 2 and the construction following it](https://pazuki.perso.math.cnrs.fr/index_fichiers/Mumford66.pdf#page=11).

Use Hermite polynomials defined by $\exp(2xz-z^2)=\sum H_j(x)z^j/j!$. For $\alpha^2=-h$ and $X_n=\pi i n/(\Omega\alpha)$ equation (3) gives
$$
 u_j=C\alpha^j\sum_n c_n e^{\pi i\tau_0 n^2/d}H_j(X_n),\qquad
 X_nX_m=2\pi y_0 nm/d.
$$
In the two independent sums use [Mehler's formula, (18.18.28)](https://dlmf.nist.gov/18.18.E28),
$$
 \sum_{j\ge0}\frac{H_j(X_n)H_j(X_m)}{2^j j!}w^j
 = \frac{1}{\sqrt{1-w^2}}\exp\left(
       \frac{2wX_nX_m-w^2(X_n^2+X_m^2)}{1-w^2}\right).
$$
For $|w|$ sufficiently small all the Gaussian sums converge normally; equivalently each Taylor identity follows by a finite polynomial in $X_n,X_m$ with Gaussian decay. Define $\tau(w)=(\tau_0-\bar\tau_0 w)/(1-w)$. Combining the two old exponents and the displayed kernel and diagonalizing the two-variable quadratic form gives
$$
 \mathcal Q(w)=\frac{1}{\sqrt{1-w^2}}
  \sum_{\substack{k,l\in\mathbf Z\\ k=l\bmod2}}
      c_{(k+l)/2}c_{(k-l)/2}
    \exp\left(\frac{\pi i}{2d}
                  \big(\tau(w)k^2+\tau(-w)l^2\big)\right),\qquad
 u_j^2=C^2(-2h)^j j![w^j]\mathcal Q(w).                             \tag{3a}
$$
In fact the $n+m$ eigenvector has parameter $\tau(-w)$ and the $n-m$ eigenvector has parameter $\tau(w)$. Interchanging them replaces one original index by its negative. Since $S(-z)=S(z)$, uniqueness of its Fourier expansion gives $c_{-n}=c_n$, proving the formula as written. The parity restriction and the two individual old coefficients in (3a) retain the original lattice. Thus $u_j^2$ appears by a single coefficient, whereas an ordinary diagonal product of the univariate Taylor series would have a convolution.

## A weight-one form on a fixed modular curve

Let $H=\left(\begin{smallmatrix}-1&-2\\2&1\end{smallmatrix}\right)$. It fixes $\tau_0$, has determinant three, and $H\tau(w)=\tau(-w)$. In particular $2\tau(w)+1=(2\tau_0+1)(1+w)/(1-w)$. Let
$$
 f_2(\tau)=(2\tau+1)^{-1/2}
  \sum_{\substack{k,l\in\mathbf Z\\ k=l\bmod2}}
    c_{(k+l)/2}c_{(k-l)/2}\,
       \exp\!\left(\frac{\pi i}{2d}
              (\tau k^2+(H\tau)l^2)\right).                           \tag{4}
$$
A choice of the analytic square root fixes only a common scalar. Each variable in the coefficient is periodic modulo $2d$. Expansion in residue classes therefore expresses (4) as a finite combination of products of weight-one-half unary theta series, with the second slashed by this fixed three-isogeny. Poisson summation and the transformation $\tau\mapsto\tau+1$ act on the finite theta vector by finite Weil matrices and the weight-one-half automorphy factor. On a common finite-level modular curve the product has weight one; one can increase the level to remove the finite multipliers. More explicitly
$$
 H=\begin{pmatrix}-1&0\\2&-1\end{pmatrix}
   \begin{pmatrix}1&2\\0&3\end{pmatrix}.
$$
The first matrix gives a fixed finite change of theta basis. The second gives $\theta((\tau+2)/3)$ and its fixed phase. Hence at a cusp the relevant binary quadratic exponents have numerator $3k^2+l^2$. The CM norm field in this description is $\mathbf Q(\sqrt{-3})$. The point of the determinant-three map is that it gives both independent indices in (3a) on a one-dimensional modular curve. In these frames
$$
       \mathcal Q(w)=\text{constant}\cdot(1-w)^{-1} f_2(\tau(w)).
                                                                    \tag{4a}
$$

Consider $E_t:Y^2=X^3+tX+1$, $\omega_t=dX/(2Y)$, and mark the periods by analytic continuation from zero. Let $\tau(t)$ be their ratio and $\eta_{\rm D}$ the Dedekind eta function. On the chosen finite cover the expression
$$
   \left(\frac{4t^3+27}{27}\right)^{1/12}
                  \frac{f_2(\tau(t))}{\eta_{\rm D}(\tau(t))^2}        \tag{4b}
$$
is algebraic over $\overline{\mathbf Q}(t)$. For instance the quotient by $\eta_{\rm D}^2$ is a modular function on a fixed finite cover, meromorphic at the cusps, with algebraic Fourier coefficients after the common scalar in the $c_n$ is fixed. It is algebraic over the $j$-line by taking its finite set of transforms and the symmetric functions. The Weierstrass discriminant gives the displayed twelfth-root factor; all roots here are taken in their analytic germ at zero. We normalize (4b) by its first nonzero coefficient; the resulting series will be $F_2$.

## The horizontal coordinate and the numerical factor

Each period of $\omega_t$ satisfies
$$
         (4t^3+27)y''+12t^2 y'+(7/4)t y=0.                           \tag{5}
$$
For a direct check, applying four times the operator on the left to the relative form gives the exact $X$-differential of
$$
 (-7tX^4-5t^2X^2-10tX-9)/Y^3.
$$
Substitution of $v=-4t^3/27$ gives $A(t)$ and $tB(t)$ as the two solutions with initial values $(1,0)$ and $(0,1)$. Their Wronskian is $W=(1+4t^3/27)^{-1}$, by (5) and its value at zero. At $t=0$ one also has
$$
   \partial_t\omega_t=\big(X\omega_0-d(X^2/Y)\big)/6 .
$$
The periods of $X\omega_0=d(-\zeta)$ are $-\bar\ell/A_\Lambda$ on $\ell\in\Lambda$. Thus the transported period with original value $\ell$ is
$$
              \ell A(t)-\frac{\bar\ell}{6A_\Lambda}tB(t).
$$
It follows that the Cayley parameter of $\tau(t)$ is exactly $w=c Z$, where $c=\pi/(6\Omega^2 y_0)$, and the first transported period is $\Omega A(t)(1-w)$. These equalities fix the coefficient of the second horizontal direction, including its sign.

By the analytic discriminant identity for a Weierstrass model, the product of $(4b)$ with the first transported period divided by $\Omega$ is a fixed constant times $f_2(\tau(t))$. Hence (4a) on this family equals a nonzero constant times $A(t)$ times (4b). In (3a) the exponential scale in the $Z$-coordinate is exactly $-2h/c=-6d=-540$. As the first nonzero $u_j$ has $j=6$, the starting term of (4b) has order six. Normalize it to $F_2(t)=t^6+\cdots$; $Z=t+O(t^4)$ and $A(0)=1$. Now $u_6=35\cdot6!$ fixes the only remaining constant and proves (1), even at the zero indices. The rationality of the Taylor coefficients of $S,A,B$ and the inverse coordinate then gives $F_2\in t^6\mathbf Q[[t^3]]$. In particular this normalized series is algebraic over $\mathbf Q(t)$: a finite polynomial relation over $\mathbf C(t)$ for a rational-coefficient series descends by linear dependence over $\mathbf Q$ among its finitely many series $t^iF_2^j$. By the algebraic power series denominator theorem its coefficients are integral away from a fixed finite set. Equation (2) now follows by squaring the full, normalized interpolation of the degree-fourteen source.

For clarity, on the algebraic cover where $F_2$ is a function, $A F_2$ belongs to the rank-two system (5) conjugated by this algebraic scalar, meromorphically at its zeros and poles. The coefficient in (1) is still extracted after the nonalgebraic Schwarz change $Z=tB/A$. A Taylor congruence in $Z$ does not by this identification alone imply that the $p$-curvature of (5) vanishes.

## The first inert digit in the same system

The Wronskian gives $dZ/dt=W/A^2$. Changing the residue for each coefficient in (1) gives
$$
 [Z^n]A F_2=[t^n]F_2 W A^n B^{-n-1}.                               \tag{6}
$$
For $p$ inert and $n=p+1$, set $G=F_2 W A/B^2$, $L=\log(A/B)$, using the formal logarithm of a series of constant one. Both germs are fixed. Through the degrees entering the product at $n$ one has
$$
 [Z^{p+1}]A F_2 \equiv [t^{p+1}]G(1+pL)\pmod{p^2}.                 \tag{7}
$$
Indeed write $p=6k-1$. The series $V_0(v)={}_2F_1(a,b;c;v)$ has coefficient $(a)_j(b)_j/((c)_j j!)$, with rising factorials here. For $A$ the first possible $p$ in the denominator occurs at $j=(p+1)/3$, hence degree $p+1$ in $t$. For $B$ the first possible index from $4/3$ is $j=(2p-1)/3$; the factorial contributes only later in both windows used here. Since $F_2$ starts in degree six, all $A,B$ coefficients actually needed are integral. The logarithm starts in degree $3$ and uses only powers below $p$ in this range. This justifies the binomial expansion of $(A/B)^p$ in (6) at precision $p^2$.

There is a true Hasse polynomial on this base:
$$
       H_p(t)=[X^{p-1}](X^3+tX+1)^{(p-1)/2}.
$$
Its term $h_1t$ has $h_1=(3k-1)!/((2k-1)!(k-1)!)$, a $p$-unit. Through the window in (7), $B(t)\equiv H_p(t)/(h_1t)\pmod p$. In fact only powers $t^{1+3j}$ enter $H_p$. The ratio of successive coefficients before the last term is
$$
 \frac{(2k-1-j)(k-1-2j)(k-2-2j)}
      {(3j+2)(3j+3)(3j+4)}.
$$
Since $k=1/6\bmod p$ this is precisely the ratio for $B$ including the factor $-4/27$. The first absent multinomial coefficient gives a zero numerator modulo $p$, and no denominator in this truncated window restarts the series. Thus the Hasse marking, its order-one zero, and the normalization of the complementary period have all been retained.

By (1), $[Z^{p+1}]A F_2$ has valuation $2v_p(u_{p+1})-1$. The spherical unary coefficient $[z^{p+1}]S$ is integral. In particular $[t^{p+1}]G$ is divisible by $p$. At the sufficiently large inert primes, (5) of the degree-fourteen source therefore yields the exact first-layer test
$$
 N_p(0)\in\mathbf Z_p^\times
 \quad\Longleftrightarrow\quad
   \frac{[t^{p+1}]G}{p}+[t^{p+1}]GL\ne0\bmod p .                   \tag{8}
$$
Higher orders use (2). The simple zero of $H_p$ and the rank of (5) give no value for the divided residue in (8). Proving its nonvanishing, or nonvanishing of the full endpoint, on infinitely many inert primes remains open.
