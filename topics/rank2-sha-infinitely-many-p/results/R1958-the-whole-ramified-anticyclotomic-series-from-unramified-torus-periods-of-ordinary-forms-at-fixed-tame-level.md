# R1958 — The whole ramified anticyclotomic series from unramified torus periods of ordinary forms at fixed tame level

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-whole-ramified-anticyclotomic-series-from-unramified-torus-periods-of-ordinary-forms-at-fixed-tame-level.md)。以下保留全部证明正文。

# The whole ramified anticyclotomic series from unramified torus periods of ordinary forms at fixed tame level

Let $E=389\mathrm a1$, with the sufficiently large ordinary primes and the ramified field $F=\mathbf Q(\delta)$ of [the quadratic moment](../notes/2026-12-11-the-ramified-anticyclotomic-quadratic-moment-of-the-fixed-curve-of-conductor-389.md), $\delta^2=-p$. Write $\lambda=(1+\delta)/(1-\delta)$, choose $\sigma=[1+\delta]$, and use the fixed integral normalization of the weight-two Brandt function $\phi$ and ordinary root $\alpha$ of that note. Write $\Theta(Y)\in\mathbf Z_p[[Y]]$ for its ordinary edge distribution on the anticyclotomic group. Put
$$
 d_n=(p-1)p^{n-1},\qquad m_n=d_n/2\quad(n\ge1).
$$
For each $n$ there is a single ordinary newform $g_n$ of weight $d_n+2$, trivial character and level $389$ in this ordinary packet. We normalize its actual integral quaternionic coefficient form to precision $p^n$ on the lattice of symmetric **multilinear** forms. For every $|j|\le m_n$ the genuine finite-conductor-one torus period $T_{n,j}$ for the character $\eta^j$ defined in [the unramified angle comparison](../notes/2026-12-11-three-unramified-torus-periods-on-one-ordinary-form-of-weight-p-plus-one-detecting-the-ramified-quadratic-moment.md) satisfies
$$
          T_{n,j}\equiv\Theta(\lambda^{-j}-1)\pmod {p^nO_{F,\mathfrak p}}. \tag{1}
$$
The normalization at $n=1$ here is the boundary-measure normalization, which uses $\alpha^{-1}$ times the residual polynomial of that earlier note.

In particular these periods recover the original *characteristic-zero* quadratic coefficient, even when it has positive valuation. For example for $n=4k+4$, $j=p^k$ and $X_k=\lambda^{-p^k}-1$,
$$
              [Y^2]\Theta=\lim_{k\to\infty} T_{4k+4,p^k}/X_k^2 .      \tag{2}
$$
The construction uses a fixed study prime in each limit. It gives criteria for the weaker whole-primary finiteness target without requiring the first finite-layer coefficient to be a unit.

## The integral measure on all directions at a vertex

At a framed vertex $x$ of the $p$-adic tree of the fixed definite quaternion algebra, a length-$s$ nonbacktracking path $x=z_0,z_1,\ldots,z_s$ specifies a clopen cylinder in its boundary $\mathbf P^1(\mathbf Z_p)$. Define its mass for $s\ge1$ to be
$$
 \mu_x([z_1,\ldots,z_s])
       =\alpha^{-s}\big(\phi(z_s)-\alpha^{-1}\phi(z_{s-1})\big).       \tag{3}
$$
Write all vertices with their projections to the fixed level-$389$ Brandt set when evaluating $\phi$. The sum over the $p$ successors of the ordered edge gives $\alpha$ times its value because $a_p=\alpha+p/\alpha$. Thus (3) is a bounded integral measure; all powers of $\alpha$ are units. In particular the total mass is $(1-\alpha^{-2})\phi(x)$, the sum over the $p+1$ first edges. No division by that mass is used. Coprime Hecke correspondences commute with these cylinders. Frame changes at $p$ transform the directions by their projective action, including their multiplicity above any given vertex of the finite Brandt set.

Let $V_n$ be the integral lattice of symmetric $\mathbf Z_p$-multilinear forms on $d_n$ vector arguments from $\mathbf Z_p^2$, with the determinant factor $\det^{-m_n}$ on changes of frame. Such a form is specified integrally by its $d_n+1$ values on lists of the two basis vectors. Its diagonal polynomial has these coordinates multiplied by the respective binomial coefficients. We always use the former coordinates, including when $p\mid d_n!$. Substituting an integral matrix in each argument preserves the lattice.

