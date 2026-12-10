# The exact half-factorial cost of the opposite horizontal denominators at the original CM point

Use the fixed integral parameter $t$ on the marked old cover, the horizontal Hodge solutions $Y_0,Y_1$, $y=Y_1/t$, $W=Y_0Y_1'-Y_1Y_0'$ and $U=GW$ of [the joint period calculation](2026-12-10-the-two-horizontal-cartier-tests-as-independent-quotients-of-geometric-periods-and-their-common-minor-denominators.md). Here $W$ is a rational unit at the marking, the differential is the original coefficient-$225$ differential, and its Abel integral $G$ has order seven and nonzero fixed initial coefficient. With the normalization using $dt$ one has $W=1$. Introduce three actual series
$$
 f_+=\frac{U}{yY_0},\qquad f_-=\frac{UY_0}{y^3},\qquad
 f_0=\frac{U y}{Y_0^3},\qquad f_-f_0=f_+^2.                       \tag{1}
$$
The two native residual coefficients are $[t^p]f_+$ at the specified split study primes and $[t^{p+2}]f_-$ at the inert ones. The third series factors the square of the first in (1).

For a series $v$ in the fixed number field, write $D_v(N)$ for the least positive rational integer making all its coefficients through $N$ algebraic integers. Then
$$
 \begin{split}
 \log D_{f_+}(N)&=N\log N+O(N),\\
 \log D_{f_-}(N)&=\tfrac12 N\log N+O(N),\\
 \log D_{f_0}(N)&=\tfrac12 N\log N+O(N).                           \tag{2}
 \end{split}
$$
The main term for $f_-$ comes from primes split in $K=\mathbf Q(\sqrt{-3})$, the main term for $f_0$ from primes inert in $K$. This is a bound for the common denominator of the horizontal coefficient series themselves. In particular it does not assume any Selmer group finite.

## The two integral charts

We explain the local estimates at an arbitrary sufficiently large prime $\ell$ of either type, irrespective of whether it is the study prime indexing a coefficient. Work at a marked place above $\ell$, extending the unramified constants if necessary. The deformation parameter and the rational uniformizer $t$ differ by composition by an integral invertible change with unit linear coefficient. Hodge frames differ by integral unit series. These assertions use the smooth marked Shimura model at large $\ell$, the Kodaira–Spencer isomorphism at the marking and the prime-to-$\ell$ old level. They apply to every conjugate marking after a finite set of primes is removed. The two initial CM axes are the Hodge line and its other CM eigenline, in that order, also after a change of embedding.

At a split prime write $1+u$ for an integral Serre–Tate coordinate. The marked horizontal coordinate $Z=Y_1/Y_0$ is a constant unit times $\log(1+u)$, as in [the ordinary comparison](2026-12-10-the-serre-tate-hecke-depletion-and-the-integral-mellin-square-of-the-original-ordinary-katz-branch.md). Since $Z'$ is a unit multiple of the logarithmic derivative of an integral parameter and $Z'=W/Y_0^2$, the series $Y_0^{\pm1}$ are integral units. Taking a square root of a unit with unit constant only divides by powers of two in this local argument. The series $y$ is the product of an integral unit and $\log(1+u)/u$.

At an inert prime use the canonical supersingular fiber and the integral height-two deformation chart $u$. The coefficients of its Hodge generator in the horizontal CM axes are the Gross–Hopkins periods $\Phi_0,\Phi_1/c_\ell$ with $c_\ell$ a unit. For the genuine Morita factor this is the calculation in [Gross–Hopkins, §§13, 21–22](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf) in an integral frame; equivalently use the period normalization in the existing supersingular comparison. The first coefficient transfers to $Y_0$ times an integral unit, the second divided by $u$ to $y$ times an integral unit. Explicitly, $u/t$ is a unit and the chosen rational Hodge generator is an integral unit times the standard invariant differential. All constants comparing the two CM axes are units for sufficiently large $\ell$; the two distinct tame eigenspaces split integrally and the two initial frames are primitive. Changing the uniformizer in the height-two logarithm from $\ell$ to a unit multiple changes only unit coefficients below.

Here are the estimates directly from the Gross–Hopkins recursion. Put $\pi$ equal to the uniformizer in the height-two normalization, $b_{-1}=0,b_0=1$ and
$$
  \pi b_k=b_{k-2}+u^{\ell^{k-1}}b_{k-1},\quad
  \Phi_0=\lim_j\pi^j b_{2j},\qquad
  \Phi_1=\lim_j\pi^{j+1}b_{2j+1}.                                  \tag{3}
$$
Expand a coefficient by tilings with steps of length two or one. A step of length one at position $i$, counting from zero, contributes $u^{\ell^i}$. A tiling with $2s$ single steps in even length has coefficient $\pi^{-s}$ after normalization, and its exponent is at least $\sum_{i=0}^{2s-1}\ell^i\ge s(\ell+1)$. For odd length and $2s+1$ single steps the coefficient is also $\pi^{-s}$ and the exponent after division by $u$ is at least $\sum_{i=0}^{2s}\ell^i-1\ge s\ell(\ell+1)$. The coefficientwise limits preserve these bounds. Thus the negative valuation of coefficient $n$ in $\Phi_0$ is at most $\lfloor n/(\ell+1)\rfloor$, and in $\Phi_1/u$ it is at most $\lfloor n/(\ell(\ell+1))\rfloor$. Both constant terms are units. Each such bound also holds for the reciprocal by the formal inverse recursion. It is preserved by the integral change of parameter and by multiplication by an integral unit.

