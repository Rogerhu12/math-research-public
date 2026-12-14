# R4579 — A Deuring polynomial clears the actual inert Fermat logarithms with a uniform bound on every external denominator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-deuring-polynomial-clears-the-actual-inert-fermat-logarithms-with-a-uniform-bound-on-every-external-denominator.md)。以下保留全部证明正文。

# A Deuring polynomial clears the actual inert Fermat logarithms with a uniform bound on every external denominator

Let $q=19,37$ and let $p$ be a sufficiently large inert prime for $K=\mathbf Q(\sqrt{-3})$. Use the genuine differential $\alpha=\mathcal H_{q,p}\,dQ/(p\delta Q)$, $\delta=\sqrt{-3}$, on the fixed source $X$ of the [proper trace](../notes/2026-12-14-a-single-fixed-proper-modular-parametrization-traces-the-true-inert-fermat-differential-to-its-original-rubin-derivative.md). Put $\xi=x\,dx/(2y)$ on $E=X_0(27)$, and use the fixed test $\nu=\sum_{d=1,q,q^2}e_d\pi_d^*\xi$ on $X$, including the three original weights. The target proper class is $\lambda[\omega]$ with
$$
 \lambda=-\frac{288\deg\Phi}{q c_M}\frac{\log_p\gamma}{p^2\delta^2}B'_q(0).
$$
We give a finite algebraic logarithm for this scalar at each precision, controlling both the rational coefficients of the logarithms and their algebraic arguments. Throughout, constants indexed by $q$ depend only on the two fixed curves, the true old level and the fixed choices on that level.

Take $m=(p-1)/2$ and any $H\ge2$. Put $s=H-\lfloor\log_p H\rfloor-1$ and $k=2(p+1)(H-1+\lceil H/(p^2-1)\rceil)+s$. There exist a positive integer $D$, an element $\Theta\in K^\times$ of norm one, and a $p$-adic scalar $L$ with
$$
   p\delta L=D^{-1}\log_p\Theta,\qquad
   v_p(\lambda-L)\ge H-O_q(\log_p(H+1)+1).                           \tag{1}
$$
They can be taken directly from the first $O_q(mk)$ Fourier indices of the genuinely depleted input. The prime and height bounds are
$$
 \begin{split}
 &\ell\mid D\quad\Longrightarrow\quad \ell\mid C_q
                 \ \text{or}\ \ell\le \max(2m,C_q k+C_q),\\
 & v_p(D)\le\lfloor\log_p(C_q k+C_q)\rfloor,\qquad
              \log D\ll_q mk,\\
 & \operatorname{supp}(\Theta)\ \text{lies above split primes }
                 \ell\le C_q mk+C_q,\qquad
   \log(2+h(\Theta))\ll_q mk+\log(mk+2).
 \end{split}                                                         \tag{2}
$$
Here $h$ in the last line is the absolute **logarithmic** height. The normalized rational logarithmic coefficients before exponentiation have a substantially smaller budget than the logarithmic height of their product. The only denominator in the construction admitting a prime greater than $\max(C_q,p)$ is the elementary primitive-integration factor $\operatorname{lcm}(1,\ldots,C_q k+C_q)$. In fact $\operatorname{lcm}(1,\ldots,2m)^3/D'_m(r)$ is an algebraic integer simultaneously at every root of the Deuring polynomial used below. The coefficient bounds in (2) cost only a constant per Fourier index over all finite and infinite places together. The result concerns the same old trace as the [Fricke descent](../notes/2026-12-14-the-full-marked-inert-fermat-differential-descends-through-an-old-fricke-correspondence-before-the-lang-trace.md).

## One denominator for the inverse derivative at every supersingular root

On the Legendre line choose the cusp labelling with the distinguished input cusp above $t=\infty$. The Deuring polynomial is
$$
 D_m(t)=\sum_{i=0}^{m}\binom mi^2t^i
        =(1-t)^m P_m\!\left(\frac{1+t}{1-t}\right),
$$
with $P_m$ the Legendre polynomial normalized by $P_m(1)=1$. At $p$, its reduction cuts out precisely the supersingular points. Indeed up to sign it is the coefficient of $x^{p-1}$ in $(x(x-1)(x-t))^{(p-1)/2}$, the Hasse coefficient. Its endpoint values are $1,\binom{2m}m$, and the leading coefficient is one. These are $p$-units. The hypergeometric differential equation
$$ t(1-t)D_m''+(1+(2m-1)t)D_m'-m^2D_m=0 $$
excludes a multiple root away from the endpoints: at the lowest nonzero order $j\ge2$ one has $j(j-1)\ne0$ since $j\le m<p$. Permuting the labels to choose the cusp at infinity preserves the description by the Legendre Hasse coefficient.

