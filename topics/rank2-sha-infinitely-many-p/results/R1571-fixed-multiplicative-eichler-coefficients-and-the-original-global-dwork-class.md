# R1571 — Fixed multiplicative Eichler coefficients and the original global Dwork class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-complete-eichler-primitive-and-a-fixed-cm-frobenius-encoding-of-the-original-multiplicative-coefficients.md)。以下保留全部证明正文。

# The complete Eichler primitive and a fixed CM Frobenius encoding of the original multiplicative coefficients

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $E=E_{225}$. All primes $p$ below are good inert primes outside fixed finite exclusions. Work with the original section $C$ of the degree-$90$ line and its unit frame $B$, with $C(O)=0$, $B(O)=1$. The angular measure is $F=D_C/D_B$. Its derivative at zero is nonzero exactly when the full usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite. We characterize the complementary case by the boundedness of an entire Eichler primitive and by the integrality of an exponential of logarithms of fixed algebraic numbers. A single finite extension and a single integral coefficient basis encode every inert prime.

## The bound on every Fourier coefficient

Let $c$ be a rational unit residue modulo $180$. Use the actual integer table
$$
 w_c(\alpha,\beta)=\frac D\delta(e\otimes e)
                  \rho((Q(\alpha,\beta)/c)^{-1})(C\otimes B-B\otimes C)
$$
on its original old support, extended by zero. Here $Q$ is the norm quaternion of the pair, $e$ is evaluation at the origin, and $D$ is its fixed clearing integer. These rational integer weights, including their conjugation and separate six-unit symmetries, are proved in [the fixed split-divisor formula](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md). Write $g_p=(1+p\delta)/(1-p\delta)$ and $r=p+1$. Keep the coefficient sequence
$$
 S_c(q)=\sum_{p\nmid\alpha\beta}w_c(\alpha,\beta)
     \frac{\log_p(\alpha\beta/\overline{\alpha\beta})}{2\log_p g_p}
                               q^{N\alpha+N\beta}.
$$
For $\partial=q\,d/dq$, the unique zero-constant formal primitive satisfies
$$
 F'(0)=0\quad\Longleftrightarrow\quad
         \partial^{-1} S_c\in p^{-1}\mathcal O_{K,p}[[q]]
                         \text{ for every }c.                       \tag{1}
$$
If the derivative is nonzero even allowing an arbitrary bounded denominator simultaneously for all $c$ is impossible.