For a projective direction choose a primitive vector $l$ spanning it. In this lattice with coefficients modulo $p^n$ form the untwisted symmetric multilinear moment
$$
 P_n(g)(w_1,\ldots,w_{d_n})
       =\int_{\mathbf P^1(\mathbf Z_p)}
                         \prod_{i=1}^{d_n}\det(w_i,l)\,d\mu_g(l).
$$
A primitive representative can be chosen on each of the two usual clopen charts. The answer is independent of the choice because $u^{d_n}=1\bmod p^n$ for every $u\in\mathbf Z_p^\times$. The reduction of the integrand is locally constant. A frame change $g\mapsto g u$ sends the arguments to $u_p w_i$, with the determinant to the power $-d_n$, which is one modulo $p^n$. Multiply by $\epsilon_F(\operatorname{nrd}g)$ and by the fixed sign making this multiplier one on the old torus packet. Then $P_n^\circ$ has exactly the $\det^{-m_n}$ covariance: $u^{m_n}\equiv(u/p)\pmod {p^n}$ for a rational local unit. It is left invariant under rational quaternion elements as in the first angle comparison. On diagonal arguments modulo $p$, the nonzero directions have $(p-1)$st power one and only the first-edge mass matters. The residual function at any nonzero $w$ is $\alpha^{-1}$ times the determinant-twisted polynomial of that note evaluated on $w$; its parent constant occurs $p$ times and vanishes. Consequently $P_n^\circ$ is primitive for every $n$.

## The exact precision of the Hecke lift

At $\ell\nmid389p$ the classical normalized operator multiplies the unscaled sum by $\ell^{m_n}$. This cancels $\epsilon_F(\ell)$ modulo $p^n$. The result on the moment is $a_\ell(E)P_n^\circ$, directly by (3). At $p$, take right coset matrices $t_L$ with determinant exactly $p$ and with index-$p$ image lattice reducing to $L$. In the classical operator the determinant and Satake normalization together make the arguments $\operatorname{adj}(t_L)w_i$ with no denominator. Also $\epsilon_{F,p}(p)=1$. The determinant identity
$$
 \det(\operatorname{adj}(t_L)w,l')=\det(w,t_L l')
$$
now gives a useful integral calculation at every depth.

In the target frame let $L^*$ be the reverse-edge direction modulo $p$. On its entire cylinder, $t_L l'$ belongs to $p\mathbf Z_p^2$; the product of $d_n$ determinants is divisible by $p^{d_n}$, hence by $p^n$. On the complement $t_L l'$ is primitive, and the map $l'\mapsto t_L l'$ identifies that complement with the source cylinder $L$. The pushforward of the restricted $\mu_{g t_L}$ is exactly $\alpha$ times $\mu_g$ on $L$. For cylinders of source depth at least two this is immediate from (3), since the first edge has been dropped. For depth one its inverse image is the complement of $L^*$, of mass
$$
 (1-\alpha^{-2})\phi(z_L)-
       \alpha^{-1}(\phi(x)-\alpha^{-1}\phi(z_L))
       =\alpha\,\mu_g(L).
$$
The determinant integrals are unchanged modulo $p^n$ under possible unit rechoices of their primitive vectors. Summing all $L$ gives $\mathcal T_p P_n^\circ=\alpha P_n^\circ\bmod p^n$, with no loss from the reverse directions or any power of the ordinary root.

The rank-one ordinary Hecke algebra argument of the unramified angle comparison applies simultaneously to every weight $d_n+2$. All are on the same component of weights congruent to two modulo $p-1$. Only weight two enters the fixed bad-prime exclusion; the localized full ordinary branch has rank one over the local weight algebra. In each weight, the definite characteristic-zero space localized at this system has dimension one by Jacquet–Langlands and the ordinary comparison at $p$. For the integral statement use its definite space with the just specified lattice $V_n$. Stabilizers of Brandt vertices have order prime to $p$, so reduction modulo $p^n$ commutes with stabilizer invariants. The full lattice is finite free and its integral Hecke action admits the direct-summand decomposition by residual maximal ideals. The moment lies in the ordinary residual summand modulo $p^n$: on any other summand some operator in the residual system distinguishes it by a unit, whereas the displayed simultaneous eigenvalue congruences kill its projection. Equivalently one may first group the systems agreeing away from $389p$ and at the indicated ordinary root; that group has dimension one in characteristic zero. Thus the summand is a free line and the primitive $P_n^\circ$ has a genuine generator $Q_n$ lifting it modulo $p^n$. These choices across $n$ require only the displayed congruences. One may take algebraic generators by choosing algebraic quaternionic coordinates and lifting the required unit of $\mathbf Z_p/p^n$ by a rational integer.

## Evaluation on the ramified eigenlines

