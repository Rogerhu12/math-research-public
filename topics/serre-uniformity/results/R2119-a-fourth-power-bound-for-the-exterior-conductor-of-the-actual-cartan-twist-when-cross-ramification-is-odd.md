# A fourth-power bound for the exterior conductor of the actual Cartan twist when cross-ramification is odd

**Proved.** Let $E/\mathbf Q$ be non-CM and $D\equiv3\bmod4$ a squarefree product of its actual exceptional primes $l>37$, with $\max_{l\mid D}l\le D^{1-\delta}$ for fixed $\delta>0$. Write $K_l$ for the actual Cartan fields. Put
$$
 \begin{aligned}
    \theta&=\prod_{l\mid D,\ (-2/l)=-1}\chi_{K_l},\\
    S&=\{r\mid D:r\text{ prime},\ r\mid\operatorname{cond}(\theta)\},\\
    \theta_0&=\theta\prod_{r\in S}\chi_{r^*},\qquad
                         r^*=(-1/r)r,\qquad B=\operatorname{cond}(\theta_0).
 \end{aligned}
$$
Then for every $\epsilon>0$
$$
     \#\{r\in S:r\equiv3\bmod4\}\ \text{odd}
                      \quad\Longrightarrow\quad
                  B\gg_{\delta,\epsilon} D^{1/4-\epsilon}.         \tag{1}
$$
This uses the discriminant of the product after cancellations and after removing all primes of the selected level. Since $K_l$ is unramified at $l$, the parity is equivalently the parity of the number of ordered pairs $(l,r)$ of distinct primes of $D$ with $(-2/l)=-1$, $r\equiv3\bmod4$, $r$ ramified in $K_l$.

For example take two such exceptional primes $p\equiv5\bmod8$ and $q\equiv3\bmod8$, each at least a fixed positive power of the other. If $q$ ramifies in $K_p$ then
$$
                        |D_{K_p}|/q\gg_{\delta,\epsilon}
                                                   (pq)^{1/4-\epsilon}.
$$
Here one takes $\delta$ from the balance of the two primes. In particular $K_p=\mathbf Q(\sqrt{-q})$ is excluded in this range. For $q\equiv7\bmod8$ instead, the same bound for the stripped product conductor applies to $\chi_{K_p}\chi_{K_q}$ when $q$ ramifies in $K_p$. Neither case requires a restriction on poles.

## 1. The actual positive sign

By [the balanced product theorem](R2119-simultaneous-cm-rotation-orders-on-every-balanced-set-of-exceptional-primes-and-a-rational-rank-obstruction.md), the twist by $\theta$ of the level-$D^2$ canonical CM quotient has rational rank at least its dimension. The quadratic character $\theta_0$ is prime to $D$. Over $k=\mathbf Q(\sqrt{-D})$ the pullback of each $\chi_{r^*}$ in the definition of $\theta_0$ is an ordinary class character. Indeed away from $r$ it is unramified, and at $r$ the restriction of the ramified quadratic to the ramified quadratic extension is unramified or trivial by the two ramified square classes at an odd prime. Thus twisting by these characters permutes the ordinary class twists of the canonical inducing character. Every form $f_\lambda$ in the orbit consequently satisfies
$$
                           L(f_\lambda\otimes\theta_0,1)=0 .       \tag{2}
$$
Indeed the rational rank gives a nonzero finite Selmer class at each coefficient embedding by Kummer. The application of Nekovář's Theorem B(c) in [the quarter-power binary theorem, §4](R2119-the-original-binary-sign-alone-in-a-quarter-power-window-without-restricting-the-cartan-field.md) applies equally to these CM weight-two forms with the rational quadratic twist: the central character is trivial and one may take a good auxiliary prime split completely in the inducing and coefficient fields, so the two inertia characters are unramified and cyclotomic in Tate normalization. Hence the central values for $\theta$ vanish, giving (2) by permutation.