We verify the forward implication at the exact finite depths. The degree-$90$ test $C$ is an eigenvector of each unary $W(b)$ of [the exact oriented split transform](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). Only invariance of its line is needed. Indeed the finite Schwartz vector for $C$ is the tensor of the dyadic vacuum, the specified signed high line at $3$, the toric eigenline at $5$, and spherical lines elsewhere, in the common chart $F_{225}(c_*\delta z/4)$. These are the local norm-one torus eigenvectors in [the physical old construction, equations (3)–(7)](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md) and [Yang, Propositions 1.2 and 1.6](https://people.math.wisc.edu/~tonghaiyang/rank.pdf). The compact torus operation in the old finite theta model induces the same action on the rigidified Weyl translations as the residue $b/\bar b$ in $W(b)$. The two implementing operators on the irreducible old Heisenberg representation therefore differ by a scalar, which preserves this eigenspace. We use the unit frame $B$ unchanged; its transforms may have several torus components.

For every old coordinate $a$ in the norm-one group, the full signed series of the two marked tensors use the same transform $W(b)^{-1}$ in each slot, up to the common sign, by equation (7) of the oriented transform. The transformed first input $C$ is a scalar multiple of $C$, and write $S'=W(b)^{-1}B$. On the principal eigenlines the two mixed native series are respectively
$$
 F^\iota (D_{S'}/D_B)\,a^{B,B},\qquad
 (D_{S'}/D_B)^\iota F\,a^{B,B},
 \qquad \iota(1+Y)=(1+Y)^{-1}.
$$
These identities follow by the bilinear pairing on the one-dimensional principal eigenspaces and the cyclic reference $B$. They also hold at the trivial character and hence in the bounded signed power-series ring by all finite-level comparisons. The finitely many old transforms are integral after a fixed denominator is cleared. Since $F(0)=0$, both series have zero constant term at every old coordinate. If $F'(0)=0$ they also have zero linear term at every old coordinate. No nonzero mass condition on $S'$ is required.

At depth $2h$ the finite group-ring row is $P_h a_h$, with $P_h(0)=p^{h-1}$ and $a_h$ determined modulo $\Psi_h$, where $\Psi_h(0)=0$ and $\Psi'_h(0)=p^h$. Thus the integer-label moment of a row with zero constant and linear terms in its full signed limit is divisible by $p^{2h-1}$. Centered lifts of the cyclic labels give exactly the same divisibility. Apply this at every coordinate of the [fixed weight-two CM family](../notes/2026-12-10-all-principal-characters-of-the-original-theta-pair-in-one-fixed-tame-cm-space.md). The CM Fourier expansion is integral outside the fixed exclusions. With $M_{L,c}$ denoting the primitive centered moment of the preceding proofs this gives
$$
          M_{2h,c}\in p^{2h-1}\mathcal O_{K,p}[[q]]
                                  \quad\text{for every }c.
$$
The exact odd-depth identity $M_{2h+1,c}=-pV_p M_{2h,c/p}$ gives the corresponding bound $p^{2h}$ at odd depth. The full congruence $U_p^L S_c\equiv M_{L,c}\bmod p^{L-1}$ now gives $U_p^L S_c\in p^{L-1}\mathcal O_{K,p}[[q]]$ for every $L\ge1$, with $L=1$ immediate from the logarithm. Dividing the $n$th coefficient by $n$ proves (1) in this direction.

At the native coordinate the first derivatives of the two signed rows before taking their difference are $-rF'(0)$ and $rF'(0)$. Thus
$$
 [q^{p^{2h}}] S_{p^h}
   \equiv (-1)^{h+1}\frac{24Dr}{\delta}p^{h-1}F'(0)
                                      \pmod {p^{2h-1}}.             \tag{2}
$$
The twelve norm-one representatives of the graph and the factor $D/\delta$ are retained. For $F'(0)\ne0$ the valuation in (2) is $h-1+v_p(F'(0))$ for all sufficiently large $h$. The coefficient of the primitive has valuation $-h-1+v_p(F'(0))$. Since the index $p^h\bmod180$ runs through a finite set, even simultaneous boundedness fails, proving the converse.

## Multiplicative coefficients over the fixed field

Define, independently of $p$,
$$
 u_{n,c}=\prod_{\substack{\alpha\beta\ne0\\N\alpha+N\beta=n}}
          \left(\frac{\alpha\beta}{\bar\alpha\bar\beta}\right)^{w_c(\alpha,\beta)}
                     \in K^\times,\qquad
 I_{p,c}(q)=\sum_{n\ge1}\frac{\log_p u_{n,c}}{n}q^n.               \tag{3}
$$
These products have norm one. At every inert $p$ each factor is a $p$-adic unit, even if $p$ divides its numerator and denominator before forming the ratio. For $p\mid n$ the local norm equation implies either both $\alpha,\beta$ are units or both are divisible by $p$, since the finite quadratic norm of a nonzero residue in $\mathbf F_{p^2}$ is nonzero. In the latter case divide both coordinates by $p$. Their ratio in (3) is unchanged and their weight becomes $w_{c/p}$ at the smaller index $n/p^2$. Thus for $p\mid n$ the exact primitive logarithm is
$$
  2\log_p g_p\,[q^n]S_c
       =\log_p u_{n,c}-\mathbf 1_{p^2\mid n}\log_p u_{n/p^2,c/p}.   \tag{4}
$$
The factor $2\log_p g_p$ has valuation one. For $p\nmid n$ every $\log_p u_{n,c}/n$ is integral with valuation at least one, and the separate coefficient of $S_c/n$ is integral. Consequently (1) and (4) give the precise criterion
$$
 F'(0)=0\quad\Longleftrightarrow\quad
 I_{p,c}(q)-p^{-2}I_{p,c/p}(q^{p^2})\in\mathcal O_{K,p}[[q]]
                              \text{ for every }c.                  \tag{5}
$$
Equivalently for all $n$ with $p^2\mid n$ the fixed quotient $u_{n,c}/u_{n/p^2,c/p}$, raised to $p+1$, equals one modulo $p^{v_p(n)}$. Its residue is norm one and $p\nmid p+1$; the logarithm is an isometry on principal units. Depth zero and one impose no further condition.

## One global coefficient basis and an ordinary Dwork exponential

Let $E_1:y^2=x^3+1$ and $L=K(E_1[180])$. The scalar action on the free rank-one $\mathcal O/180$-module of torsion embeds $\operatorname{Gal}(L/K)$ in $(\mathcal O/180)^\times$. It is abelian and $L/\mathbf Q$ is Galois. For a positive rational integer $a$ prime to $180$ the Artin action of the ideal $(a)$ on this torsion is $[\chi_K(a)a]$. Indeed a pair of conjugate primes over a good split rational prime has product of CM Frobenius scalars equal to that prime. At a good inert prime the trace is zero and Frobenius squared acts by the negative of that prime. Multiplicativity gives the assertion for $a$.

One has $w_{-c}=w_c$: the extra central $-I$ in the old group is the integral inversion, whose rigidified action fixes evaluation at $(O,O)$. We may therefore index by $G=(\mathbf Z/180)^\times/\{\pm1\}$. The map $c\mapsto t_c=\chi_K(c)c$ identifies $G$ with the rational scalar units which are $1\bmod3$. The Artin calculation puts each $[t_c]$ in $\operatorname{Gal}(L/K)$. Choose a single integral normal-basis generator $\theta$ of $L$ as a $K$-vector space, by clearing denominators in the normal basis theorem. We require no global integral normal basis over $\mathcal O$. Put
$$
                    e_c=[t_c]\theta,\qquad c\in G .
$$
Outside the finite index of the lattice spanned by the full Galois orbit, these elements form part of a basis of $\mathcal O_L\otimes\mathbf Z_p$ over $\mathcal O_{K,p}$. The full product over primes over $p$ is used here; testing one completion alone need not separate the basis elements.

Write $\mathcal A_p=\mathcal O_L\otimes\mathbf Z_p$ and let $\phi$ be arithmetic Frobenius on each unramified factor. Since $p$ is inert in $K$, $\phi^2$ is arithmetic Frobenius relative to $K_p$. At every prime over $p$ it restricts on $L$ to the *same* automorphism $[-p]$, since $L/K$ is abelian and the CM Frobenius of $(p)$ is $[-p]$. Thus $\phi^2 e_c=e_{pc}$ and $\phi^2$ fixes $K_p$. For a series with coefficients in $\mathcal A_p[1/p]$, let $\Phi$ apply $\phi$ to its coefficients and replace $q$ by $q^p$. Set
$$
 H_p=\sum_{c\in G} e_c I_{p,c},\qquad
 J_p=H_p+p^{-1}\Phi H_p,\qquad
                  \mathcal U_p(q)=\exp(J_p(q)).                    \tag{6}
$$
The basis, extension, multiplicative coefficients, and coset indexing in (6) are fixed. The logarithms of the numbers $u_{n,c}$ and the Frobenius realization are taken at $p$.

By the basis property, (5) says exactly that $(1-(\Phi/p)^2)H_p$ is integral. This equals $(1-\Phi/p)J_p$. For any zero-constant formal series $J$ over a finite product of unramified local fields, the Dieudonné–Dwork lemma gives
$$
          \exp J\in1+q\mathcal A_p[[q]]
        \quad\Longleftrightarrow\quad J-\Phi J/p\in q\mathcal A_p[[q]] .
$$
Indeed for $f=\exp J$ the last condition is $f^p/\Phi f\in1+pq\mathcal A_p[[q]]$ by logarithm and exponential on $p q\mathcal A_p[[q]]$. Integrality of $f$ implies this by Frobenius reduction. Conversely, if $f$ is known integral through degree $n-1$, divide it by its integral truncation, a unit. The same ratio condition persists. At degree $n$ the ratio for this quotient is $p[q^n](f/f_{<n})$, since the first nonconstant term of its Frobenius has order at least $pn$. Thus the next coefficient too is integral, proving the statement by induction.

It follows that
$$
 \boxed{\quad \#\Sha(E/\mathbf Q)[p^\infty]=\infty
            \quad\Longleftrightarrow\quad
                  \mathcal U_p(q)\in1+q\mathcal A_p[[q]].\quad}      \tag{7}
$$
The full first derivative is tested in (7) via all coefficients of (3). The fixed $u_{n,c}$ are multiplicative algebraic data, while their coefficients in $H_p$ involve their local logarithms. A single algebraic formal germ over $L$ realizing these logarithms at all primes, or an infinitude result from (7), would require an additional arithmetic argument.


## 补证：Positive-density first split valuations in the actual primitive products

完整补证原稿见 [来源笔记](../notes/2026-12-10-positive-density-split-valuations-and-saturated-kummer-blocks-in-the-fixed-multiplicative-eichler-coefficients.md)。以下保留全部证明正文。

# Positive-density split valuations and saturated Kummer blocks in the fixed multiplicative Eichler coefficients

Let $K=\mathbf Q(\sqrt{-3})$. Write $u_{n,c}$ for the fixed norm-one products of [the full Eichler primitive](../notes/2026-12-10-the-complete-eichler-primitive-and-a-fixed-cm-frobenius-encoding-of-the-original-multiplicative-coefficients.md). They use the integral degree-$90$ old table $w_c(\alpha,\beta)$ of the original antisymmetric tensor $C\otimes B-B\otimes C$. We prove that a positive-density ray of split prime ideals gives triangular valuation matrices with a fixed nonzero diagonal. Their dimensions among the first $X$ coefficients grow at least as fast as $X/\log X$. At each fixed sufficiently large inert prime the same assertion holds on arbitrarily deep prescribed progressions after the actual primitive subtraction.

## First occurrence of each split ideal

One has $w_c(\beta,\alpha)=w_c(\alpha,\beta)$. Indeed left multiplication of $Q(\alpha,\beta)$ by the integral unit $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ sends the pair to $(-\beta,\alpha)$. Its rigidified pullback fixes evaluation at $(O,O)$. The old weight is also invariant under separate sixth roots of unity, giving the assertion, including on its zero extension. For a unit residue $b\bmod180\mathcal O_K$ define
$$
 T_{b,c}(X,Y)=\sum_{x,y\in\mathcal O_K\setminus\{0\}}
       \{w_c(bx,y)-w_c(\bar b x,y)\}X^{Nx}Y^{Ny}.
$$
Choose a degree-one generator $\lambda$ of a split prime ideal, $\ell=N\lambda$ prime to $180$, and orient the valuation towards $(\lambda)$. Then
$$
           \sum_{n\ge1}v_{(\lambda)}(u_{n,c})q^n
                  =2\sum_{k\ge1}T_{\lambda^k,c}(q^{\ell^k},q).       \tag{1}
$$
In fact $v_{(\lambda)}(x/\bar x)$ is the difference of the counts of the positive powers of $(\lambda)$ and $(\bar\lambda)$ dividing $x$. The two substitutions for $x$ give the two terms in $T$. The contributions for the second coordinate are equal by the exchange relation. Formula (1) is an identity of integral formal series and uses no averaging over the split prime ideals.

There is at least one nonzero $T_{b,c}$. The original quotient $F_{89}$ has nonzero characteristic-zero derivative by [the explicit comparison at $89$](../notes/2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md), using the [two certified conductor-$90$ traces](../notes/2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md). We only need the graph at $c=1$ after the depth shift, where there is no inversion of the auxiliary split-prime coefficient matrix or Sturm bound. The tame grid uses $89\nmid2\cdot90$, the unit reference has nonzero augmentation, and the signed finite graph and slope factorizations are equalities for these actual levels. Thus the unscaled first sum of ordinary cyclic labels is congruent to $-90\cdot89^{h-1}F'_{89}(0)$ modulo $89^{2h-1}$ for the mixed row, and has opposite first term for the reversed row. Any fixed old clearing scalar changes the valuation by a constant. Replacing the labels by their logarithmic slopes incurs an error of valuation at least $2h-1$ before multiplication by that scalar: the finitely many graph values are integral up to a common fixed denominator, so a common constant loss in this precision is also harmless. For large $h$ the principal term survives. Equation (4) of the Eichler primitive, which is a term-by-term identity also at $89$, gives a nonzero logarithm of a quotient of fixed $u_{n,c}$. At least one $u_{n,c}$ has nonzero logarithm. A norm-one element of $K$ with nonzero logarithm has nonzero valuation at a split prime, since a norm-one unit is a sixth root of unity and inert and ramified valuations vanish. Equation (1) produces a nonzero $T_{b,c}$, possibly with $b$ a positive power of the residue of that initial prime generator.

Fix any $b,c$ with $T_{b,c}\ne0$. Let $A\ge1$ be the least first degree occurring, and let $B\ge1$ be the least second degree occurring at first degree $A$. Set $d=2[X^A Y^B]T_{b,c}\in\mathbf Z\setminus\{0\}$. For every sufficiently large prime ideal with generator $\lambda\equiv b\bmod180$, write $\ell=N\lambda$. Then one has the literal identities
$$
 v_{(\lambda)}(u_{n,c})=0\quad(n<A\ell+B),\qquad
 v_{(\lambda)}(u_{A\ell+B,c})=d.                                   \tag{2}
$$
Indeed in the $k=1$ term of (1), after substitution all larger first degrees give indices at least $(A+1)\ell+1$, and all larger second degrees at first degree $A$ give strictly larger indices. For $k\ge2$ every index is at least $\ell^2+1$. The bounds $\ell>B$ and $\ell^2>A\ell+B$ suffice.

The prime ideal theorem in the fixed ray class supplies $\gg X/\log X$ rational prime norms $\ell$ with $A\ell+B\le X$. The ideals of residue degree greater than one contribute only $O(\sqrt X)$; at each rational prime at most two degree-one orientations occur. Choose one of those with the prescribed generator. Ordering the chosen $\ell_i$ increasingly, the valuation matrix of the actual points $u_{A\ell_j+B,c}$ against $(\lambda_i)$ is upper triangular with diagonal $d$. Hence it has determinant $d^m$ for $m$ points. In particular these points are multiplicatively independent even modulo roots of unity. For $p\nmid d$, a product of their powers which is a $p^a$th power must have every exponent divisible by $p^a$. The same holds in $K(\mu_{p^a})$ since the marked valuations are unramified there when $\ell_i\ne p$. The Kummer compositum of their $p^a$th roots over that field has degree $p^{am}$.

## The true primitive quotients at an inert prime

Fix a sufficiently large inert prime $p\nmid ABd$ and an integer $k\ge2$. The conditions
$$
       \lambda=b\bmod180,\qquad A\,N\lambda+B=0\bmod p^k
$$
occur together on a positive-density class of prime ideals. Namely the local norm $(\mathcal O_K/p^k)^\times\to(\mathbf Z/p^k)^\times$ is surjective for the unramified quadratic extension, and $-B/A$ is a unit. Lift such a unit by the Chinese remainder theorem to a ray generator modulo $180p^k$, and apply the prime ideal theorem. One can require $v_p(A\ell+B)=k$ exactly by choosing the norm modulo $p^{k+1}$. For fixed $p,k$ there are again $\gg_{p,k} X/\log X$ such prime norms with $A\ell+B\le X$.

Put $n_i=A\ell_i+B$. At these indices use the same primitive quotient that occurs in the actual angular comparison,
$$
                         v_i=\frac{u_{n_i,c}}{u_{n_i/p^2,c/p}}.      \tag{3}
$$
For $p^2>A$ and all sufficiently large $\ell_i$, every term in the denominator has index $n_i/p^2<\ell_i$. At an index below $\ell_i$ no nonzero coordinate can be divisible by $(\lambda_i)$ or its conjugate, since its norm would be at least $\ell_i$. The denominators of (3) at all earlier indices have the same bound. Formula (2) therefore gives the same upper triangular valuation matrix for (3), with the same diagonal $d$. Its full Kummer degree and saturation hold at every depth $a$.

If the original derivative at this $p$ vanishes, (5) of the Eichler-primitive formula gives $v_i^{p+1}\in1+p^k\mathcal O_{K,p}$ for every index in (3). The Teichmüller part of $v_i$ has order dividing $p+1$, and its principal unit part has logarithm divisible by $p^k$. It follows that $v_i$ is a $p^{k-1}$th power in $K_p$, by the local exponential and invertibility of the $p$-power map on those roots of unity. In the preceding degree-$p^{(k-1)m}$ global Kummer extension all places over $p$ then split completely. The independence statement here is global. Its proof by split valuations does not rule out simultaneous local $p^{k-1}$th powers, which are exactly what the original bad prime forces on these marked quotients.


## 补证：Removing the complete CM Euler factor with a fixed Jacobian logarithm

完整补证原稿见 [来源笔记](../notes/2026-12-10-removing-the-complete-cm-euler-factor-with-a-single-fixed-jacobian-logarithm.md)。以下保留全部证明正文。

# Removing the complete CM Euler factor with a single fixed Jacobian logarithm

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and use a good inert $p$ outside fixed finite exclusions. Keep the original degree-$90$ section $C$ and its unit frame $B$, with $C(O)=0$ and $B(O)=1$. Set $r=p+1$, $g_p=(1+p\delta)/(1-p\delta)$, $F=D_C/D_B$, and $\kappa_p=-24Dr/(p\delta)$ for the integer clearing factor $D$ of the old table. We use the actual fixed norm-one products $u_{n,c}$, their local logarithms and the Frobenius basis of [the multiplicative coefficient construction](../notes/2026-12-10-the-complete-eichler-primitive-and-a-fixed-cm-frobenius-encoding-of-the-original-multiplicative-coefficients.md). We identify the entire unbounded part, including at primes at which $F'(0)$ is nonzero.

## A fixed differential from the original two sections

Use the finite abelian group $\mathcal N=\ker(N:(\mathcal O_K/180)^\times\to(\mathbf Z/180)^\times)$. For $a\in\mathcal N$ let $\tau\in\{1,-1\}$ be its residue modulo $\delta$ and choose a unit residue $b$ such that $b/\bar b=\tau a$. Let $\nu_C(b)$ be the eigenvalue of the finite operator $W(b)$ on the line spanned by $C$. Its existence is proved with the physical old tests in the multiplicative coefficient construction. Define the following function, extended by zero off $\mathcal N$,
$$
          m(a)=\tau\,\nu_C(b)^{-1}(W(b)^{-1}B)(O).                 \tag{1}
$$
All its inputs are fixed. For a split prime representative $\xi$ of $b$, the normalized operator is $\bar\xi^{-1}$ times the trace along $[\bar\xi]$ of pullback along $[\xi]$, with the chosen rigidified line identifications. Thus the operator is defined over $K$ on this section space and conjugating gives $W(\bar b)$. This is the algebraic normalization of [the oriented unary transform, (1)–(7)](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). The physical $C$ and the frame $B$ are defined with real coefficients. Consequently $m(\bar a)=\overline{m(a)}$. Rational unit multiples of $b$ act twice by the same quadratic scalar; (1) is independent of the choice. One has $m(1)=1$. If $e\in\mu_6$, $\tau_e=e\bmod\delta$, then $b_e=(\tau_e e)^2\in\mu_3$ satisfies $b_e/\bar b_e=\tau_e e$. On each of our two sections $W(b_e)$ acts by $b_e$, since both sections are invariant under the order-six action in this frame. Hence $m(ea)=\tau_e b_e^{-2}m(a)=e^{-1}m(a)$.

For every rational unit residue $c\bmod180$ set
$$
 f_c(q)=\frac{\chi_K(c)}6
     \sum_{(\alpha,30)=1}\alpha\,m(\alpha/c\bmod180)q^{N\alpha},
 \qquad \chi_K=\chi_{-3}.                                         \tag{2}
$$
These are fixed rational weight-two cusp forms with CM by $K$. Indeed finite character expansion of $m$ retains precisely characters $\eta$ with $\eta(e)=e^{-1}$ on the units. The ideal characters $(\alpha)\mapsto\alpha\eta(\alpha)$ have nonzero infinity type and give cuspidal CM theta series. Omitting the old Euler factors amounts to fixed tame degeneracies; choose one fixed fine level $N$ containing all of them, supported on $2,3,5$. The inverse character on the six units and the factor $1/6$ account for the six generators of each ideal. Conjugate generators give rational Fourier coefficients. In particular $f_{-c}=f_c$ and $[q]f_1=1$. Since an inert prime dividing $N\alpha$ divides $\alpha$, the Fourier coefficients themselves give the exact identity
$$
 U_p f_c=-pV_pf_{c/p},\qquad U_p^2 f_c=-pf_{c/p}.
                                                                    \tag{3}
$$
Here $V_p$ replaces $q$ by $q^p$. The sign in (3) is $\chi_K(p)=-1$.

Define $S_c$ by the original sum over pairs $p\nmid\alpha\beta$ of
$w_c(\alpha,\beta)\log_p(\alpha\beta/\overline{\alpha\beta})/(2\log_p g_p)$ at $q^{N\alpha+N\beta}$. The full finite-depth congruence, simultaneously in $c$, is
$$
             U_p^L(S_c-\kappa_p F'(0)f_c)
                    \in p^{L-1}\mathcal O_{K,p}[[q]],\qquad L\ge1. \tag{4}
$$
Here and below exclude the fixed primes dividing denominators of the finite old transforms. To prove (4) use the two signed rows at coordinate $a$ of [the full fixed-space comparison](../notes/2026-12-10-all-principal-characters-of-the-original-theta-pair-in-one-fixed-tame-cm-space.md). By the unary transform (7) their inputs are $W(b)^{-1}C$ and $W(b)^{-1}B$, in the two orders, with the same factor $\tau$. At $a=1$, writing $T=W(b)^{-1}B$, their series before the scalars are $F^\iota(D_T/D_B)a^{BB}$ and $(D_T/D_B)^\iota F a^{BB}$, where $\iota(1+Y)=(1+Y)^{-1}$. Their constants vanish; the difference of the derivatives after restoring $\tau/\nu_C(b)$ is exactly $-2rF'(0)m(a)$, as $a^{BB}(0)=r$. At depth $2h$ the missing factors have constant $p^{h-1}$ and the modulus for the remaining series has zero constant and derivative $p^h$. It follows that the finite centered integer-label moment agrees with $p^{h-1}$ times the derivative modulo $p^{2h-1}$, including its original orientation $(-1)^h$ and clearing scale $12D/\delta$. The use of centered exponents has the same precision by the full row comparison. Thus $M_{2h,p^hc}\equiv(-p)^h\kappa_p F'(0) f_c\bmod p^{2h-1}$ on every Fourier coefficient by the binary expansion. The exact identity $M_{2h+1,c}=-p V_p M_{2h,c/p}$ and (3) give the odd case. Finally $U_p^L S_c\equiv M_{L,c}\bmod p^{L-1}$, and $U_p S_c$ and $\kappa_p U_p f_c$ are integral at $L=1$. This proves (4) without first taking the limit.

## The fixed Jacobian and uniqueness of the scalar

Write $\partial=q\,d/dq$, use zero constants for its formal inverse, and write $G=(\mathbf Z/180)^\times/\{\pm1\}$. With $L_0=K(E_1[180])$, $E_1:y^2=x^3+1$, choose the same integral partial normal basis $e_c\in L_0$ for $c\in G$; it forms part of an $\mathcal O_{K,p}$-basis on the product $\mathcal A_p=\mathcal O_{L_0}\otimes\mathbf Z_p$ outside a fixed finite set. The coefficient Frobenius $\phi$ satisfies $\phi^2 e_c=e_{pc}$ and fixes $K_p$ on its square. Put $\Phi h(q)=(\phi h)(q^p)$ and
$$
 H_p(q)=\sum_c e_c\sum_{n\ge1}\log_p(u_{n,c})q^n/n,\qquad
             \mathcal Z(q)=\sum_c e_c\,\partial^{-1} f_c(q).
$$
Only the second series is a fixed algebraic-coefficient formal logarithm. It is the pullback under the cusp-based Abel–Jacobi map of the formal logarithm of $J_1(N)$ evaluated on the single differential $\omega_B=\sum_c e_c f_c(q)dq/q$. All statements can be taken over the fixed compositum with the field of the marked cusp. The displayed coefficients give the same expansion and descending identities over $L_0$.

Put $\beta_p=2\log_p(g_p)\kappa_p F'(0)$. Then
$$
       (1-(\Phi/p)^2)H_p-\beta_p\mathcal Z
                                    \in q\mathcal A_p[[q]].        \tag{5}
$$
For $p\mid n$, the numerator in the coefficient of $e_c q^n/n$ in $(1-(\Phi/p)^2)H_p$ is exactly $2\log_p(g_p)[q^n]S_c$: when both coordinates are nonunits divide them by $p$ and change $c$ to $c/p$. Their product ratio is unchanged. Equation (4) at $L=v_p(n)$ proves integrality after division by $n$, since $\log_p(g_p)$ has valuation one. For $p\nmid n$ the logarithms of the individual norm-one units and $\beta_p f_{c,n}$ are already integral. Formula (3) also gives
$$
        \mathcal Z+p^{-1}\Phi^2\mathcal Z=\mathcal Z^{[p]},
$$
where the right side keeps only the $p$-unit Fourier indices and is integral. This proves the complete removal of the Euler factor,
$$
 \gamma_p=\frac{p\beta_p}{p+1}=-\frac{48D\log_p(g_p)}{\delta}F'(0),
 \qquad
 (1-(\Phi/p)^2)(H_p-\gamma_p\mathcal Z)\in q\mathcal A_p[[q]].     \tag{6}
$$
Indeed subtract (5); the remaining term is $\beta_p\mathcal Z^{[p]}/(p+1)$. The ordinary Dieudonné–Dwork lemma applied to $(1+\Phi/p)(H_p-\gamma_p\mathcal Z)$ now gives an integral multiplicative series of constant one.

The scalar in (6) is unique in $K_p$ even if an arbitrary bounded denominator is allowed. At the indices $p^{2h}$ the $e_{p^h}$ component of $\mathcal Z$ is $(-p)^h/p^{2h}$ by (2)–(3); the saturated basis separates these components. The coefficients of $(1-(\Phi/p)^2)\mathcal Z=(1+1/p)\mathcal Z-\mathcal Z^{[p]}/p$ are consequently unbounded. Since $\phi^2$ fixes $K_p$, any two proposed scalars in (6) must agree. Thus for the actual fixed products, $\gamma_p$ is zero exactly at the primes where the usual primary group is infinite. A normalized physical reference with a single unary character gives the corresponding single CM packet by the same calculation; equality of their normalized first derivatives follows from $C(O)=0$. The comparison (6) uses the original frame in (1). It establishes neither a logarithm of a fixed algebraic point equal to $\gamma_p$ nor nonvanishing at infinitely many $p$.


## 补证：The genuine overconvergent angular differential and its CM cohomology component

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-overconvergent-angular-differential-and-its-exact-cm-cohomology-component.md)。以下保留全部证明正文。

# The overconvergent angular differential and its exact CM cohomology component

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $C,B$ be the original coefficient-$225$ section and its unit frame. Retain the complete old table $w_c(\alpha,\beta)$ modulo $180$ of [the split divisor series](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md). We give a strict-neighborhood realization of the differential whose local logarithmic coefficients occur in [the fixed Jacobian comparison](../notes/2026-12-10-removing-the-complete-cm-euler-factor-with-a-single-fixed-jacobian-logarithm.md). The set of study primes and the precise finite trace needed for its undepleted input are specified below.

## The separate old coordinates and their weight-one forms

For $\mathfrak l$ above $2,3,5$ let $m_{\mathfrak l}=v_{\mathfrak l}(180)$ and split the sum over $\alpha\ne0$ according to $\min(v_{\mathfrak l}(\alpha),m_{\mathfrak l})$ at each such place. Choose the corresponding generator $d_1$ from the products of $2,\delta,5$ and write $\alpha=d_1 u$. At each place with value less than $m_{\mathfrak l}$, $u$ is a unit and has a residue modulo $\mathfrak l^{m_{\mathfrak l}-v_{\mathfrak l}(d_1)}$. At a saturated place $u$ is unrestricted and has no residual index there. Do this separately for $\beta=d_2v$. The physical table restricts to a function of these two finite unit groups. Its finite character expansion costs fixed denominators only. The independent rotations by $\mu_6$ in the two original coordinates imply that every character with nonzero coefficient is trivial on the global units separately in its own slot. Since $h_K=1$, passing to ideal sums now gives the factor $6$ in each variable. All $d_i/\bar d_i$ are signs, so their logarithms are zero. In particular no additive angular constant is created by a saturated stratum.

Use the following unary series, initially at primitive conductor and then with the omissions of the given stratum:
$$
 G_\chi=\sum_{(\mathfrak a,p)=1}\chi(\mathfrak a)q^{N\mathfrak a},
 \qquad
 A_\chi=\sum_{(\mathfrak a,p)=1}\chi(\mathfrak a)
               \log_p(u/\bar u)q^{N\mathfrak a},\qquad \mathfrak a=(u).
$$
Primitive ramified factors are extended by zero. For another required old omission at a place where $\chi$ is unramified, apply $1-\chi(\mathfrak l)V_{N\mathfrak l}$ to each series: multiplying a generator by $2$, $\delta$ or $5$ contributes zero to its angular logarithm. Fixed dilations by $Nd_i$ must then still be applied. $G_\chi$ is the $p$-depletion of the ordinary classical weight-one theta expansion in the sense of deleting all $p$-multiple coefficients. If the theta series has a constant, $1-V_pU_p$ also deletes it. This construction on the canonical subgroup has a common strict neighborhood for each finite set of inputs.

If $\chi=\chi^c$, then $A_\chi=0$ coefficient by coefficient by pairing conjugate ideals; the omitted old primes are themselves stable under conjugation. $G_\chi$ can be Eisenstein in this case. Conversely for a non-self-conjugate character there are split prime ideals prime to all the omitted factors with $\chi(\mathfrak l)\ne\chi(\bar{\mathfrak l})$, by the prime ideal theorem in ray classes. The coefficient at their norm is nonzero: the marked $\mathfrak l$-generator divided by its conjugate is a $p$-adic unit of infinite order, hence its logarithm is nonzero. Thus the vanishing in the reducible case is exact even with these fixed omissions.

For non-self-conjugate $\chi$, set $\nu=\chi/\chi^c$. We use the unary result proved in [the half-slope Hamilton comparison, sections on weight differentiation and real multiplication, equations (4)–(7)](../notes/2026-12-09-the-supersingular-hamilton-derivative-in-the-half-slope-projection-of-products-of-weight-one-forms.md). Only its conclusion for a single ideal character and its old Euler factors is used. When $\nu$ has order greater than two, the two $p$-regular weight-one refinements at a good inert $p$ are étale in weight. The derivative at zero of $H(s)-\nabla_{1-s}^{s}H(-s)$ for the averaged depleted branches is a fixed-weight-one overconvergent cusp form. In the locally analytic Gauss–Manin construction the lower nilpotent operator kills the second summand at a dense set of integers by Bol's formula. Its vanishing throughout the disk puts that summand in the overconvergent weight sheaf. The averaged diagonal deformation formula has a nonzero coefficient of $\log_p(u/\bar u)$ by the independence of the two marked unit logarithms. Therefore this derivative, after a nonzero scalar factor, is precisely $A_\chi$. The argument works after a finite local coefficient extension. See [Graham–Pilloni–Rodrigues Jacinto, Theorem 2.3.2 and §6.3](https://arxiv.org/abs/2311.14438) and [Darmon–Lauder–Rotger, §2.2 and Theorem 2.3](https://arxiv.org/abs/1903.02818).

When $\nu$ has order two let $F_\chi$ be the real quadratic subfield of the projective biquadratic field. Require $p$ to split in $F_\chi$. The eigencurve there is smooth and its weight map is ramified, yielding a nonzero vertical tangent. On inertia the determinant-fixed cocycle is nonzero and strictly triangular in the real inducing basis; both off-diagonal projective character lines have nonzero component, since a single such line consists of invertible matrices away from zero. Averaging the two quadratic-twisted refinements leaves the nonzero $K$-diagonal anti-invariant character, which is a multiple of $\log_p(u/\bar u)$. This gives $A_\chi$ as a fixed-weight-one overconvergent cusp form also in this case. For the unramified character at the old ramified prime $3$, the opposite inertia eigenspaces give the two genuine primitive factors under twisting. The determinant gives the sum of their logarithmic parameter derivatives; in the weight family it cancels the derivative of $\log_p(3^j)$ at $3^j$, and in the vertical family the sum is zero. This restores all $3$-powers in the primitive ideal sum. The inert old places and the separately imposed omissions are as above. See [Bellaïche–Dimitrov, Theorem 1.1](https://people.brandeis.edu/~jbellaic/preprint/wt1-eigencurve-duke-final.pdf) and [Darmon–Lauder–Rotger, Theorem 1 and §2](https://people.maths.ox.ac.uk/lauder/papers/DLR3.pdf).

Take the compositum $F_{\rm re}$ of these real fields over the characters occurring in the physical table, with empty compositum $\mathbf Q$. Each is unramified outside $2,3,5$, so $F_{\rm re}\subset\mathbf Q(\sqrt2,\sqrt3,\sqrt5)$. In the remainder take good primes inert in $K$ and split in $F_{\rm re}$, excluding a fixed finite set. The set has density $1/(2[F_{\rm re}:\mathbf Q])\ge1/16$ among all rational primes and contains the good progression $p\equiv-1\bmod120$ outside the exclusions. With $g_p=(1+p\delta)/(1-p\delta)$ the entire $2\log_p(g_p)S_c$ is now the finite linear combination with the original Fourier weights of
$$
 A_\chi(q^{Nd_1})G_\psi(q^{Nd_2})
       +G_\chi(q^{Nd_1})A_\psi(q^{Nd_2}).                           \tag{1}
$$
Every term contains an angular cusp form or is zero, including terms whose other factor is Eisenstein. This proves $S_c\in S_2^\dagger(\Gamma_1(N))$ for a common fixed tame level $N$ supported on $2,3,5$. For a fixed $p$, all factors and all $c$ live on a common strict neighborhood after shrinking it. The table, dilations and tame level are fixed as $p$ varies. The conclusion does not require a uniform overconvergence radius in $p$.

## The proper CM class and an exact traced differential

Let $f_c$ be the actual fixed form (2) of the Jacobian comparison, with $\kappa_p=-24D(p+1)/(p\delta)$ and $F'(0)$ the native first derivative. On a Banach stage for the finitely many forms in (1) and $f_c$, $U=U_p$ is completely continuous. Equation (4) of the Jacobian comparison gives a bounded orbit of every individual Fourier coefficient of $(U/p)^L(S_c-\kappa_p F'(0)f_c)$. On the slope-at-least-one summand the powers of $U/p$ are bounded in Banach norm: in the finite slope-one space the Jordan formula uses bounded binomial coefficients, and the compact remainder above slope one has strictly smaller spectral radius. Subtracting this part on a finite list of coefficients separating the finite-dimensional slope-below-one space gives bounded powers on that space as well. Its inverse powers tend to zero. Therefore
$$
             \mathcal P_{<1}S_c=\kappa_p F'(0)f_c.                   \tag{2}
$$
Indeed $f_c$ is entirely of slope $1/2$ by the two conjugate $p$-roots of its $K$-CM packets, including old multiplicities. This proof uses the exact finite-depth bounds, so an additional slope in $(1/2,1)$ cannot survive.

At the cusps the differential of (1) has no residues. For the remaining annular ends use the residue sequence for the ordinary wide open of the tame modular curve. Between proper de Rham cohomology and the annular residue space, the latter has crystalline Frobenius equal to $p$ times a permutation (after resolving fields of definition), by local degree $p$ on each punctured residue disk. The relation $U=p\Phi_{\rm crys}^{-1}$ with its finite diamond factor makes the action on this residue quotient invertible with bounded inverse powers. By (2), $U^L S_c$ tends to zero in norm. Residue equivariance now gives zero at each end. Thus $[S_c\,dq/q]$ is a class in proper parabolic cohomology. In characteristic zero this proper space has a fixed rational Hecke projector $e_{\rm CM}$ for all the tame $K$-CM systems: the semisimple unramified Hecke action on Betti cohomology separates the finitely many cuspidal systems, and this subset is stable under Galois. One may choose a single rational polynomial $E_{\rm CM}$ in finitely many good tame Hecke operators realizing the projector on proper cohomology. Omit their primes among the study primes. We use that polynomial, without asserting idempotence on the whole infinite-dimensional space of forms.

The crystalline slopes on proper $H^1$ lie in $[0,1]$, and on its $K$-CM part all slopes at these inert $p$ are $1/2$. Therefore (2) and compatibility of the quotient map with $U$ give the exact equality
$$
 e_{\rm CM}[S_c\,dq/q]=\kappa_p F'(0)[f_c\,dq/q].                  \tag{3}
$$
Coleman's quotient by $\partial M_0^\dagger$ now gives an overconvergent weight-zero primitive of $(E_{\rm CM}S_c-\kappa_p F'(0)f_c)dq/q$ on the ordinary wide open, including its supersingular annular ends. This conclusion specifies the primitive on a strict neighborhood and does not assert extension across the centers of all supersingular disks. See [Coleman, Theorem 5.4 and §6](https://wstein.org/people/coleman/papers/classical_and_overconvergent_forms.pdf) and [Darmon–Rotger, §2, diagrams (10)–(11)](https://web.mat.upc.edu/victor.rotger/docs/DR1.pdf).

There is a direct statement about the undepleted multiplicative coefficients. Write $\Phi$ now for the coefficient Frobenius followed by $q\mapsto q^p$, as in (5)–(6) of the Jacobian comparison. With its fixed global basis and its $\mathcal Z=\sum_c e_c\partial^{-1} f_c$, the exact norm extraction at every index divisible by $p$ gives
$$
 U\partial(1-(\Phi/p)^2)H_p=2\log_p(g_p)\sum_c e_c U S_c .         \tag{4}
$$
In particular the traced differential with expansion
$$
 E_{\rm CM}U\partial\{(1-(\Phi/p)^2)H_p-\beta_p\mathcal Z\}\,dq/q,
           \qquad \beta_p=2\log_p(g_p)\kappa_p F'(0),
$$
is exact in overconvergent de Rham cohomology. It is represented by a derivative of an overconvergent function since its summands are overconvergent and have zero class and zero residues. For the fully Euler-corrected expression $(1-(\Phi/p)^2)(H_p-\gamma_p\mathcal Z)$, the traced differential is identical: the difference before the trace is $\beta_p\mathcal Z^{[p]}/(p+1)$, and $U\partial\mathcal Z^{[p]}=0$. Thus one true $U$-trace suffices to identify the geometric primitive of the fixed multiplicative inputs. No overconvergence of the untraced $H_p$ was assumed.

Finally at $c=1$ the fixed form $f_1$ is nonzero. A fixed de Rham covector $\eta$ with nonzero cup against $[f_1\,dq/q]$ exists by duality. Formula (3) gives
$$
 \kappa_p F'(0)=
 \frac{\langle[S_1\,dq/q],e_{\rm CM}^{*}\eta\rangle}
      {\langle[f_1\,dq/q],\eta\rangle}.                              \tag{5}
$$
This is an equality of proper cohomology pairings on the stated inert set. The numerator still uses the full original logarithmic differential. Computing it as a nonzero regulator of fixed algebraic data, or proving its nonvanishing at infinitely many of these primes, remains open.
