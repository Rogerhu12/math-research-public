# A positive primitive correlation of the original five factors and a lower bound for every compatible first-slot eigenvalue

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\Lambda=\Omega\mathcal O_K$, $M=90$. Retain $f=DG=-\sum_{C=b\Omega/M}\chi(b)\wp(z+C)/6$ and $J=-y/x$ with the [original CM marks](2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md). Fix a sufficiently large good split prime $p$, $\lambda=\pi^m$, $N=p^m$, $m\ge2$, $U=(\mathbf Z/N)^\times$, and choose $P=\Omega/\lambda$. The additive coordinates on $E[\lambda]$ in this note are those of this chosen generator. Write
$$
 S_F(\vartheta)=\sum_{a\in U}\vartheta(a)F([a]P),\quad
 \beta_F(a)={1\over N}\sum_{b\bmod N} e(-ab/N)F([b]P),\quad
 \Theta_F(\vartheta)=\sum_{a\in U}\vartheta(a)\beta_F(a),
$$
where $e(t)=\exp(2\pi i t)$ and $J(O)=0$. At a primitive character,
$$
 \Theta_F(\vartheta)={\tau(\vartheta)\over N}S_F(\bar\vartheta),
 \qquad \tau(\vartheta)=\sum_{a\in U}\vartheta(a)e(-a/N).
                                                                    \tag{1}
$$
The normalized Fourier coefficients $\beta$ are the native ones; changing a unit in the generator only reindexes them. The raw unit table is the multiplicative convolution $R_N=\beta_f*\beta_J^{*4}$ on $U$, with restrictions to units understood in each factor. Denote the integer representing the action of $u\in\mu_6$ on $P$ by $u_\lambda$. A compatible character means $\bar\vartheta(u_\lambda)=u$ for every $u\in\mu_6$. Both $f(uz)=u^{-1}f(z)$ and $J(uz)=u^{-1}J(z)$, so $S_f(\bar\vartheta)$ and $S_J(\bar\vartheta)$ vanish outside this same finite angle.

## A uniform archimedean inverse on the entire compatible primitive space

There are positive constants independent of the study prime and the exponent such that at every compatible primitive character
$$
 {N\over(\log(2N))^{10}}\ll |S_f(\bar\vartheta)|
                      \ll N\log(2N).                                \tag{2}
$$
In particular the physical first-slot multiplier on this space has absolute value between constant multiples of $\sqrt N/(\log(2N))^{10}$ and $\sqrt N\log(2N)$. This estimate uses the primitive old function itself.

Indeed the shifted $\wp$ expansion of $f(aP)$ has the denominators $(Ma+\lambda b+M\lambda z)^2$, $z\in\mathcal O_K$, with the common factor $(M\lambda/\Omega)^2$. The subtracted constant in the $\wp$ expansion contributes zero. After the finite $a,b$ sum, the two residue classes are independent, with CRT multiplier $\bar\vartheta(M)^{-1}\chi(\lambda)^{-1}$ of absolute value one. The six rotations of a nonzero generator give identical terms on the indicated angle. Since $\mathcal O_K$ is principal, the remaining series is
$$
  L^{(M\lambda)}(1,\xi),\quad
   \xi((z))=\bar\vartheta(z\bmod\lambda)\chi(z)\,\bar z/z
        \quad\big((z,M\lambda)=1\big).                              \tag{3}
$$
The superscript means omission of every Euler factor dividing $M\lambda$; the exact scalar in the sum before the $L$-value has absolute value $M^2 N/|\Omega|^2$. The shape of a hexagonally symmetric lattice cutoff in the $\wp$ series causes no extra constant: the untwisted $z^{-2}$ sum vanishes on each six-unit orbit, and shifting any fixed summation coset moves only a boundary strip whose contribution tends to zero. Radial summation at one agrees with (3) by the estimates below.

