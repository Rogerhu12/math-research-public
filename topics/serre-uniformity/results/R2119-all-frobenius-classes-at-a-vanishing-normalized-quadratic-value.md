# All Frobenius classes on every power interval at a vanishing normalized quadratic value

Let $X\to\infty$ and let $K/\mathbf Q$ be quadratic, real or imaginary, with character $\lambda$ and absolute discriminant at most $X^A$, where $A>0$ is fixed. Suppose
$$
             \frac{L(1,\lambda)}{L(1+1/\log X,\lambda)}\longrightarrow0 .
                                                                    \tag{1}
$$
This holds in particular for a real zero $\beta$ with $(1-\beta)\log X\to0$, by the logarithmic derivative comparison at the end of [the small-residue radical theorem](R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue.md), using $O_A(\log X)$ there. The formulation also covers any mechanism for (1).

**Theorem (proved).** Let $B/\mathbf Q$ be any finite Galois extension containing $K$, with degree bounded by a fixed $n$ and absolute discriminant $\le X^A$, increasing $A$ if needed. Write $G=\operatorname{Gal}(B/\mathbf Q)$. For every conjugacy class $\mathcal C$ of $G$ and fixed $0<a<b$,
$$
 \sum_{\substack{X^a<q<X^b\\ q\ {\rm unramified\ in}\ B\\
                         \operatorname{Frob}_q\in\mathcal C}}\frac1q
       =(1-\lambda(\mathcal C))\frac{|\mathcal C|}{|G|}
                                              \log(b/a)+o(1).     \tag{2}
$$
All extensions and the class may vary. We use only finite-order Hecke functions, with no holomorphy assumption on higher Artin functions. In particular the conclusion concerns power intervals arbitrarily far below an ordinary effective Chebotarev cutoff.

## 1. Entire limits and a possible simple pole

Pass to a subsequence with $G,\lambda$ fixed as abstract data. Put $Y=\log X$. For any subgroup $H$ and linear character $\xi$ of $H$, take $\rho=\operatorname{Ind}_H^G\xi$ and set
$$
      F_{\rho,X}(z)=
          \frac{L(1+z/Y,\rho)}{L(1+1/Y,\rho)},\qquad
                   e_\rho=\mathbf1_{\xi=1}.
$$
By Artin formalism and reciprocity this is the normalized finite-order Hecke function over $B^H$. Its conductor including the base discriminant is at most $X^A$ by the conductor-discriminant formula, or by putting the induction into the regular representation. We use the classical Hecke continuation and functional equation, with at most a simple pole at one for the trivial inducing character. See J. Tate, *Fourier analysis in number fields and Hecke's zeta-functions* (1950 thesis, published 1967), §4, and E. Artin and J. Tate, *Class Field Theory* (1967), for reciprocity.

Pass simultaneously to locally uniform limits
$$
                    z^{e_\rho}F_{\rho,X}(z)\ \longrightarrow\
                              z^{e_\rho}F_\rho(z)
$$
which are entire of exponential type and equal one at $z=1$. Indeed the proof of [the nonreal zero theorem, §1](R2119-many-nonreal-zeros-at-every-scale-above-the-enhanced-quarter-power.md) gives for $\Re z\ge1$
$$
           |\log |F_{\rho,X}(z)||\ll_n 1+\log(1+|z|),
$$
because each logarithmic Euler coefficient costs at most $n$ times its zeta majorant. On $\Re z=-Y/2$ the unnormalized function is $\ll X^{C}(2+|z|)^C$ by the functional equation and convexity, with $C$ depending only on $n,A$. The gamma parameters come from at most $n$ real factors with shifts zero or one. The reciprocal normalizing factor costs $\zeta(1+1/Y)^n$. Applying the same strip maximum principle after removing the possible pole gives
$$
             |z^{e_\rho} F_{\rho,X}(z)|\ll
                 (2+|z|)^{C'}\exp(C'(-\Re z)_+),
                              \qquad\Re z\ge-Y/2 .
$$
Here one may multiply by $\exp(C'(z-1))/(2-z)^{C'}$ with $C'$ sufficiently large on the strip ending at one, using the usual finite order growth with polynomial bounds in vertical strips. This justifies the extraction and the type assertion.

