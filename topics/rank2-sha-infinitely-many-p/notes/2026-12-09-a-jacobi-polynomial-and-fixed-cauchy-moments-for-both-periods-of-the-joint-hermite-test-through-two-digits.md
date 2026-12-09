# One terminating Jacobi polynomial and three fixed cusp integrals for the two periods of the joint Hermite test

Use the [joint Hermite formula](2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) in the algebraic coordinate $t$ of $Y^2=X^3+tX+1$. Define
$$
 D=4t^3+27,\qquad W=27/D,\qquad \mathcal L_\lambda y=(Dy')'+\lambda t y.
$$
The periods $A$ and $K=tB$ are the solutions of $\mathcal L_{7/4}y=0$ with initial data $(1,0)$ and $(0,1)$ for $(y(0),y'(0))$. Their Wronskian is $AK'-A'K=W$. Set $Z=K/A$. The original section $F_2$ vanishes to order six. The first joint coefficient at an inert prime is $[Z^{p+1}]AF_2=[t^{p+1}]F_2W A^{p+1}B^{-p-2}$. We give a global characteristic-zero computation of both periods to its required precision using three fixed integrals with singularities only at the roots of $D$ and at infinity.

For $p>11$, $p\equiv5\bmod6$, put
$$
 d=\begin{cases}(p-1)/4,&p=5\bmod12,\\(p-7)/4,&p=11\bmod12,\end{cases}
 \qquad m=(d-1)/3,\quad \lambda_0=-4d(d+2),\quad e=7/4-\lambda_0 .
$$
Then $d=1\bmod3$, $1\le d<p/4$, and $e=(p^2+6p)/4$ or $(p^2-6p)/4$, respectively. Define the normalized polynomial
$$
 k=t\,{}_2F_1(-m,m+4/3;4/3;-4t^3/27),\qquad
 \gamma=(-1)^m m!/(4/3)_m .
$$
Define three fixed germs with constant terms zero by
$$
 L_*=\int_0^t\frac{s\,ds}{s^3+27/4},\qquad G=\log(D/27),\qquad
 J_*=\int_0^t(L_*\,dG-G\,dL_*).                                      \tag{1}
$$
Write $L=L_*/\gamma^2$ and $c=-1/[24(d+1)]$. We construct polynomials $P,V,P_1$ over $\mathbf Z_{(p)}$ of degrees at most $d$ and $b\in\mathbf Z_{(p)}$ such that in all powers entering the two-digit test
$$
 \begin{aligned}
 K&\equiv k+e(V+ckG),\\
 A&\equiv P+kL+e\{P_1+(V-bk)L-cPG+ckJ_*/\gamma^2\}\pmod{p^2}.
 \end{aligned}                                                        \tag{2}
$$
The terms of orders zero and one in $e$ are the exact solutions and their first parameter derivatives in characteristic zero.

## The complementary solution

The coefficients of a solution to $\mathcal L_\lambda y=0$ starting in degree zero or one satisfy
$$
 a_{n+3}=-\frac{4n(n+2)+\lambda}{27(n+3)(n+2)}a_n .                 \tag{3}
$$
Successive ratios show that $k$ is the degree-$d$ solution with $k'(0)=1$ at $\lambda_0$. At each root $t_i$ of $D$ one has $k(t_i)=\gamma t_i$. Indeed the terminating sum at 1 with parameters $(-m,\beta;\kappa)$ equals $(\kappa-\beta)_m/(\kappa)_m$. Integrating the binomial expansion of $(1-x)^m$ against the beta weight proves this first in its convergence range and then by a polynomial identity after clearing denominators. Take $\beta=m+4/3,\kappa=4/3$. The leading coefficient of $k$ and $\gamma$ are $p$-units: the factors from the rising factorials have numerators at most $6m+1<p$, and the factorial indices are below $p$.

All roots of $k$ are simple in characteristic zero and modulo $p$. The last evaluation excludes the singularities of the equation. At other points a zero of multiplicity at least two contradicts the regular second-order equation, using $\deg k<p$ in characteristic $p$. Define
$$
           \deg P<d,\qquad P\equiv W/k'\pmod{k}.                     \tag{4}
$$
The inverse exists over the $p$-local ring by separability and by the leading coefficient being a unit. The denominator $D$ is invertible modulo $k$. One has $P(0)=1$ and $P(\zeta t)=P(t)$ for every cube root $\zeta$ because $k(\zeta t)=\zeta k(t)$.

The differential $\eta=W\,dt/k^2$ has zero residue at each root of $k$. There the equation gives $k''/k'=W'/W$. Its double-pole term equals that of $-d(P/k)$. At $t_i$ its simple residue is $-t_i/(3k(t_i)^2)=-1/(3\gamma^2 t_i)$, the negative of the residue of $dL$. All three differentials are regular at infinity. Since the projective line has no regular differential,
$$
                         \eta=-d(P/k)-dL.                             \tag{5}
$$
Thus the normalized solution starting in degree zero at $\lambda_0$ is $a=P+kL$: one has $(a/k)'=-W/k^2$, and the threefold symmetry supplies $a'(0)=0$.

There is also a global Cartier identity for the unnormalized Hasse polynomial $H_p=[X^{p-1}](X^3+tX+1)^{(p-1)/2}$:
$
                     C\!\left(\frac{W\,dt}{H_p^2}\right)=W\,dt .
                                                                    \tag{5a}
$
Indeed $H_p/([t]H_p)=k\bmod p$ by (3), or by its multinomial coefficient ratios, including the terminating coefficient. Thus all its zeros on the smooth locus contribute zero residues and at most double poles, removed by Cartier. At $t_i=-3b_i^2$, $2b_i^3=1$, the cubic is $(X-b_i)^2(X+2b_i)$. Translation by $b_i$ gives $H_p(t_i)=(3b_i)^{(p-1)/2}$, since coefficients at $X^{p-1}$ are invariant under translation at this degree less than $2p-1$ in characteristic $p$. As $\operatorname{Res}_{t_i} W\,dt=b_i^2$, the residue before Cartier is $b_i^{3-p}=(b_i^2)^p$, using $b_i^{3(p-1)}=1$. Cartier takes the $p$th root of a logarithmic residue. The right and left sides now have precisely the same simple principal parts and are regular at infinity, proving (5a) on the entire projective line.

## First variation of each solution

Write a dot for differentiation with respect to $\lambda$ at $\lambda_0$, keeping the initial conditions. One has $\mathcal L_{\lambda_0}\dot k=-tk$, and
$$
               \mathcal L_{\lambda_0}(kG)=2D'k'+D''k=24t(tk'+k).
$$
Consequently $\dot k=V+ckG$, where
$$
      \mathcal L_{\lambda_0}V=\frac{t(tk'-dk)}{d+1},
                             \qquad V(0)=V'(0)=0.                    \tag{6}
$$
The term of degree $d+1$ on the right vanishes. Solving the inhomogeneous form of (3) upwards gives a polynomial of degree at most $d$. At the step from $d$ to $d+3$ both the multiplier and the source vanish. Every division up to degree $d$ is by a $p$-unit. The symmetry of $V$ is that of $k$.

For the other solution put $Y=P/k$ and let $R_\lambda$ denote the ratio of the degree-zero to the degree-one normalized solution. The Wronskian is independent of $\lambda$. At $\lambda_0$ this gives
$$
 d\dot R=2\eta(V/k+cG),\qquad
 d(\dot R+2cYG)=r\,dt-2cG\,dL,\qquad r=2WV/k^3+2cY G'.
$$
The residues of $r\,dt$ vanish at all zeros of $k$ in characteristic zero. Indeed continue the normalized solutions with their parameter on a regular disk at such a zero. Their ratio and its parameter derivative are meromorphic there. The logarithm $G$ has a regular branch on the disk and so does $G\,dL$. The displayed identity then gives zero residue, including the terms arising from the motion of the pole. At the other three finite poles the ratio of the residue to $\operatorname{Res}\eta$ is the same number
$$
 b=2V(t_i)/k(t_i)+2cY(t_i)/\operatorname{Res}_{t_i}\eta.
$$
Both differentials transform by $\zeta^2$ under $t\mapsto\zeta t$. Hence the expression is independent of $i$, is rational by Galois invariance and is $p$-integral by the unit evaluations at $t_i$. One has $r=O(t^{-2})$ at infinity. Define $R_1(\infty)=0$ by $dR_1=r\,dt+b\,dL$. The right side has zero residues and poles of order at most three at the simple roots of $k$. Thus partial fractions give $R_1$ with poles of order at most two. In a splitting ring unramified at $p$, the roots are separated by units and the principal parts are integral. Integrating each principal part divides only by 1 or 2. It follows by descent that $R_1$ has $p$-integral coefficients when written with denominator $k^2$. Its symmetry is $R_1(\zeta t)=\zeta^2 R_1(t)$.

Integration of the ratio identity gives $\dot R=R_1-bL-2cYG-2c\int G\,dL$. Its possible integration constant vanishes by this same symmetry. In $\dot a=\dot k(Y+L)+k\dot R$ the two length-two terms combine into $\int (L\,dG-G\,dL)=J_*/\gamma^2$. Therefore
$$
 \dot a=P_1+(V-bk)L-cPG+ckJ_*/\gamma^2,\qquad P_1=VP/k+kR_1 .        \tag{7}
$$
The rational expression $P_1$ is regular even at the zeros of $k$: the solution's parameter derivative is holomorphic on the regular disks above and so are the remaining terms of (7). There are no other finite candidate poles. Since $\deg V\le d,\deg P<d$ and $R_1=O(1/t)$, this is a polynomial of degree at most $d$. Division by the unit leading coefficient of $k$ preserves $p$-integrality.

## The fixed moment matrices underlying all four polynomials

The integer $m$ here equals $\lfloor p/12\rfloor$. The two terminating solutions are related to a Padé approximant for a single fixed integral, and the first variations use one confluent moment matrix as well. Set $\alpha=1/3$, $v=-4t^3/27$ and $y=1/v$. At infinity,
$
 L_*(t)=L_\infty-t^{-1}H(y),\qquad
 H(y)=\sum_{j\ge0}\frac{y^j}{3j+1}=\int_0^1\frac{ds}{1-y s^3}.
$
This follows by differentiating the Laurent series and choosing the integration constant on a fixed sector. The solution $P+kL-L_\infty k/\gamma^2$ is $O(t^{d-1})$. The two local exponents in powers of $t$ at infinity are $d$ and $-d-2$. The recurrence there moves in steps of three and $2d+2$ is not divisible by three, so the two solutions on a sector have convergent expansions in $t^{-3}$ times $t^d,t^{-d-2}$, respectively, without a logarithmic term. The growing coefficient has just been canceled. Thus
$
        P-\frac{k}{\gamma^2 t}H(1/v)=O(t^{-d-2}).
$
Reversing the two degree-at-most-$m$ polynomials in $v$ proves that $\gamma^2 tP/k$ is the type $[m/m]$ Padé approximant to $H(y)$ at $y=0$ with error $O(y^{2m+1})$. Its denominator at zero is nonzero by the degree of $k$.

To make the first-variation matrices explicit, vary a complex parameter $\beta$ near zero and put
$
 J_m^\beta(x)={}_2F_1(-m,m+1+\alpha+\beta;1+\alpha;x)
                =\sum_{i=0}^m a_i(\beta)x^i.
$
These polynomials are normalized by $a_0=1$. They are orthogonal through degree $m-1$ for $x^\alpha(1-x)^\beta\,dx$ on $[0,1]$. Indeed their Rodrigues identity, obtained by the product rule, is
$
 x^\alpha(1-x)^\beta J_m^\beta(x)
   =\frac{1}{(1+\alpha)_m}\frac{d^m}{dx^m}
                         \left(x^{m+\alpha}(1-x)^{m+\beta}\right).
$
For $\beta$ real and close to zero the moment matrices are positive definite. The linear system fixing the coefficients with $a_0=1$ is nonsingular: it is the moment matrix for the positive weight multiplied by $x$, in the columns of degrees one through $m$. Therefore Cramer's rule and its derivative at zero express $a_i(0)$ and $a_i'(0)$ by minors of fixed moment matrices and minors with one differentiated row. After dividing every moment by the common beta integral $\mathrm B(\alpha,\beta+1)$, their entries are $b_{-i-j-1}(\beta)$, using the bilateral sequence
$
 b_j(\beta)=\frac{\mathrm B(\alpha-j,\beta+1)}
                    {\mathrm B(\alpha,\beta+1)}
            =\frac{(-\alpha-\beta)_j}{(1-\alpha)_j},\qquad j\in\mathbf Z. \tag{7a}
$
The gamma quotient, or equivalently the bilateral rising factorial, defines values outside the integration range. In particular $b_j(0)=1/(1-3j)$ for every integer $j$. The differentiated entries are those of the same normalized weight with the factor $\log(1-x)$ and its scalar normalization derivative. All entries and their derivatives at zero are rational by (7a). The Cauchy kernel at negative indices is $1/(3i+3j+4)$.

Put $S_j^\beta=\sum_i a_i(\beta)b_{j-i}(\beta)$ and
$
 A_m^\beta(v)={}_2F_1(-m-\alpha,m+1+\beta;1-\alpha;v).
$
There is an identity of germs at zero
$
     A_m^\beta(v)=(1-v)^{-\beta}
            \sum_{j\ge0}\frac{S_j^\beta}{S_0^\beta}v^j.              \tag{7b}
$
To prove it, take first $\operatorname{Re}j<\alpha$ and integrate $x^{-j-1}$ against the Rodrigues formula. Integrating by parts $m$ times yields
$
 S_j^\beta=\frac{(1+j)_m}{(1+\alpha)_m}
   \frac{\mathrm B(\alpha-j,m+\beta+1)}{\mathrm B(\alpha,\beta+1)}.
$
The ratios of beta integrals give this identity by continuation at all nonnegative integers $j$ as well. Dividing by the value at $j=0$ gives the coefficients of the Gauss series with parameters $(-m-\alpha-\beta,m+1;1-\alpha)$. Euler's transformation gives (7b).

Finally allow the degree parameter $m$ in the normalized two Gauss solutions to vary continuously. Its derivative with respect to $\lambda=-4(3m+1)(3m+3)$ is exactly $c$. For a Gauss function $F(a,b_0;c_0;v)$ at $a+b_0=c_0$, Euler's transformation and symmetry in its first two parameters give
$
                 (\partial_a+\partial_{b_0})F=-F\log(1-v).
$
Hence the degree derivative $-\partial_a+\partial_{b_0}$ acts as $F\log(1-v)+2\partial_{b_0}F$ at this point. Applying it to both normalized solutions gives
$
 \dot k=c\big(kG+2t\,\partial_\beta J_m^\beta(v)|_0\big),\qquad
 \dot a=c\big(aG+2\,\partial_\beta A_m^\beta(v)|_0\big).             \tag{7c}
$
In particular $V=2ct\,\partial_\beta J_m^\beta|_0$. Equations (7a)–(7c) give every required coefficient of the companion derivative from the same two bilateral moment arrays as well. No independent moving collection of supersingular roots has to be specified to compute these four solutions. The finite size $m$ and the index of coefficient extraction in the physical section still depend on $p$.

## The precision in the complete marked coefficient

By (3) every Taylor coefficient up to degree $p-4$ of either solution is a polynomial in $\lambda$ over $\mathbf Z_{(p)}$. Indeed the largest denominator factor $n+3$ used up to that degree is at most $p-4$. Thus substitution of $\lambda_0+e$ has remainder divisible by $p^2$ after the first parameter derivative. The exact first variations above prove (2) throughout this window. For $B=K/t$ at least the powers through $p-5$ remain. The integral germs in (1) are also $p$-integral in this window by integration of regular power series at zero with exponents below $p$.

If the two displayed expressions on the right of (2) are $K_*,A_*$, the full joint coefficient satisfies
$$
 [Z^{p+1}]AF_2\equiv[t^{p+1}] F_2W A_*^{p+1}(K_*/t)^{-p-2}
                                                     \pmod{p^2}.       \tag{8}
$$
Here $F_2$ is the original two-angle section with the old marking and order six; all needed coefficients are covered by the indicated windows. Both $A_*$ and $K_*/t$ have constant term one. The three fixed cusp integrals in (1), together with the four polynomials $k,P,V,P_1$, give the periods in (8). The exponent $-p-2$ still acts on the full corrected series. The absence of logarithmic residues in (5) at moving supersingular zeros does not remove the high-order poles of the complete marked residue. Nonvanishing of its quotient by $p$ for infinitely many inert primes remains open.