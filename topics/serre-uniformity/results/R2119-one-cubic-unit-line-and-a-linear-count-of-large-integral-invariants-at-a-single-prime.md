# One cubic unit line and a linear count of large integral invariants at a single prime

Let $p\equiv1\bmod3$ be a sufficiently large prime. Consider **all** distinct integers $J$ occurring as invariants of non-CM elliptic curves over $\mathbf Q$ with nonsplit-normalizer image at $p$. The curves and their Cartan quadratic fields can be different. Write $H=\log|J|$.

**Theorem.** There are absolute effective constants $C,C'$ such that for every $T\ge C p\log p$,
$$
                \#\{J:H\ge T\}\ \le\
                    \frac{p-1}{2}+C'\frac{p^2\log p}{T}.              \tag{1}
$$
Moreover for every $C p\log p\le Y\le T$, all but $O(p^2\log p/Y)$ of these invariants have heights in **one** interval of length $O(Y)$. The center is determined by a single real slope from the cyclic cubic field at $p$, as specified below. There is no hypothesis on an auxiliary torsion marking. This leaves both the existence of a single high point and the low-height range open.

We use the three units and height bound of [R2069, §1](R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md). The additional steps are a simultaneous rank-one constraint in the logarithmic lattice, an average over the first Fourier coefficients, and a zero count for the few atypical real expansions.

## 1. Normalizing the real cusps

Fix the character $\chi$ of order three and a generator $\zeta$ of its values. Write $F$ for the real cubic subfield of $\mathbf Q(\zeta_p)$ and $\sigma$ for the generator specified in R2069, so that $\sigma U_i=U_{i+1}$ for its three orbit products. At the given point choose the period ratio $\tau$ with real part $\delta/2$, $\delta\in\{0,1\}$, and large imaginary part. This is possible by the real inverse series at the cusp, since $q=e^{2\pi i\tau}=1/J+O(J^{-2})$. Put
$$
                    L=-\log|q|=H+O(e^{-H}),\qquad
                    t=(-1)^\delta e^{-L/p}.
$$
In coordinates for the vector $(x\tau+y)/p$, complex conjugation acts by $(x,y)\mapsto(-x,y+\delta x)$. It is outside the Cartan, being a nonscalar split involution. Its norm multiplier is minus its determinant, hence one. Completing the square and rescaling the norm by a nonzero scalar gives
$$
                   Q(x,y)=(y+\delta x/2)^2-\lambda x^2
$$
for a nonsquare $\lambda\in\mathbf F_p^\times$. Indeed $y+\delta x/2$ is fixed by the involution, so the mixed term vanishes. Scaling only relabels the three products. There are $(p-1)/2$ possible $\lambda$.

Write $v_i,\gamma_i,E_i=U_i/U_{i+1},G_i=\gamma_i/\gamma_{i+1}$ as in R2069 with this $Q$. The $v_i$ are unchanged by $\delta$ and depend only on the cubic class of $\lambda$ among nonsquares: replacing $\lambda$ by $h^2\lambda$ for $\chi(h)=1$ just permutes the summation variable in each row. The leading coefficients are independent of both choices since $Q(0,y)=y^2$. Take
$$
       a=p(v_1-v_2),\qquad b=-p(v_0-v_1),\qquad
       (w_0,w_1,w_2)=(a,b-a,-b),
$$
and define the ordinary cubic unit
$$
                     W=(E_0/G_0)^a(E_1/G_1)^b.
$$
Here $a,b$ are integers by the Bernoulli expression, and R2069 (4) and $\sum v_i=0$ give $\max(|a|,|b|)\asymp p^3$.

## 2. An analytic expression for two logarithms

Write $X=\log|W|$, $Z=\log|\sigma W|$ in the chosen real embedding. We have
$$
  X=f_\lambda(t),\qquad
  Z=-A_\lambda L+B_\lambda+g_\lambda(t),\qquad
  |A_\lambda|\asymp p^5,\quad |B_\lambda|\ll p^5\log p.              \tag{2}
$$
Indeed $A_\lambda=\sum_i w_i v_{i+1}$, while $\sum_i w_i v_i=0$. The three cyclic correlations sum to zero and have sum of squares $\asymp p^{10}$ by the three-term Fourier calculation in R2069. Thus the second and third are opposite with absolute values $\asymp p^5$. The constant $B_\lambda$ is bounded by the leading-coefficient estimate there, with the possibly different action of $\sigma$ on the $\gamma_i$ taken into account.

The functions $f_\lambda,g_\lambda$ are real on the real interval, holomorphic for $|t|<1$, vanish at zero, and they and their first two derivatives are bounded by $p^{C_1}$ for $|t|\le1/2$, with $C_1$ absolute. To see this take the logarithms of the product factors after removing their leading terms. For $0<x<p$ the two progressions of positive exponents are $jp+x$ and $(j+1)p-x$, $j\ge0$. With $z=y+\delta x/2$ in $\mathbf F_p$ their factors have the form
$$
                    1-\zeta_p^{z}t^{jp+x},\qquad
                    1-\zeta_p^{-z}t^{(j+1)p-x}.
$$
The signs follow from $p$ odd and the definition of $t$. The row $x=0$ has only positive multiples of $p$ after removing the leading terms. Use the holomorphic power series for the logarithm of each factor. Terms with $z,-z$ pair to give real values, since the weights agree. Geometric convergence on $|t|\le3/4$, the $O(p^2)$ vectors, the power $12p$ and the polynomial weights give the asserted bounds, including derivatives by Cauchy's estimate. For $g_\lambda$ only the weights are cyclically shifted.