For every characteristic-zero root $r$, put $x_r=(1+r)/(1-r)$ and define
$$
 W_{m-1}(x)=\frac12\int_{-1}^1\frac{P_m(x)-P_m(y)}{x-y}\,dy,\qquad
 R_m(t)=(1-t)^m W_{m-1}((1+t)/(1-t)).
$$
These polynomials have common coefficient denominator dividing $2^m\operatorname{lcm}(1,\ldots,m)$ and coefficient house $\exp(O(m))$ (enlarging the absolute exponential constant for the substitutions). The first assertion follows by expanding the integral term by term and using the binomial expression for $P_m$. The second follows by the same formula and the triangle inequality. One has the characteristic-zero identity
$$
                        D'_m(r)^{-1}=\frac{-2rR_m(r)}{(1-r)^{2m}}.      \tag{3}
$$
In fact, off $[-1,1]$, let $Q_m(x)=\frac12\int_{-1}^1 P_m(y)/(x-y)\,dy$. It equals $P_mQ_0-W_{m-1}$. The Legendre operator $\partial_x(1-x^2)\partial_x$ acts on $(x-y)^{-1}$ in the same way as the corresponding $y$ operator, so integration by parts shows that $Q_m$ solves the same equation as $P_m$. Its Wronskian satisfies $(1-x^2)(P_mQ_m'-P_m'Q_m)=1$, the constant following at $x=1$ from $P_m(1)=1$ and $Q_0=\frac12\log((x+1)/(x-1))$. Substitution and differentiation give (3).

In fact a single much smaller integer clears all the inverse derivatives. Write $L_{2m}=\operatorname{lcm}(1,\ldots,2m)$. Then
$$
                  L_{2m}^3/D'_m(r)\text{ is an algebraic integer
                  at every characteristic-zero root }r.                 \tag{4}
$$
Let $\ell$ be any rational prime. All $r$ are algebraic units since $D_m$ is monic with constant term one. For odd $\ell$ at a place where $1-r$ is a unit, (3) proves (4) with only one factor $L_{2m}$. At $\ell=2$ all roots reduce to one, since the squares of the binomial coefficients give $(1+t)^m$ in characteristic two.

Suppose now that $v_\ell(1-r)>0$. Then $\ell\mid D_m(1)=\binom{2m}{m}$, hence $\ell\le2m$. The field generated locally by $r$ has degree at most $m$, so $v_\ell(1-r)\ge1/m$. Use the independent solution at $t=1$ of the same hypergeometric equation,
$$
 Y(t)=(1-t)^{2m+1} H_m(1-t),\qquad
 H_m(z)=\sum_{n\ge0}\frac{\binom{m+n}{n}^2}{\binom{2m+1+n}{n}}z^n .
$$
Substitution verifies the differential equation. The Wronskian $t(D_mY'-D_m'Y)/(1-t)^{2m}$ is constant, equal at $t=1$ to $-(2m+1)D_m(1)$. Therefore
$$
               D'_m(r)^{-1}=\frac{r(1-r)H_m(1-r)}{(2m+1)D_m(1)} .
$$
The $\ell$-valuation of the $n$th term of $H_m(1-r)$ is at least $n/m-\log_\ell(2m+1+n)$ by the base-$\ell$ carry formula for the denominator binomial. This tends to infinity and is at least $-\log_\ell(2m+1)$, since $\log_\ell(1+n/(2m+1))\le n/m$. Thus evaluation of the Wronskian at $r$ is legitimate on the convergent open $\ell$-adic disc. Here $2m+1=p$ is prime to $\ell$, and $v_\ell D_m(1)\le\lfloor\log_\ell(2m)\rfloor$. The upward rounding of $\log_\ell(2m+1)$ is at most $2\lfloor\log_\ell(2m)\rfloor$ for these primes. This proves (4). At $p$ one may alternatively use simplicity of the Hasse roots directly. In addition $D_m(1)/(1-r)$ is an algebraic integer, by factorization of the monic polynomial. Both $D_m(1)$ and $L_{2m}^3$ have logarithm $O(m)$.

