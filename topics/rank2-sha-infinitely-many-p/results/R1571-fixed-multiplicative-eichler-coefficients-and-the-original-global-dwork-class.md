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