More precisely, with $\varpi^{\ell+1}=\ell$ and $t=\varpi z$, the reduction of the normalized $Y_0$ is $1+c z^{\ell+1}$ up to a nonzero constant, with $c\ne0$. In (3) equality on the boundary for a nonconstant term occurs only for the two initial single steps at positions $0,1$. Every later pair and every tiling with at least four single steps gives a strict inequality. The reduction of $y$ there is a nonzero constant. For a split prime use $\varpi^{\ell-1}=\ell$: the reduction of $y$ is a nonzero constant times $1+c z^{\ell-1}$, with $c\ne0$, and that of $Y_0$ is constant. Indeed $u^n/(n+1)$ in $\log(1+u)/u$ can attain equality on the boundary only when $n=0$ or $n=\ell-1$. If $h=v_\ell(n+1)\ge2$, then $n\ge\ell^h-1>h(\ell-1)$. All these reductions are coefficientwise formal reductions. Inverting $1+c z^r$ is valid in the formal series ring.

## The marked Abel factor and the sharp denominator

Both $GWY_0$ and $GWy$ have common denominator of logarithm $O(N)$ through degree $N$, by the linear geometric period bounds and the fixed-number-of-factors calculation in the joint period proof. The same holds for $GW$. For the reciprocal factors at split primes use the bound $\lfloor n/(\ell-1)\rfloor$ for the inverse of $\log(1+u)/u$, from the preceding coefficient bound and the inverse recursion. Fixed powers preserve these bounds. For $f_-$ the tame contribution at inert primes is bounded by
$$
                 N\sum_{\ell}\frac{\log\ell}{\ell(\ell+1)}=O(N).
$$
The contribution at split primes is at most $\sum_{\ell\le N+1,\ {\rm split}}N\log\ell/(\ell-1)$. For $f_0$ only the inert primes contribute the main term with denominator $\ell+1$. For $f_+$ both contributions occur, using the maximum of the two reciprocal slopes at each prime; multiplying weighted series with the same linear bound does not double its slope. The finitely many excluded places cost $O(N)$ since the series and their unit reciprocals have positive local radius of convergence. The prime number theorem in the two fixed reduced classes modulo three gives $\sum_{\ell\le N,\ {\rm one\ class}}\log\ell/(\ell\pm1)=\tfrac12\log N+O(1)$. This proves all upper estimates in (2).

For the lower estimates it is important that the numerator is the actual ramified map. In a fixed integral parameter $v$ at $O$ of the elliptic curve, $v(\phi(t))$ has a unit initial coefficient of degree seven. The coefficient of degree $n$ in its elliptic logarithm as a series in $v$ has negative valuation at most $v_\ell(n)$, by integrating the regular integral invariant differential. On either boundary above, $\varpi^{-7}G(\varpi z)$ consequently reduces to a nonzero constant times $z^7$: for $n>1$ one has $7(n-1)>(\ell+1)v_\ell(n)$ for all sufficiently large $\ell$. At split $\ell$ the two reductions of $\varpi^{-7}f_+$ and $\varpi^{-7}f_-$ are therefore respectively
$$
       C_1 \frac{z^7}{1+c z^{\ell-1}},\qquad
       C_2 \frac{z^7}{(1+c z^{\ell-1})^3},
       \qquad C_1 C_2 c\ne0.
$$
At inert $\ell$ the same statement holds for $f_+,f_0$ with exponent $\ell+1$. For the simple denominator the coefficient of $t^{7+kr}$ thus has valuation exactly $-k$ for every $k\ge0$, with $r=\ell\mp1$ as appropriate. For the triple denominator this holds whenever $k\not\equiv-1,-2\bmod\ell$, since its coefficient involves $\binom{k+2}{2}$. For $N\ge7+r$ some $k$ within two of $\lfloor(N-7)/r\rfloor$ satisfies the condition. The resulting error after summing $\log\ell$ times the lost bounded number of digits over all primes through $N+1$ is $O(N)$ by Chebyshev's bound. This proves (2).

The same leading terms give a restriction on polynomial combinations. Let $P$ be any nonconstant polynomial in the two independent variables $f_+,f_-$, with fixed algebraic constant coefficients. Remove its constant and let $d$ be the smallest positive total degree of its homogeneous terms. At a sufficiently large split prime the leading boundary reduction of $\varpi^{-7d}P(\varpi z)$ has the form $z^{7d}R(1+c z^{\ell-1})$ where the distinct monomials of degree $d$ give the distinct strictly negative powers $-d-2j$, $0\le j\le d$, of the argument. The constants multiplying the terms are units at the marked place outside the fixed exceptions. The highest pole therefore survives. For every sufficiently large index $k$ in this series in $z^{\ell-1}$, its coefficient divided by $(-c)^k$ is a polynomial in $k$ over the residue field, of degree one less than that pole order, with nonzero leading coefficient. Its degree is bounded in terms of $P$. Within a fixed number of consecutive $k$ at least one coefficient is nonzero for every sufficiently large $\ell$. This gives
$$
                  \log D_{P(f_+,f_-)}(N)
                   \ \ge\ \tfrac12N\log N-O_P(N).
$$
Thus a nonconstant polynomial combination with fixed constant coefficients does not have an exponential common Taylor denominator. The denominator bounds for joint minors use cancellation inside determinants and remain valid. Formula (2) concerns the entire initial coefficient window. The arithmetic condition asks about a marked sparse coefficient or a full $p$-adic moment, and needs an additional argument.