For completeness a lower bound near one can here be obtained without assuming a lower bound for a central value. For $\xi$ and for $\xi^2$ the angular exponents on the lattice are nonzero, respectively $-2,-4$. In one residue class modulo $M\lambda$ the error on summing the angular exponential in the disk of radius $\sqrt X$, relative to its area integral divided by the covolume, is $O_M(1+\sqrt{X/N})$. For the cells meeting the boundary count perimeter divided by cell size; inside, the gradient is $O(1/|z|)$, so the total cell error has the same bound, including the bounded number of cells at the origin. Each disk integral of the angular exponential is zero. Summing over at most $M^2N$ cosets gives partial sums $O_M(N+\sqrt{NX})$ in ideal norm up to $X$. For $\xi^2$ retain exactly the same missing prime factors even if its primitive conductor drops. Truncating at $X=N^4$ and applying partial summation to the tail now gives, uniformly for $1\le\sigma\le2$,
$$
 |L^{(M\lambda)}(\sigma,\xi^2)|+|L^{(M\lambda)}(\sigma,\xi)|
      \ll_M\log(2N),\qquad
 |(L^{(M\lambda)})'(\sigma,\xi)|\ll_M(\log(2N))^2.
$$
For the finite sums these bounds just use the count $O(X)$ of ideals and their inverse norms. At $\sigma>1$ the Euler products and $3+4\cos t+\cos(2t)\ge0$ give
$$
 \zeta_K(\sigma)^3 |L^{(M\lambda)}(\sigma,\xi)|^4
                         |L^{(M\lambda)}(\sigma,\xi^2)|\ge1.
$$
The omitted primes only add positive terms from $\zeta_K$. Put $\epsilon=(\log(2N))^{-12}$; the ideal count gives $\zeta_K(1+\epsilon)\ll_K\epsilon^{-1}$. Hence at $1+\epsilon$ the first $L$-value has absolute value $\gg(\log(2N))^{-37/4}$. On going to one the derivative estimate costs $O((\log(2N))^{-10})$, strictly smaller in order. This proves (2) for all sufficiently large $N$, which is the range used below.

## The ten actual factors and the positive diagonal

Form the following algebraic values, using complex conjugation in the indicated complex embedding:
$$
 W_N(v)={1\over\varphi(N)}
    \sum_{\operatorname{cond}\vartheta=N}\vartheta(v)
          |S_f(\bar\vartheta)|^2 |S_J(\bar\vartheta)|^8,\qquad v\in U.
                                                                    \tag{4}
$$
They use all four native $J$ slots and their four opposite point values. No vanishing Euler factor has been inserted at the original inverse first-power character. For Galois over $K$, write $x,y\in U$ for its actions on $P,\bar P$. Then
$$
       \sigma W_N(v)=W_N\big(v(x/y)^5\big),\qquad
       \overline{W_N(v)}=W_N(v^{-1}).                               \tag{5}
$$
Indeed $f,J$ are defined over $K$ and their conjugate functions are fixed by $G_K$. Acting on the character values simply permutes the primitive characters. Each conjugate pair of point sums supplies the factor $\vartheta(x/y)$ with the new character in place of the old. Equation (5) places these numbers in the anticyclotomic quotient of the division fields and records its fifth power. Positivity applies at $v=1$ in the specified complex embedding.

At this diagonal there is an unconditional lower bound and the following upper bound from the fourth moment of the native $J$:
$$
 {N^6\over(\log(2N))^{20}}\ll_p W_N(1)
                             \ll_\varepsilon N^{7-4\Delta+\varepsilon}.
                                                                    \tag{6}
$$
Here $\Delta>0$ is as in the [height comparison](2026-12-09-a-strict-gap-in-the-absolute-heights-of-at-most-five-native-coefficients-at-an-ordinary-prime.md); its argument proves $\sum_{\operatorname{cond}\vartheta=N}|\Theta_J(\vartheta)|^8\ll_\varepsilon N^{2-4\Delta+\varepsilon}$. The logarithmic upper bound of (2) and (1) give the upper bound in (6).