The canonical sign is $(2/D)$ by S. D. Miller and T. Yang, [*Non-vanishing of the Central Derivative of Canonical Hecke L-functions*, §2 (2000)](https://sites.math.rutgers.edu/~sdmiller/milleryang/milleryang.pdf). Twisting by $\theta_0$ multiplies it by $\theta_0(-1)$: at primes dividing $D$ the unramified twist sees conductor exponent two and at primes of $B$ the inverse unramified pair gives the local character on $-1$ by duality. Since $\theta(-1)=(-2/D)=-(2/D)$, the sign in (2) is exactly
$$
                   -\prod_{r\in S}(-1/r).
$$
It is therefore positive in (1).

## 2. A uniform short-twist calculation for composite discriminants

We show that the average in (2) is nonzero for $B\le D^{1/4-\epsilon}$ in positive sign for all sufficiently large $D$. We give details of the extension of the quarter-power argument to the squarefree modulus $D$ and its ordinary class group. The twist has level $(DB)^2$ since the conductors are coprime. Splitting the Mellin integral at the Fricke fixed height, halving the central value, and averaging over all ordinary class twists gives just the principal ideals. Their generators $\beta=(x+y\sqrt{-D})/2$ have $x\equiv y\bmod2$, with both signs counted with factor $1/2$. The summand before that factor is
$$
     \frac{\beta}{N\beta}\left(\frac{x/2}{D}\right)
            \theta_0(N\beta)\exp(-2\pi N\beta/(DB)).
$$
The Jacobi symbol at $x/2$ uses the inverse of two. It is precisely the canonical finite multiplier, with zero for generators not prime to the conductor. The real generators give
$$
 \sum_{n\ge1,\ (n,B)=1}\frac{\chi_{-D}(n)}n e^{-2\pi n^2/(DB)}
                       =L^{(B)}(1,\chi_{-D})+O(D^{-c})             \tag{3}
$$
for an absolute $c>0$, where the superscript deletes the indicated factors. This follows as in (4) of the quarter-power theorem by the Burgess bound with parameter two for primitive characters modulo squarefree $D$ above length $D^{.43}$, inclusion-exclusion through divisors $D^{.02}$, and partial summation above $D^{.45}$. For larger inclusion-exclusion divisors the harmonic factor saves $D^{-.02}$ up to $D^{o(1)}$, and for $n\le D^{.45}$ replacing the exponential by one costs $O(D^{-.1})$. The tail beyond $D^{10}$ is harmless by periodicity of the character with the deleted coprimality condition. The main term is $\gg_\alpha D^{-\alpha}$ for all $\alpha>0$ by Siegel's theorem and the Euler factors.

Write $b$ for the odd part of $B$, $Q=32b$. In the nonreal sum the remaining multiplier apart from the Jacobi symbol $(x/D)$ and a constant of unit magnitude is
$$
                  G(x,y)=g_2(x,y)\left(\frac{x^2+D y^2}{b}\right),
$$
where $|g_2|\le1$ and it has period 32 in both variables. This accounts for integrality and the possible two-part of $\theta_0$. The correlation estimate (5) of the quarter-power theorem applies without modification:
$$
 \sum_{x\bmod Q}|G_c(x)|^2\ll QD^{o(1)}M,\qquad
       G_c(x)=\sum_{0<|y|\ll Y}c_yG(x,y),\quad
       M=Y+Y^2/\sqrt b,\quad |c_y|\le1.                             \tag{4}
$$
Indeed $D$ is a unit at every odd prime of $b$, which is the only condition needed there. The complete quartic correlations save the square root away from primes dividing $y^2-z^2$, and counting roots of $z^2=y^2\bmod a$ for $a\mid b$ gives (4).

Take smooth dyadic scales $X\asymp\sqrt{x^2+D y^2}$ with $\sqrt D\ll X\ll \sqrt{DB}\,D^\eta$, and $Y=X/\sqrt D\gg1$, for arbitrarily small fixed $\eta>0$. The tail is exponentially small. The factor $\beta/N\beta$ and the exponential together give $X^{-1}$ times a smooth weight in $x/X,y/Y$ on the annulus with uniformly bounded derivatives. Set
$$
              L=\lfloor D^{1/4}\rfloor,\qquad U=\lfloor X/(QL)\rfloor .
$$
Translate by $Quv$ with $1\le u\le U,\ (u,D)=1,\ 1\le v\le L$. There are $U D^{-o(1)}$ or more admissible $u$, by inclusion-exclusion and $U\gg D^\epsilon$. As in §3 of the quarter-power theorem, Fourier series on a fixed enlarged box separate the smooth weight in the four variables $x/X,y/Y,u/U,v/L$ with bounded total coefficient mass, since $QUL/X\le1$. The $x=0$ term after the shift costs $O(Y/X)$. For the other terms set
$$
 I(z)=\sum_{\substack{0<|x|\ll X,\ 1\le u\le U,\ (u,D)=1\\
                          x/(Qu)=z\bmod D}} |G_c(x)|.
$$
Then $\sum I\ll XU\sqrt M D^{o(1)}$ and $\sum I^2\ll XUM D^{o(1)}$. The first follows by (4) since $X\gg Q$. For the second, $XU\ll D^{3/4+2\eta}$, so a collision implies $xu'=x'u$ as integers. Charging pairs to the squared weights uses $\sum_{u\le U}U\gcd(x,u)/u\le U\tau(|x|)(1+\log U)$ for each $x$, then (4). No inversion of $x$ modulo $D$ is made.

For the remaining fourth moment and arbitrary $|a_v|\le1$ we have
$$
        \sum_{z\bmod D}\left|\sum_{v\le L} a_v
                 \left(\frac{z+v}{D}\right)\right|^4
                      \ll D^{o(1)}(DL^2+\sqrt D L^4).              \tag{5}
$$
Indeed tuples paired over the integers cost $O(DL^2)$. In every other tuple choose an index occurring just once, say $v_1$. By CRT and the quadratic Weil bound the complete sum costs at most
$$
       D^{1/2+o(1)}
                  \gcd\left(D,\prod_{j=2}^4(v_1-v_j)\right)^{1/2},
$$
since the root at $-v_1$ is simple at the other primes. Majorize the gcd factor by the sum of $\sqrt{d_2 d_3 d_4}$ over pairwise coprime $d_j$ with product dividing $D$ and $d_j\mid v_1-v_j$. For fixed $v_1$ the number of choices of each $v_j\ne v_1$ is $O(L/d_j)$, with no additive term because equality is excluded. Summation gives $O(L^4D^{o(1)})$ for the gcd weights. This proves (5).

Hölder with the first and second moments of $I$ and (5), after factoring out $(Qu/D)$, gives for the normalized scale
$$
       \ll D^{o(1)}\frac{D^{3/16}Q^{1/4}\sqrt M}{\sqrt X}
               \ll D^{-1/16+\eta/2+o(1)}B^{1/4}.
$$
Here $Y/\sqrt b\ll D^\eta$. Taking $\eta$ sufficiently small relative to $\epsilon$ proves power saving even after summing the scales. The real term (3) cannot be canceled, contradicting (2). This proves (1) and its stated specializations. The estimates use D. A. Burgess, [*On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524), and A. Weil, *On some exponential sums* (1948).