Let $\mu_{\mathcal C}$ be the simultaneous vague limits on $[0,\infty)$ of the measures putting mass $(\log q)/(qY)$ at $(\log q)/Y$ for primes unramified with class $\mathcal C$. They are nonnegative and sum to $dt$ by Mertens' bound. Indeed ramified primes contribute $o(1)$ even at zero, by splitting at $Y^2$ and using the discriminant bound. Define $\mu_\rho$ by linearity for any class function, weighting each $\mu_{\mathcal C}$ by its value there. Then for real $s>1$
$$
                -F_\rho'(s)/F_\rho(s)=
                          \int_0^\infty e^{-st}\,d\mu_\rho(t).       \tag{3}
$$
As before higher powers cost $O_n(1/Y)$ and the tails are uniformly small.

## 2. The negative coset

For $\rho=\lambda$ the normalized limit has $F_\lambda(0)=0$. Since the normalized zeta limit is $1/s$, the entire function $G_0(s)=F_\lambda(s)/s$ is of exponential type. It is the Laplace transform of a positive measure $\tau$ on $[0,\infty)$ for $s>1$. Indeed take the measures of the nonnegative coefficients of $\zeta L(\cdot,\lambda)$ at $1+1/Y$, divided by the value there, on the scale $\log n/Y$. A vague limit has transform $G_0(s)$ when integrated against $e^{-(s-1)t}$, since the original measures have mass one. Multiply this limit by $e^t$ to obtain $\tau$.

This measure has compact support. For each fixed $s_0>1$, its moments weighted by $e^{-s_0 t}$ are $(-1)^j G_0^{(j)}(s_0)$, bounded by $C^{j+1}$ by Cauchy's estimate on radius $j$ for $j\ge1$. Positivity gives the support bound. By (3) we have the identity
$$
                     t\tau=\tau*(dt+\mu_\lambda)
$$
on the nonnegative half-line. The measure on the right in parentheses is nonnegative. If it had any positive point of support, addition to the largest support point of $\tau$ would contradict the identity. It has no atom at zero, so vanishes. Thus all the limiting prime mass is on the coset $\lambda=-1$.

## 3. Linear characters on a cyclic subgroup

Fix $g$ in that coset, set $H=\langle g\rangle$ and write $\omega=\lambda|_H$. For every linear character $\xi$ of $H$ we have
$$
            \mu_{\operatorname{Ind}\xi}
                      +\mu_{\operatorname{Ind}(\xi\omega)}=0 ,
$$
since the second induction is the twist of the first. By (3) and normalization the product of the two limiting functions is identically one.

If $\xi\notin\{1,\omega\}$, both limits are entire of exponential type, so each is the exponential of a linear polynomial. This follows directly by bounding the real part of an entire logarithm from above and below by $O(1+|z|)$ using the product identity. The logarithmic derivative tends to zero as $s\to+\infty$ by (3), forcing both functions to be constant. Thus both measures vanish.

When $\xi=1$, the second function is entire and its only possible zero is simple at zero. Applying the same argument after removing this possible factor gives
$$
                   F_{\operatorname{Ind}\omega}(s)=s^j,
              \qquad F_{\operatorname{Ind}1}(s)=s^{-j},
                       \qquad j\in\{0,1\}.
$$
By (3), $\mu_{\operatorname{Ind}1}=j\,dt$ and $\mu_{\operatorname{Ind}\omega}=-j\,dt$.

Induce the indicator of $g$ from $H$ to $G$. On the one hand its measure is $2j\,dt/|H|$ by the character expansion on $H$. On the other, it equals $|C_G(g)|/|H|$ times the indicator of the conjugacy class $\mathcal C$ of $g$. Thus
$$
           \mu_{\mathcal C}
                    =\frac{2j|\mathcal C|}{|G|}\,dt
                    \le\frac{2|\mathcal C|}{|G|}\,dt .
$$
The upper bounds over the negative coset sum to $dt$, already the total. Hence equality holds for every such class, including when different cyclic subgroups were used. All limits are now determined. Integrating with $1/t$ on $(a,b)$ gives (2) since the endpoints have zero mass.