For the lower bound use Parseval on the unit group, with its actual primitive projector:
$$
 {1\over\varphi(N)}\sum_{\operatorname{cond}\vartheta=N}|S_J(\vartheta)|^2
  =\sum_{a\in U}\left|
 J([a]P)-{1\over p}\sum_{d=0}^{p-1}J([a+dN/p]P)\right|^2 .
$$
At $a=1$, $J(P)$ has size $\asymp\sqrt N$ from its simple pole at the origin. The other $p-1$ points tend, modulo permutation, to the nonzero points of the fixed $E[\pi]$, disjoint from the poles $E[\delta]$. Their contributions are $O_p(1)$. Thus the sum is $\gg_p N$ for all large $m$. Jensen's inequality, extended by zero on the imprimitive characters, gives $\varphi(N)^{-1}\sum_{\rm prim}|S_J|^8\gg_p N^4$. Every nonzero summand belongs to the compatible angle, on which (2) applies. This proves (6). In particular no simultaneous nonvanishing conjecture for primitive twists occurs here.

Equivalently let $R_N^{\rm prim}$ denote $R_N$ with only its characters of exact conductor $N$ retained. Parseval and (1) give the actual Gram entry
$$
 W_N(v)=N^5\sum_{a\in U}R_N^{\rm prim}(a)
                                  \overline{R_N^{\rm prim}(va)}.     \tag{7}
$$
The ordering on the right corresponds to the positive character $\vartheta(v)$ in (4). Modulus squared of a Mellin coefficient accounts for $N^5$, not for $N^{10}$. Thus (6) also gives a lower bound $\gg_p N/(\log(2N))^{20}$ for the sum of the squares of the original primitive unit coefficients.

## The precise marked-place divisibility for the unsmoothed correlation

Let $h_p$ be the order of the original trivial-tame ordinary measure at its specified zero. Then for all $v\in U$ and all $m\ge2$,
$$
 h_p\ge4\quad\Longrightarrow\quad W_N(v)\in p^{2m}\mathcal O_{\mathbf C_p}
                    \quad\text{at the marked place}.                \tag{8}
$$
Consequently any one genuine failure at (8) implies finiteness of the usual $p$-primary group. This is a test on the anticyclotomic conjugates of the positive diagonal, with no primitive character division and no dependence on the Kummer roots of an unknown class.

Here is the exact finite operator. Put $F^*(a)=\overline{F([a]P)}$ and $k(a)=e(a^{-1}/N)$ on $U$. Its multiplicative transform is $\bar\tau(\vartheta)=\overline{\tau(\vartheta)}$. At imprimitive characters it vanishes, by summing the $p$ children at the last digit. At primitive ones $\tau(\vartheta)\bar\tau(\vartheta)=N$. The values (4) are the coefficients, with $v$ inverted according to the inverse Fourier convention, of
$$
            R_N * f^* *(J^*)^{*4} * k^{*5} .                         \tag{9}
$$
Indeed its Mellin transform is exactly $|S_f(\bar\vartheta)|^2|S_J(\bar\vartheta)|^8$ by (1). In particular the five complex conjugate point arrays in (9) are the actual conjugate division points, rather than extra copies of their Fourier transforms.

The normalized four-dimensional Kloosterman kernel $N^{-2}k^{*5}$ is integral at $p$. For even $m=2t$, write the inverses of four independent unit variables modulo $p^t$ and sum their last $t$ digits. Each surviving stationary point contributes a multiple of $p^{4t}$. For odd $m=2t+1\ge3$ the phase has the form $x_1+x_2+x_3+x_4+c/(x_1x_2x_3x_4)$ with $c$ a unit. Summing the last $t$ digits restricts the first four variables to critical classes modulo $p^t$ and supplies $p^{4t}$. At a critical class all five entries coincide modulo $p$. The Hessian is a unit multiple of the matrix with diagonal two and all off-diagonal entries one, of determinant five. Thus the remaining four-dimensional Gaussian sum contributes $p^2$ times a root of unity and a sign (a residual linear term only shifts its center). These are exactly the integer powers in $N^2$ at the two parities. This proof applies to all $p>5$.

