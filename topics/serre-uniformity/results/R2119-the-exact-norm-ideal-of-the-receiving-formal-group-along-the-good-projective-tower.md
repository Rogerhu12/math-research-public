# The exact norm ideal of the receiving formal group along the good projective tower

Let $(E,p)$ be a sufficiently large actual non-CM exceptional pair with good reduction up to twist at $p$, and take the good twist. Write $F_i$ for compatible $p$-adic completions of $K_i=\mathbf Q(\mathbf P E[p^i])$. For **any** admissible receiver $t$, use the actual localized completed point groups
$$
                              B(F)=J_t(F)^\wedge_{\mathfrak m_t}
$$
at the fundamental system, over local fields $F$. Use additive notation for the norm of points. Put $B=B(\mathbf Q_p)$, and write $C$ for the rational line of order $p$.

**Theorem.** The group $B$ has torsion $C$ and free rank one. In $B/C$ the norm image from $F_m$ is exactly
$$
                            p^{\max(0,\lfloor m/2\rfloor-1)}(B/C).          \tag{1}
$$
For $m\ge4$ the full image in $B$ is
$$
                            N_{F_m/\mathbf Q_p} B(F_m)
                                    =p^{\lfloor m/2\rfloor-1} B.           \tag{2}
$$
At levels two and three the norm image is a common free complement of $C$ in $B$. In particular the norm vanishes modulo $p^l$ precisely for $m\ge2l+2$. The odd levels are essential for the lower bound in (1).

## 1. Coordinates, torsion and the trace bounds

Set $n=p+1$. By §1 of [the arbitrary-height theorem](R2119-the-same-residual-classes-lift-to-arbitrarily-high-selmer-levels-after-restriction.md), after a fixed unramified enlargement of $F_1$ of degree prime to $p$ we may assume that it contains the good-model field $\mathbf Q_p(p^{1/n})$. Take the enlarged field Galois over $\mathbf Q_p$, using a finite unramified extension of the rational base. Make the same enlargement throughout and keep the notation $F_i$. The norms down to $\mathbf Q_p$ have unchanged images: the norm for the enlargement is onto on completed points since restriction followed by norm is multiplication by a unit. The torsion remains precisely $C$ by the proof in §2 of [the invariant theorem](R2119-the-full-galois-invariants-of-the-selmer-groups-at-high-projective-levels.md): the enlarged fields still lack $\mu_p$ by their ramification indices $e_i=n p^{i-1}$.

Use the weight
$$
                                   w=n v_p,\qquad w(p)=n
$$
and write $\mathfrak m_i$ for the maximal ideal of $F_i$. The different of $F_{i+1}/F_i$ has integer exponent $e_{i+1}-2$, by the same local calculation in the arbitrary-height theorem. For $b\ge a$ set
$$
                             T_{b/a}=p^{-(b-a)}\operatorname{Tr}_{F_b/F_a}.
$$
The inverse different and transitivity give
$$
                    w(T_{b/a}z)\ge
                   p^{1-a}\left\lfloor p^{a-1} w(z)
                                    -2\sum_{i=1}^{b-a}p^{-i}\right\rfloor. \tag{3}
$$
For an entire ideal the lower bound on its minimum weight is exact: the largest $d$ such that the trace is contained in $\mathfrak m_a^d$ is determined by containment in the inverse different times $\mathfrak m_a^d$. In particular
$$
                T_{2/1}(\mathfrak m_2)=\mathfrak m_1^{-1},\qquad
                T_{2/1}(\mathfrak m_2^2)=\mathcal O_{F_1}.                 \tag{4}
$$

Use an integral coordinate of the height-two formal factor over the good-model field as in [the residual model theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md). Over $F_i$ the completed points are the formal group on $\mathfrak m_i$ since the selected special factor is connected and has no geometric $p$-power points. Normalize the formal logarithm $\log$ to have derivative one. In this coordinate let $d\in F_1^\times$ be the coefficient of a rational tangent basis of this summand. Thus
$$
                                  L(x)=\log(x)/d
$$
is the logarithm in rational coordinates, and $L$ takes point norms to field traces. This follows as well from the uniqueness of the characteristic-zero logarithm with prescribed derivative under transport of the good models.