Write $e_\pm=(1,\pm\delta)$ as before, and set
$$
 T_{n,j}=\sum_{[\mathfrak a]\in\operatorname{Pic}O_F}
           \eta(\mathfrak a)^j Q_n(g_a)(e_+^{m_n+j},e_-^{m_n-j}).
$$
All arguments are integral in the ramified field, so the congruence of multilinear forms loses no precision. The representative transformation by $(b)$ cancels between the eigenline weight $(b/\bar b)^{-j}$ and the ideal character $\eta((b))^j$. At $p$ the unramified value on the uniformizer remains $(-1)^j$. Thus these are the original algebraic unramified-character periods, with these higher weights.

In the old stable cylinder a primitive vector can be written $(1,z)$ for $z\in p\mathbf Z_p$. Both determinants $z\mp\delta$ have $\delta$-adic valuation one. Hence this cylinder contributes $O(\delta^{d_n})\subset p^nO_{F,\mathfrak p}$, including when all arguments are on the same eigenline. The complement has the canonical chart $l=(t,1)$, $t\in\mathbf Z_p$. On it the product of determinants is exactly
$$
 (1+pt^2)^{m_n}
          \left(\frac{1-t\delta}{1+t\delta}\right)^j .
$$
Since $v_p(m_n)=n-1$, the first factor is $1\bmod p^n$ for every $t$. Its removal is independent of $j$ and uniform throughout the chart. This proves the precision assertions also for negative angular weights.

Finally let $\mathfrak a^h=(\beta_a)$ in the old notation, $\widetilde a$ having $p$-component one. On this chart the original ring-class exponent, with its full torsion lift, is
$$
  k(t)=
  \frac{\log((1+t\delta)/(1-t\delta))}{\log\lambda}
    -\frac{\log(\beta_a/\bar\beta_a)}{h\log\lambda}
       \in\mathbf Z_p .
$$
Indeed the second term is the exponent of the unique prime-to-$p$ correction at every conductor. The identity
$$
  \lambda^{-j k(t)}
     =\eta(\mathfrak a)^j
                \left(\frac{1-t\delta}{1+t\delta}\right)^j
$$
holds exactly, as both sides are in the region of convergence of the logarithm and exponential. The pushforwards of the chart restrictions of (3) under $t\mapsto k(t)$, summed over the old classes, are the ordinary distribution $\Theta$: at each level $p^s$ they assign to the class exactly the original stabilized outgoing-edge mass $\alpha^{-s}(\phi(z_s)-\alpha^{-1}\phi(z_{s-1}))$. Therefore integrating the preceding identity proves (1).

## The characteristic-zero derivative and its central-value version

We have $\Theta(0)=\Theta'(0)=0$ by the anticyclotomic Selmer order bound in the ramified moment note. The elementary logarithm valuation gives $v_p(X_k)=k+1/2$. Dividing the error in (1) by $X_k^2$ costs $2k+1$, while $4k+4-(2k+1)$ tends to infinity. The power series $\Theta(X_k)/X_k^2$ tends to $[Y^2]\Theta$. This proves (2). For example the valuations of $T_{4k+4,p^k}$ are eventually $2k+1+v_p([Y^2]\Theta)$ if this coefficient is nonzero; conversely any bounded subsequence of $v_p(T_{4k+4,p^k})-2k-1$ forces its nonvanishing. No unit valuation is required. At each fixed $j$, (1) also yields the full value at $\lambda^{-j}-1$ as $n$ tends to infinity. These points for varying $j$ have an accumulation point in the open disc, and therefore determine the original power series uniquely.

The product of opposite torus periods provides a square version without signed choices. Put $X_k^-=\lambda^{p^k}-1$; then $v_p(X_k^-)=k+1/2$ too. Applying (2) to each sign gives
$$
  ([Y^2]\Theta)^2 =
  \lim_{k\to\infty}
       \frac{T_{4k+4,p^k}T_{4k+4,-p^k}}{(X_k X_k^-)^2}.             \tag{5}
$$
In each weight the period product may equivalently be replaced by its precise complete finite central value as in the bilinear Waldspurger comparison: its signed factor is $\mathcal C_{p,n}/((-1)^j\binom{2m_n}{m_n+j})$ times $L_{\mathrm{fin}}(1/2,(g_n)_F\otimes\eta^j)$, with $\mathcal C_{p,n}$ defined from the same finite and infinite local factors and the Petersson pairing of the actual $Q_n$. The binomial coefficient need not be a unit in these weights and is kept *exactly*. Both real embedding and $p$-adic embedding refer to the algebraic normalized value. The multilinear lift above is what fixes the integral scale of this measure-level formula.