At the marked place the points $\bar P$ are étale; no unit multiple can reduce to a pole of $f^c$ or of $J$, whose supports are in fixed prime-to-$p$ grids. Hence the five conjugate arrays are integral. Under $h_p\ge4$ all unit entries of the original $R_N$ are integral by the [single native Fourier criterion](2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md). Applying (9) with the normalized kernel proves (8). The conjugate place has the corresponding statement for (4) by (5).

There is a useful limitation at deep levels. Even without assuming $h_p\ge4$, for each fixed sufficiently large ordinary $p$ the original polar decomposition and the opposite-column bound imply
$$
                 \inf_{v\in U}v_p(W_N(v))\ \ge\ 2m-O_p(1).
                                                                    \tag{10}
$$
In fact the primitive part of the original raw array is bounded at the marked place with a constant depending on $p$, also when the full array is unbounded. To verify this from the finite group ring, the analytic part is bounded and its primitive projection subtracts a $p$th of a bounded parent. In the only possibly polar tame component the measure has a bounded analytic part and principal parts of order at most two at the fixed first-power parameter. This uses the known order at least two of the numerator; units and other tame projections are as in the single-coefficient criterion. Write the geometric coefficient of a simple principal part at order $L=p^{m-1}$ in the form $y^j/(1-y^L)$ with fixed $y\in1+p\mathbf Z_p$, $y\ne1$ (the inverse marking gives the same argument). Set $j=j_0+aL/p$, $0\le j_0<L/p$, $0\le a<p$, $h=y^{L/p}$, and $S(h)=1+h+\cdots+h^{p-1}$. Its primitive projection is
$$
 y^{j_0}{p h^a-S(h)\over p(1-h)S(h)} .
$$
The numerator polynomial vanishes at $h=1$, so cancel $1-h$. Near one the only remaining denominators are $p$ and $S(h)$, where $v_p(S(h))=1$. The value and its first derivative with respect to $y$ are bounded uniformly in $m,j$: differentiating $h$ gives $(L/p)h/y$, and $j_0$ is integral. A double principal part is a linear combination of this simple part and its first Euler derivative in $y$, so it obeys the same kind of bound. Coefficients and units from the principal part are fixed at this $p$. On the opposite side $R_N^{\rm prim}$ has valuation $\ge-3m-O_p(1)$ from the original uniform opposite estimate and the $p^{-1}$ parent projection (changing a CM-compatible generator only permutes the parent indices). Now (7) gives (10). Thus the leading slope in this particular primitive Gram entry cannot distinguish the two cases; the exact threshold in (8) retains arithmetic information beyond that slope.

Two changes in the test would lose further information. With only two native $J$ factors the sixth moment with $|S_J|^4$ has an unconditional $p^m$ divisibility by the same proof: the true $D J^2$ is integral already, and $N^{-1}k^{*3}$ is integral by the two-dimensional version with determinant three. Also the original cotangent action converting a transformed $J$ into a bare opposite $J$ introduces a denominator. Indeed $J(z)=(3/2)Z(z)-(\delta/2)Z(\delta z)$ and the opposite transform is $\bar\lambda^{-1}(3/2)(Z(Q)-\delta^{-1}Z(Q/\delta))$. If $d$ represents $\delta$ on $E[\bar\lambda]$, then on the multiplicative character $\vartheta$ the ratio relating the latter to $\bar\lambda^{-1}$ times the bare $J(Q)$ transform is
$$
           {3+\delta\vartheta(d)\over 3-\delta/\vartheta(d)} .
$$
The denominator vanishes at the native inverse first-power value $\vartheta(d)=-1/\delta$ under the marked embedding, since the integer representing the opposite action maps to $-\delta$ in the marked $p$-adic limit. Multiplying by this denominator when simplifying the positive test would therefore alter its original pole condition.

Equations (2), (6) and (8) describe the same primitive subspace and retain the full ten factors in (4). They do not imply that (8) fails for infinitely many study primes. In particular a lower bound for the distinguished positive complex conjugate does not make all its anticyclotomic conjugates positive, and (10) rules out a conclusion based only on their leading marked valuation slope.