In particular
$$
          D_\lambda=f_\lambda'(0)=-24p
                 \sum_{z\in\mathbf F_p} w_{i(z)}\zeta_p^{z},
       \qquad \chi(z^2-\lambda)=\zeta^{i(z)}.                         \tag{3}
$$
Here the rows $x=1,p-1$ have equal contributions. All three values of $i(z)$ occur: the corresponding counts are $p/3+O(\sqrt p)$ by the quadratic-polynomial character sums of R2069 (4). Since $\sum w_i=0$ and the weights are not all zero, the coefficients are not constant. The minimal polynomial of $\zeta_p$ therefore gives $D_\lambda\ne0$.

Set $d_\lambda=\log^+(1/|D_\lambda|)$. Then
$$
                          \sum_\lambda d_\lambda\ll p\log p.          \tag{4}
$$
In fact the numbers in (3) are algebraic integers with all conjugates bounded by a fixed power of $p$. Within each of the three classes of $\lambda$ they are conjugate under $\zeta_p\mapsto\zeta_p^h$ for $\chi(h)=1$, by the substitution $z\mapsto hz$ and invariance of the weights. Each $\lambda$ in that class is reached twice by this subgroup. The sum of the negative parts of the logarithms over the full Galois group is at most the sum of the positive parts since the norm is a nonzero integer. This proves (4).

## 3. All high points give one line

The height estimate of R2069 gives $H\ll p^2\log^3 p$ for every point under consideration. Thus for $H\ge Cp\log p$ equation (2) yields
$$
                |X|\le p^{C_1}e^{-L/p},\qquad
                |Z|\asymp p^5 H\ll p^8 .
$$
The pairs $(X,Z)$ all lie in the same logarithmic unit lattice of $F$, using the same ordered embeddings regardless of $\lambda$ and $J$. Its covolume has an absolute positive lower bound: the shortest vector has length bounded below by the height gap in degree at most three, and one can use Minkowski's theorem in dimension two. Taking $C$ sufficiently large, the determinant of any two displayed pairs is smaller in absolute value than this covolume. Hence they are all collinear with zero. If there are any points, the common ratio $\rho=X/Z$ is nonzero, since $X=0$ for a real unit would imply $W=\pm1$ and $Z=0$. In particular $|\rho|\le1$.

For each $\lambda$ count real nonzero $t$ in $|t|\le R=2e^{-T/p}$ satisfying
$$
         f_\lambda(t)-\rho\{p A_\lambda\log|t|+B_\lambda+g_\lambda(t)\}=0. \tag{5}
$$
Each such $t$ determines at most one $J$, since $q=t^p$.

## 4. Exceptional coefficients and the count

For $d_\lambda\le Y/(4p)$ and $|t|\le R$ we have
$$
 f_\lambda(t)=D_\lambda t(1+o(1)),\qquad
 f_\lambda'(t)=D_\lambda(1+o(1)),
$$
uniformly as $p\to\infty$ by the derivative bounds, since $Y\le T$ and $C$ is large. Put $Z(t)=p A_\lambda\log|t|+B_\lambda+g_\lambda(t)$. This has constant sign on both intervals, $|Z(t)|\asymp p^6|\log|t||$, and $|tZ'(t)/Z(t)|\ll1/|\log|t||$. Thus $f_\lambda(t)/Z(t)$ has opposite signs on the two intervals and is strictly monotone on each, by differentiation. There is at most one solution across the two signs. At any such solution,
$$
           |H-p\log(1/|\rho|)|\ll p(\log p+d_\lambda)\ll Y,            \tag{6}
$$
using $|Z|\ll p^8$ and (3). This proves the common interval assertion outside the exceptional coefficients.

For any $\lambda$, multiply the derivative of (5)'s left side by $t$ to get the holomorphic function
$$
                  B(t)=t f_\lambda'(t)
                       -\rho\{p A_\lambda+t g_\lambda'(t)\}.
$$
Its supremum on $|t|\le1/2$ is polynomially bounded. The larger of the absolute values of its constant and linear coefficients is at least $|D_\lambda|p^{-C_2}$ for an absolute $C_2$: either $|D_\lambda-\rho g_\lambda'(0)|\ge |D_\lambda|/2$, or the lower bound follows from $|\rho p A_\lambda|$. By Cauchy's inequalities there is $|t_0|\le R$ with $|B(t_0)|\ge R |D_\lambda|p^{-C_2}$. Jensen's inequality centered there with outer radius $1/4$ bounds the number of zeros in $|t|\le R$ by
$$
  \frac{O(\log p)+d_\lambda+\log(1/R)}{\log(1/(8R))}
                      \ll 1+\frac{p(\log p+d_\lambda)}T .
$$
Indeed the desired disk lies within distance $2R$ of $t_0$. Rolle's theorem adds at most two to this bound for (5).

By (4) there are $O(p^2\log p/Y)$ coefficients with $d_\lambda>Y/(4p)$. Summing this last zero count over those coefficients gives $O(p^2\log p/Y)$ points, since $T\ge Y\ge Cp\log p$. Together with (6) this proves the interval claim. Taking $Y=T$ and counting the other coefficients once each proves (1).