## A ratio with no Petersson period

There is a scale-free test of the characteristic-zero order, using *two* angles in each single high weight. Choose
$$
 n=(k+2)^2,\qquad J=h p^k,\qquad
 L_n(j)=L_{\mathrm{fin}}(1/2,(g_n)_F\otimes\eta^j).
$$
Both angles $J,pJ$ lie in the permitted range for sufficiently large $k$. They are multiples of $h$, so $\eta(\mathfrak a)^J$ and $\eta(\mathfrak a)^{pJ}$ are simply the indicated powers of $\beta_a/\bar\beta_a$. Proposition 7.1 of [Lei and Neamti](https://arxiv.org/html/2611.03195v1#S7.SS1.SSS1), by the interpolation formula and the Cornut–Vatsal nontriviality theorem under the definite Heegner hypothesis, gives $\Theta\ne0$ here. Its order $e=\operatorname{ord}_{Y=0}\Theta$ is therefore finite. For sufficiently large $k$ all four periods $T_{n,\pm J},T_{n,\pm pJ}$ and both central values are nonzero. The ratio of these two complete finite central values is algebraic and satisfies the actual limit
$$
  \lim_{k\to\infty}\frac{L_{(k+2)^2}(h p^{k+1})}
                         {L_{(k+2)^2}(h p^{k})}
       =p^{2e-1}\quad\text{in }\mathbf Q_p.                            \tag{6}
$$
In particular its $p$-adic valuation is exactly $2e-1$ for all sufficiently large $k$.

To prove this, write $\Theta(Y)=Y^e H(Y)$, $H(0)\ne0$. For $X=\lambda^{\mp J}-1$ one has $v_p(X)=k+1/2$, and $((1+X)^p-1)/X$ tends to $p$ as $k$ grows. Thus $\Theta(\lambda^{\mp pJ}-1)/\Theta(\lambda^{\mp J}-1)$ tends to $p^e$. The valuations of the numerator and denominator are $e(k+3/2)+v_pH(0)$ and $e(k+1/2)+v_pH(0)$ respectively for large $k$. Both are strictly less than $n$ by margins tending to infinity. Equation (1) replaces both values by the corresponding periods with relative errors tending to zero. This applies individually to each sign and proves the claimed nonvanishing, including that of the central values by the exact bilinear identity.

For $M=m_n$, write $B(j)=\binom{2M}{M+j}$. For $1\le j\le M$ one has the rational identity
$$
 \frac{B(j)}{B(0)}=(-1)^{j-1}\frac{M}{M+j}
      \prod_{i=1}^{j-1}\frac{1-M/i}{1+M/i}.
$$
Here $v_p(M)=n-1$. For $1\le i\le ph p^k$, the inequality $h<p$ gives $v_p(i)\le k+1$. Thus every factor in each product is one modulo $p^{n-k-2}$, regardless of the number of factors. The displayed signs at $J,pJ$ agree. Consequently $p B(pJ)/B(J)$ tends to one (and $v_p B(pJ)/B(J)=-1$). Finally the signed binomial factors have the same parity sign in these two angles, and the common period multiplier in (4) of [the complete central-value comparison](../notes/2026-12-11-three-complete-unramified-central-values-with-one-period-scale-for-the-ordinary-curve-of-conductor-389.md) cancels in this one weight. The two ratios of the opposite periods and the binomial ratio give (6). This conclusion uses the genuine finite $p$-Euler factors at both angles and takes no limit of complex Petersson periods.

In fact for every fixed positive integer $b$ the same argument gives
$$
 \lim_{k\to\infty} L_n(bJ)/L_n(J)=b^{2e-1}.
$$
For large $k$, both angles are in the window and $v_p(i)\le k+O_{b,h}(1)$ throughout the finite binomial products. The ratio of binomials divided by its parity sign tends to $1/b$. Its parity sign cancels the quotient $(-1)^{bJ-J}$ of the signs in the bilinear Waldspurger formula. The remaining two ratios tend separately to $b^e$ since $((1+X)^b-1)/X\longrightarrow b$. In particular the factor $b=2$ is fixed across different study primes. The finite central values in these ratios still depend on the ramified quadratic field and the Hida specialization at that prime.
 
Since $e\ge2$, the eventual valuation three is equivalent to nonvanishing of the original characteristic-zero quadratic coefficient. Its occurrence at a study prime suffices for whole-primary finiteness there. To use (6) for the infinitely-many-primes target would require an independent arithmetic estimate showing that eventual valuation three occurs for an unbounded set of study primes.