## Project the genuine logarithmic coefficients on the fixed modular curve

Add full level two at the input, writing $X'$ for the connected modular curve so obtained, with its distinguished rational Tate cusp $c$. Divide all eventual residue sums by the fixed degree $[X':X]$. The map $t:X'\to X(2)$ has fixed degree $a$ and is étale over $t(1-t)\ne0$ at finite $t$, away from fixed old primes. The full level two kills the effective elliptic stabilizers, and the remaining cyclic level is finite étale there. All the old operations are retained by pulling back $\alpha$ and $\nu$; below the same letters denote their pullbacks. By Manin–Drinfeld there is a fixed rational modular unit $v$ and a fixed positive integer $b$ with
$$
           \operatorname{div}(v)=b(t^*(\infty)-a c).
$$
One may take its leading Tate coefficient rational and nonzero: the divisor and $c$ are rational, and a geometrically principal rational divisor admits such a rational function by scalar descent. Set
$$        V=D_m(t)^b v^m,\qquad U=abmk. $$
Its only pole is $c$, of order $abm$, and its zeros are exactly the lifts of the distinct roots, of order $b$. All cusps lie away from these roots in characteristic zero and at $p$.

We use a rational Fourier projection $\Pi_U$ to $H^0(X',\Omega(Uc))$ that is integral outside a fixed set and is the identity on that space. Here and below a fixed enlargement of the jet by $O_q(1)$ is allowed. For details choose a rational modular function $v_0$ with unique pole of fixed order $d_0$ at $c$, with leading coefficient one. For each residue class modulo $d_0$ choose a differential with maximally high vanishing order in that class among the differentials regular off $c$, and with leading coefficient one. These finitely many choices exist by Riemann–Roch; their multiples by $v_0^j$, $j\ge0$, give a basis by successive removal of pole terms. In the local variable $u=v_0^{-1/d_0}$ their expansions are fixed Laurent series, and $v_0^j=u^{-d_0j}$. Grouping powers modulo $d_0$ turns projection into inversion of a *fixed* Laurent series matrix over $\mathbf Q((u^{d_0}))$ and truncation to the admissible powers. The leading term determinant is nonzero by the distinct leading residue classes. This uses only Fourier terms through a fixed order after multiplying by the polar input factor. The matrix, its inverse and the two fixed local coordinate substitutions have positive complex convergence radii and coefficients of denominator dividing $C_q^{O_q(n+1)}$ to index $n$: the fixed modular functions and differentials extend on a model away from finitely many primes; at the remaining primes they have positive local radii at the Tate cusp, using their fixed rational expressions and an integral Tate parameter. Inversion of a series with nonzero constant preserves these bounds after removing a fixed Laurent shift. Thus the rational entries of $\Pi_U$ have common denominator $C_q^{O_q(U+1)}$ and house $\exp(O_q(U+1))$. At all sufficiently large $p$ the construction is integral and commutes with reduction to every precision.

Use the actual finite approximation
$$
                         \widetilde\alpha_H=\Pi_U(V^k\alpha)/V^k .       \tag{5}
$$
Its coefficients are finite linear combinations of the actual first $O_q(mk)$ Tate coefficients, including the fixed cusp width. Its pole order above each Deuring root is at most $bk$. It approximates $\alpha$ on the ordinary completion modulo $p^s$. To verify this last assertion use the [linear-pole harmonic approximation](../notes/2026-12-14-linear-pole-growth-at-all-precisions-for-the-actual-inert-fermat-differential-by-two-ended-logarithmic-interpolation.md) as a witness. Its poles have order at most $k-s$ at simple Hasse lifts. In the unramified coordinate at such a lift, $V$ lies in the ideal generated by that coordinate and $p$. Multiplication by $V^k$ therefore makes the differential regular modulo $p^s$. This gives a section of $\Omega(Uc)$ on the whole reduction modulo $p^s$. It lifts integrally since $H^1(X',\Omega(Uc))=0$ for $U>0$ also on the smooth special fibre. Its cusp jet agrees with the one used in (5); the integral projection fixes it modulo $p^s$. Off the reduced roots, division back by $V^k$ preserves this congruence, including the regularized expression at $c$. All $q$-degeneracies in the fixed test are prime to $p$ and map supersingular moduli to supersingular moduli. At the new root discs the pulled-back test is regular, as its poles are at cusps.

For $L$ take the signed anchored residue sum of $\widetilde\alpha_H$ against primitives of $\nu$, as in the [fixed second-kind pairing](../notes/2026-12-14-half-loss-for-a-fixed-second-kind-fermat-primitive-and-rational-residue-approximants-to-the-entire-original-inert-derivative.md), with the sign giving $[\lambda\omega]$ and the degree normalization above. At each root choose primitive constant zero in $t-r$ and include all the fixed cusp principal parts. Each rational coefficient input gives a rational output by Galois invariance. For the true residue-free $\alpha$ the constants on the ends are immaterial. For the finite approximants the indicated constants must be used. The difference of consecutive (5) has Laurent coefficients divisible by $p^s$ at each root and pole order $O_q(k_{H+1})$. Since all roots are distinct there, this follows either from the integral section after clearing the common denominator, or from the boundary Gauss norm in the integral root coordinate. Integrating the regular test costs at most $\lfloor\log_p(O_q(k_{H+1})+1)\rfloor$ digits. The anchored sums converge to the original one: the ordinary congruences with linear pole growth give convergence on a common slightly thinner annulus for fixed $p$, or one can sum the same coefficient estimates on the tails. This proves the accuracy in (1).

## External places and the size of the single algebraic argument

We detail simultaneous denominator bounds, since integrality at the study place alone gives no restriction on the other places. Before taking residues, the rational coefficients of the numerator in (5) for each individual Tate input have common denominator $C_q^{O_q(U+1)}$ and logarithmic house $O_q(U+1)$. This follows from the projection just constructed: on a fixed small complex Tate circle the logarithmic norm of the Laurent-normalized $D_m(t)$ is $O_q(m)$, and at good finite places $D_m$ is monic integral. Taking the indicated powers and using Cauchy's estimate gives the bound. The fixed factors $v,v_0$ use the same estimates.

At a point above $t=r$, use $z=t-r$. For each fixed input index, the numerator differential divided by $dt$, multiplied by $v^{-mk}$, and the fixed test $\nu/dt$, have Taylor coefficients to order $j$ with possible simultaneous losses
$$
                C_q^{O_q(U+j+1)},\qquad
                (1-r)^{-O_q(j+1)},\qquad r^{-O_q(j+1)} .                \tag{6}
$$
The bounded exponent at $j=0$ is important. The variable-length products in the numerator consist of powers of $v_0$ and $v^{-1}$. Both are regular above the whole finite $t$-line: their only possible poles lie above $t=\infty$. Fixed multiples are therefore integral over $\mathbf Z[t]$, since they are integral over $\mathbf Q[t]$ and one can clear the fixed denominators in their monic equations by scaling. They cost no factor $t$ or $1-t$ in degree zero. Each basis term has just one fixed differential divided by $dt$; the test is fixed as well.

For detail at positive Taylor orders, use the fixed finite étale algebra over $\mathbf Q[t,t^{-1},(1-t)^{-1}]$. Taylor expansion along $t\mapsto t+z$ lifts uniquely. For finitely many fixed generators, the degree-$j$ entries have denominator bounds $C_q^{O_q(j+1)}[t(1-t)]^{-O_q(j+1)}$ over the integral affine $t$-line. To see this, present the étale algebra locally by Jacobian-invertible equations and solve them by implicit power series. After solving the linear part once, each further product term either has positive $z$-degree or involves at least two positive-order terms. Hence the number of fixed inverse-Jacobian and presentation factors is $O_q(j+1)$. The same global estimate follows by using the fixed projective module over the base: this localized polynomial ring over $\mathbf Q$ is a principal ideal domain, so choose a fixed basis, write the multiplication and lifted étale equations in its matrices, and clear the finitely many constants, $t$ and $1-t$ in these matrices and the basis generators. Equivalently the horizontal poles can be bounded by taking divided derivatives in cusp Puiseux coordinates; only $0,1,\infty$ are branch values. For the variable-length integral factors, at order $i\ge1$ the exponent $O_q(i+1)$ is $O_q(i)$, whereas at order zero the preceding integrality removes it completely. Multiplying $O_q(U+1)$ factors therefore costs $O_q(j+1)$ powers of $1-r$ and $r$ altogether in order $j$, and $O_q(U+j+1)$ powers of a fixed integer. This proves (6).

In the factor $D_m(r+z)^{-bk}$, write $D_m(r+z)=zD'_m(r)(1+\cdots)$. The total inverse-derivative exponent in a residue is at most $2bk+O_q(1)$. All divided coefficients of $D_m$ are integral. Use (4) to clear this loss for every root by $L_{2m}^{O_q(k)}$, and clear (6) by $C_q^{O_q(U)}D_m(1)^{O_q(k)}$. All integrations use one common factor $\operatorname{lcm}(1,\ldots,bk+C_q)$. At the cusps only fixed-order Taylor terms enter from the test poles. At $t=1$ inverse powers of $D_m$ cost at most $D_m(1)^{bk+O_q(1)}$; at $t=0$ its constant term is one, and at infinity its leading coefficient is one. Changes of fixed cusp parameter cost only fixed primes. Summing the conjugate residues adds no denominator. This proves the assertions about $D$ in (2), including the stated study-place bound.

For the complex house use $x=(1+t)/(1-t)$, so all roots $x_r$ of $P_m$ are in $(-1,1)$ by Legendre orthogonality. For an individual rational input let $\eta=P_m(x)^{bk}\widetilde\alpha_H$. All its poles lie over $x=\infty$: (5) has poles only over the roots, at most $bk$ there, and is regular at all cusps. The function $(x^2-1)^c\eta/dx$ is holomorphic above $|x|\le2$ for a fixed $c$, since the only possible finite ramification values are $\pm1$. On $|x|=2$, the variable $t$ stays in a fixed compact set away from $0,1,\infty$. In (5) the factor $P_m^{bk}/D_m^{bk}$ there is exactly $(1-t)^{-mbk}$. All fixed basis-function and modular-unit factors, and the rational coefficients of the input projection, thus give a bound $\exp(O_q(U+1))$ on that circle. The maximum principle on its preimage gives this bound throughout the closed disc for the regular function. The fixed test admits the same estimate with a fixed pole-clearing power and a constant independent of $m,k$.

For clarity, $|P_m|\le1$ on $[-1,1]$ (for instance from the classical elementary Legendre integral), so Markov's polynomial inequality gives $\sup|P_m^{(j)}|\le m^{2j}$ by induction. Since $|P_m(\pm1)|=1$, the distance from any $x_r$ to either endpoint is at least $m^{-2}$. The integral formula for $W_{m-1}$ gives $|W_{m-1}(x_r)|\le m^2$ by the mean value theorem, and the Wronskian gives $|1/P'_m(x_r)|\le m^2$. On the circle $|x-x_r|=c_1m^{-7}$ with a sufficiently small fixed positive $c_1$, Taylor's formula consequently bounds
$$
 \left|\frac{P_m(x)}{P'_m(x_r)(x-x_r)}-1\right|\le\tfrac12 .
$$
Each such disc avoids the two branch values. There are no branch ambiguities on an individual lifted sheet, and the test primitive with zero constant has a polynomial bound there from the fixed test and the distance to $\pm1$. Changing the parameter used for the expansion does not alter the zero constant at the same point. On these circles dividing by $P_m(x)^{bk}$ costs only $\exp(O_q(k\log(m+2)))$. Cauchy's residue estimate, followed by summation over $O_q(m)$ points, gives logarithmic house $O_q(U+k\log(m+2))=O_q(mk)$ for the full rational row. The fixed cusp contributions satisfy the same estimate directly in their cusp frames, with $D_m(1)$ and the two unit leading coefficients as above. Combining with the proved common denominator gives $\exp(O_q(mk))$ for the integer exponents.

Finally each actual coefficient of $p\delta\alpha$ is, up to a fixed rational denominator, an integral sum of $\log_p(b_0\bar a_0/(\bar b_0a_0))$ over the genuinely marked lattice pairs, as in formula (5) of the [two-branch construction](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md). Their two norms are $O_q(U+1)$, their number per coefficient is polynomial in $U+1$, and their individual logarithmic heights are $O_q(\log(U+2))$. Inert or ramified primes are fixed by conjugation and do not occur in their norm-one divisors. Clearing the rational exponents therefore gives precisely the claimed $\Theta$, including the last bound of (2). In particular $\lambda=0$ would force
$$
 v_p(\Theta^{p+1}-1)\ge H+1+v_p(D)-O_q(\log_p(H+1)+1)
$$
at all sufficiently large $H$, interpreting the left side as infinite when appropriate. The current height estimate is compatible with that divisibility. The sharp question is whether the particular original logarithmic coefficients violate it for infinitely many study primes.