The parameter of a generator of $C$ has weight one. Indeed it has positive integer weight and its $p-1$ nonzero multiples all have that same weight, whereas the sum of the weights on nonzero $p$-torsion is $n$ by Weierstrass preparation. The tangent basis may be scaled by a rational power of $p$ to have $w(d)=1$. To check the congruence, let $z$ be that parameter of the rational point. Inertia acts in the formal coordinate by semilinear isomorphisms with unit derivative, since the good models and integral projector are transported under Galois. If the derivative for $\sigma$ is $u_\sigma$, then $d=u_\sigma\sigma(d)$ and $z\equiv u_\sigma\sigma(z)\bmod\mathfrak m_1^2$. Thus $\sigma(d/z)/(d/z)$ has residue one. Tame inertia has order $n$ with faithful action on the uniformizer grade, so $w(d)-1$ is divisible by $n$.

We have $L(B)=p\mathbf Z_p$. Indeed in the good-model field of residue field $\mathbf F_p$ we can subtract a multiple of the generator of $C$ to put any rational point in weight at least two. On this ball the logarithm preserves weight since $2/n>1/(p-1)$. Thus the rational logarithm lies in $p\mathbf Z_p$. Conversely prescribe $\log(x)=pd$ over $F_1$ in the injective ball and take the point norm to $\mathbf Q_p$, which gives a generator since $[F_1:\mathbf Q_p]$ is prime to $p$. The kernel of the logarithm consists of torsion by applying a sufficiently high power of $p$. This proves the assertion on $B$.

## 2. Two terms in multiplication by the coefficient prime

For any uniformizer $\pi_1$ of $F_1$, the formal multiplication series has the shape
$$
              [p](X)=A(X^{p^2})+\pi_1^2 B_0(X^p)
                                             \pmod{\mathfrak m_1^3},       \tag{5}
$$
with integral series having zero constant terms and unit linear coefficients. Indeed degrees not divisible by $p$ have coefficients divisible by $p$ by the invariant differential. The coefficient of degree $p$ has weight exactly two: insert the parameter of the rational torsion generator of weight one. The linear term has weight $n+1$, and apart from degree $p$ all other terms have greater weight, since $2p>n+1$. Finally modulo $\mathfrak m_1^2$ we are in characteristic $p$ and $[p](X)$ factors through $X^p$ with the remaining homomorphism of formal groups having zero derivative at the origin. This is a homomorphism from the Frobenius twist by the group law and injectivity of power substitution on formal series. The invariant differential forces its entire derivative to vanish. Thus the surviving powers are multiples of $p^2$, proving (5) by height two. In particular
$$
               w([p]x)\ge\min\{n+w(x),\ 2+p w(x),\ p^2 w(x)\}.             \tag{6}
$$

Let $m=2r+2$. Starting from weight at least $p^{1-m}$ over $F_m$, after $r$ iterations of (6) the weight is at least $1/p$ and after one more it is at least three. Hence $w(\log x)\ge 3-(r+1)n$. Using (3) down to $F_1$,
$$
                      w(\operatorname{Tr}_{F_m/F_1}\log x)
                                    \ge rn+2 .
$$
Dividing by $d$ and tracing to $\mathbf Q_p$ gives
$$
                             L(N_{F_m/\mathbf Q_p} x)
                                      \in p^{r+1}\mathbf Z_p.              \tag{7}
$$
Norm images decrease in the tower, so for $m=2r+1$, $r\ge1$, this gives containment in $p^r\mathbf Z_p$ from level $2r$.

## 3. A point attaining the bound at every odd level

Let $m=2r+1$, $r\ge1$. Choose any uniformizer $\pi_m$ and successively put $\pi_{i-1}=N_{F_i/F_{i-1}}\pi_i$ using ordinary field norms. Each is a uniformizer by total ramification. We need
$$
               w(\pi_i^p/\pi_{i-1}-1)\ge2\quad(2\le i\le m).              \tag{8}
$$
For a generator $\sigma$ at the step and $u_j=\sigma^j(\pi_i)/\pi_i-1$, each $u_j$ has weight at least one by the single break $n(p^{i-1}-1)/(p-1)$ in integer normalization upstairs. Also $\sum_j u_j=\operatorname{Tr}_{F_i/F_{i-1}}(\pi_i)/\pi_i-p$ has weight at least two by the different bound (3), since the trace has integer depth at least $e_{i-1}-1$ downstairs. Expanding the product of $1+u_j$ proves (8). Consequently $\pi_m^{p^{m-i}}/\pi_i$ differs from one by weight at least two for $i=1,2$.

Take $x=\alpha\pi_m$ in the formal group, where $\alpha$ is a Teichmüller unit of $F_1$. We claim that
$$
             [p]^r x=y+\pi_1^2 z+O(w\ge3),\qquad
                  y\in\mathfrak m_1,\quad z\in\mathfrak m_2,              \tag{9}
$$
where the equality is in the ordinary coordinate and the residue of $z/\pi_2$ ranges over all nonzero residues with $\alpha$.

To verify (9), let $Y=[p]^{r-1}x$. Modulo weight at least one, $Y$ is an integral series $f(x^{p^{2r-2}})$ with $f$ over $F_1$, zero constant term and unit linear term. This follows by iterating (5) modulo $\mathfrak m_1$, with $f(X)=X$ when $r=1$. Modulo weight at least three the coefficient ring is still of characteristic $p$. Thus $Y^{p^2}$ agrees to that precision with the series obtained by powering the coefficients of $f$ by $p^2$ and substituting $\alpha^{p^{2r}}\pi_1$, using (8) with $i=1$. Similarly $Y^p$ agrees modulo weight at least one with the series obtained by powering the coefficients by $p$ and substituting $\alpha^{p^{2r-1}}\pi_2$. The error from (8) with $i=2$ is more than sufficient for this second precision. Inserting in (5) gives (9), and the residue of $z/\pi_2$ is a fixed nonzero multiple of the corresponding Frobenius power of the residue of $\alpha$.

By formal subtraction of $y$, and then the logarithm, (9) yields
$$
                p^r\log x=\log y+\pi_1^2 z+O(w\ge3).                      \tag{10}
$$
Indeed formal subtraction changes the small difference by terms of at least its weight plus one. The nonlinear terms of the logarithm on weight at least two have weight at least three by the coefficient bound $v_p(c_i)\ge-v_p(i)$ from its integral derivative.

Apply $T_{m/1}$ to (10), divide by $d$, and trace from $F_1$ to $\mathbf Q_p$. The left side becomes $p^{-r} L(N_{F_m/\mathbf Q_p}x)$. On the right the first term has trace in $p\mathbf Z_p$ by §1. The final error contributes there as well since (3) takes weight at least three to weight at least two. The remaining contribution is
$$
                 \operatorname{Tr}_{F_1/\mathbf Q_p}
                       \left(\frac{\pi_1^2}{d}\,T_{2/1}z\right).           \tag{11}
$$
By (4) the normalized trace induces an isomorphism from $\mathfrak m_2/\mathfrak m_2^2$ to $\mathfrak m_1^{-1}/\mathcal O_{F_1}$, both one-dimensional over the common residue field. Multiplication by $\pi_1^2/d$ then gives all possible nonzero residues in $\mathcal O_{F_1}$. Trace to $\mathbf Q_p$ is nonzero on these residues for a suitable choice, since the ramification degree is prime to $p$ and residue trace is onto. Choose $\alpha$ accordingly. This proves that the logarithmic norm image at $m=2r+1$ contains $p^r$ times a unit. Together with (7) and nesting, this gives (1) also for even levels. Level one follows directly from its prime-to-$p$ degree.

## 4. The torsion coordinate

Let $B^2\subset B$ consist of the rational points of formal weight at least two, including zero. This subgroup is a complement of $C$ by the argument of §1 with the rational torsion generator.

For $x\in\mathfrak m_2$ the conjugates under $\operatorname{Gal}(F_2/F_1)$ agree modulo $\mathfrak m_2^{p+1}$ by the break $n$. Indeed the relative change of a uniformizer has depth $n$ and the action is trivial on the Teichmüller coefficients. Therefore their formal sum agrees with $[p]x$ modulo the same ideal. By (6) this has weight greater than one. So the formal norm to $F_1$ has weight at least two, using integer weights there. The norm from $F_1$ to $\mathbf Q_p$ preserves that bound by integrality of the descent action.

Thus for $m\ge2$ all the norms land in $B^2$. By (1) they fill this complement at $m=2,3$, and at $m\ge4$ they give exactly $p^{\lfloor m/2\rfloor-1}B^2=p^{\lfloor m/2\rfloor-1}B$, proving (2).
