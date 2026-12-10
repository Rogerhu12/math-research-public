# A fixed split-prime divisor series and holomorphic theta coefficients for the original first derivative

Put $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $\mathcal O=\mathcal O_K$, and $d=90$. The coordinate elliptic curve is $E_1$, with the two real, even, $\mu _6$-invariant, rigidified sections $C,B$ of $\mathcal O(90[O])$ specifying the original $E_{225}$. We use the integral angular quotient $F=D_C/D_B$ at a good inert prime $p$. We retain the fixed old exclusions in the [all-depth primitive graph and first-moment formula](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md) and the [exact finite action at level 180](2026-12-10-the-exact-level-one-hundred-eighty-action-and-the-sign-of-every-old-quaternion-graph.md). Write $g_p=(1+p\delta)/(1-p\delta)$ and $r=p+1$. In this marking $F(0)=0$ and $F'(0)\ne0$ is equivalent to finiteness of the usual $p$-primary group of $E_{225}/\mathbf Q$.

We give finitely many fixed power series with coefficients in a free abelian divisor group. A specified coefficient difference, evaluated by a single additive local character, reads the original derivative to every precision. We also give a characteristic-zero test using coefficients of holomorphic cusp forms of one fixed level. At the first layer the coefficient is at $q^{p^2}$ in weight $2p^2$.

## Fixed old weights and split-prime symbols

Let $S_0$ and $\rho$ be the finite group of reductions of rational special unitary quaternion matrices and its signed pullback action from the level-180 result. For $s\in S_0$ define
$$
 w(s)=\frac{D}{\delta}
       \big[\rho(s)(C\otimes B-B\otimes C)\big](O,O).
$$
Here $D>0$ is one fixed integer chosen to make all $w(s)$ integral. Indeed the correspondence giving $\rho(s)$ is algebraic over $K$ with its rigidified normalization: both finite covering maps are given by matrices over $\mathcal O$ after a common integral denominator, and trace along the covering is defined over $K$. The unitary formula is the same rigidified pullback and trace divided by its rational normalization. Complex conjugation on this space, followed by $(z_1,z_2)\mapsto(-z_2,z_1)$, commutes with every quaternion correspondence. This follows either from its two covering maps or termwise from the unitary formula: its antilinear map commutes with the quaternion matrix and conjugates the exponential of the area form. It exchanges $C\otimes B$ and $B\otimes C$ and fixes the evaluation point. The displayed difference is consequently purely imaginary in $K$. The fixed group is finite.

For a unit $c$ modulo $180$ and $\alpha,\beta\in\mathcal O$ write
$$
 Q(\alpha,\beta)=
 \begin{pmatrix}\alpha&-\bar\beta\\ \beta&\bar\alpha\end{pmatrix},
 \qquad t(\alpha,\beta)=N_K\alpha+N_K\beta .
$$
Define the integer array $w_c(\alpha,\beta)$ on $(\mathcal O/180)^2$ to equal $w((Q/c)^{-1}\bmod180)$ when $t(\alpha,\beta)=c^2\bmod180$ and that inverse belongs to $S_0$. Give it value zero elsewhere. We use the literal conjugation and unit relations
$$
 w_c(\bar\alpha,\bar\beta)=-w_c(\alpha,\beta),\qquad
 w_c(e\alpha,e'\beta)=w_c(\alpha,\beta)
 \quad(e,e'\in\mu_6).
                                                               \tag{1}
$$
Conjugating the rational correspondence gives the first assertion since the tensor difference has purely imaginary evaluation. For the second, scaling the first coordinate of the pair by $e$ replaces $Q$ by $\operatorname{diag}(e,1)Q\operatorname{diag}(1,\bar e)$. Scaling the second by $e'$ replaces it by $\operatorname{diag}(1,e')Q\operatorname{diag}(1,\bar e')$. Both end factors preserve the integral lattice and their pullbacks commute through the correspondence with no scalar. Their rigidified actions fix the test and the evaluation. For a rational lift of an old class these changes preserve the least denominator, hence also its quadratic normalization sign. The products of the determinants of the two end factors are one, so the conditions on membership in $S_0$ are preserved in both directions. This proves (1) even for classes on which we extended the weight by zero.

For every split rational prime $\ell$ choose one of the two ideals above it and denote that ideal by $\mathfrak l$. Let $\mathscr D$ be the free abelian group on these choices. For $x\ne0$ put
$$
 d^-(x)=\sum_{\ell\ {\rm split}}
       (v_{\mathfrak l}x-v_{\bar{\mathfrak l}}x)[\mathfrak l].
$$
Since $K$ has class number one we may choose $\lambda$ generating $\mathfrak l$. The homomorphism $L_p:\mathscr D\to K_p^-$ sending $[\mathfrak l]$ to $\log_p(\lambda/\bar\lambda)$ is independent of generators. The divisor of $x/\bar x$ proves $L_p(d^-(x))=\log_p(x/\bar x)$, since the residual factor is a sixth root of unity. In particular the simultaneous symbol and evaluation are independent of the convention for which ideal over $\ell$ comes first.

Define the fixed series and its shell difference
$$
 \mathcal C_c(q)=\sum_{\alpha\beta\ne0}w_c(\alpha,\beta)
                      d^-(\alpha\beta)\,q^{t(\alpha,\beta)},\qquad
 D_{p,h}=[q^{p^{2h}}]\mathcal C_{p^h}
         -[q^{p^{2h-2}}]\mathcal C_{p^{h-1}} .                  \tag{2}
$$
All subscripts specifying $c$ are read modulo $180$. Each coefficient is a finite integral divisor. The whole split-ideal coordinate has an explicit old theta formula. Set $\theta_a(q)=\sum_{0\ne z\equiv a\ (180)}q^{N_Kz}$. Its contributions in the first variable are
$$
 \sum_{k\ge1}\sum_{a,b\bmod180}
 \big(w_c(\lambda^ka,b)-w_c(\bar\lambda^ka,b)\big)
                  \theta_a(q^{\ell^k})\theta_b(q).
                                                               \tag{3}
$$
Add the analogous sum in the second variable, with $w_c(a,\lambda^kb)-w_c(a,\bar\lambda^kb)$ and dilation on $\theta_b$. This counts each divisibility by an ideal power exactly once. Every split $\ell$ is prime to $180$. By (1) every individual $k$ for which $(\lambda/\bar\lambda)^k\in\mu_6\bmod180$ disappears identically from (3) and its second-variable partner. Thus both the surviving classes and the complete vanishing for a trivial class are governed by a fixed finite ray group. The multiplicities at the other ray classes still involve the actual divisors.

## The marked first derivative

For $h\ge1$ and $p\nmid 6D$ in the range of the preceding graph results,
$$
 -(p+1)F'(0)\equiv
       \frac{(-1)^h\delta}{48D\,p^{h-1}\log_p g_p}
                              L_p(D_{p,h})\pmod {p^h}.           \tag{4}
$$
To check the precision, the lower coefficient in (2) removes exactly the representations with both coordinates divisible by $p$, since $d^-(p^2x)=d^-(x)$ and the residue of the normalized matrix is unchanged. Every surviving pair has both entries $p$-units, by inertness and its norm equation. Its kernel modulo $p^{2h}$ has slope $\vartheta=-\beta/\bar\alpha$. Each such norm-minus-one graph is obtained, and is represented by exactly twelve pairs. In fact the kernel determines the lattice $Q^{-1}(p^{2h}\mathcal O^2)$, equivalently the row lattice of $Q$ modulo $p^{2h}$. Two matrices with this kernel have $Q'Q^{-1}$ integral by their local elementary divisors $(1,p^{2h})$ at $p$, and by invertibility elsewhere. This is an integral unitary quaternion, hence one of the twelve norm-one integral quaternions. Conversely left multiplication by each of these units preserves the kernel, the signed old evaluation and $d^-(\alpha\beta)$, since the two coordinates are changed by units and possibly interchanged. The existence of a matrix for every slope is the primitive graph construction in the linked all-depth proof.

Write $\vartheta=\theta_0\epsilon g_p^j\bmod p^{2h}$ with $\theta_0$ Teichmüller of norm $-1$ and $\epsilon\in\mu_{p+1}$. Exact congruence of the marked slope gives
$$
 L_p(d^-(\alpha\beta))=\log_p(\alpha\beta/\overline{\alpha\beta})
       \equiv 2j\log_p g_p\pmod{p^{2h}} .
$$
The factor two comes from $\vartheta/\bar\vartheta$. As $v_p(\log_p g_p)=1$, division determines $j\bmod p^{2h-1}$. Take symmetric integer lifts of these indices. The two evaluations in the definition of $w$ give complex conjugate rows, and conjugation of the complete row sends $j$ to $-j$. Hence (2) gives
$$
 \frac{L_p(D_{p,h})}{24\log_p g_p}
   \equiv \frac{2D}{\delta}(-1)^h
                 \sum_{j\bmod p^{2h-1}} j\,b_h^{C,B}(j)
                                         \pmod {p^{2h-1}} .
$$
The signed first-moment identity gives (4). In particular the infinite usual-primary case at a retained $p$ requires $L_p(D_{p,h})\in p^{2h}\mathcal O_{K,p}$ for every $h$, and these simultaneous conditions suffice.

## A holomorphic Fourier coefficient of fixed level

For each $n>0$ consider
$$
 T_{c,n}(q)=\sum_{\alpha,\beta}
                 w_c(\alpha,\beta)(\alpha\beta)^n
                                  q^{t(\alpha,\beta)} .
$$
It is an integral linear combination of products of the unary coset theta functions with numerator $z^n$ in each variable. The polynomial $z^n$ is harmonic on the two-dimensional real lattice. Poisson summation on $180\mathcal O$ transforms the coset functions by the finite Fourier matrix of the dual lattice quotient and contributes the weight $n+1$ for each factor. The zero vector contributes zero at every cusp, also after the finite Fourier transformation. These give theta cusp forms of weight $2n+2$ on a common congruence subgroup determined by the even lattice with quadratic form $N_K$ on $180\mathcal O$. For instance one may pass to a principal subgroup in the kernel of its finite Weil representation. The same subgroup works for all $n$ divisible by six used here; the harmonic factors only change the integer weight. The coefficients of $T_{c,n}$ lie in $\delta\mathbf Q\cap\mathcal O$ by (1).

Take
$$
                  n=(p^2-1)p^{2h-2},\qquad
                  A_{p,h}=[q^{p^{2h}}]T_{p^h,n}.
$$
Then
$$
                 \frac{2}{n} A_{p,h}\equiv
                         L_p(D_{p,h})\pmod {p^{2h}}.             \tag{5}
$$
For every primitive term put $x=\alpha\beta$. The Teichmüller part of $x$ is killed by $n$. Both $n\log_p x$ and $n\log_p\bar x$ have valuation at least $2h-1$. The exponential series consequently gives
$$
 (x^n-\bar x^n)/n\equiv\log_p(x/\bar x)\pmod {p^{2h}};
$$
the quadratic-error valuation after division is at least $2(2h-1)-(2h-2)=2h$. The nonprimitive terms in $A_{p,h}$ contain $p^{2n}$, and still vanish after division by $n$ to this precision. Applying (1) to the sum of the conjugate monomials gives exactly (5). At *every* Fourier index the same conjugation argument shows that $T_{c,n}$ has coefficients divisible by $p^{2h-1}$: on unit terms the difference of powers has this valuation, and on nonunits both powers have valuation at least $n$.

It follows at each retained inert prime that
$$
 \#\Sha(E_{225}/\mathbf Q)[p^\infty]=\infty
 \quad\Longleftrightarrow\quad
              v_p(A_{p,h})\ge4h-2\quad\hbox{for every }h\ge1.   \tag{6}
$$
Already at $h=1$ this asks for an extra factor $p$ in the $q^{p^2}$ coefficient of the integral form $T_{p,p^2-1}/p$. Both its old weights and its harmonic tests have been specified over $K$.

At any fixed depth there is also a formula with linearly many weights of smaller size. Put $m=p^2-1$ and $P_h(X)=\sum_{j=1}^{4h}(-1)^{j-1}(X-1)^j/j$. On $X=1+pz$ its difference from $\log_p X$ is in $p^{2h}\mathcal O_{K,p}$, since $j-v_p j\ge 2h$ for $j>4h$ and $p>3$. Write $P_h(X)-P_h(0)=\sum_{i=1}^{4h}d_i X^i$. The subtracted rational constant cancels termwise in the difference at $x^m,\bar x^m$. In the primitive coefficient this gives
$$
 L_p(D_{p,h})\equiv\frac{2}{m}\sum_{i=1}^{4h}d_i
 \left([q^{p^{2h}}]T_{p^h,im}
       -p^{2im}[q^{p^{2h-2}}]T_{p^{h-1},im}\right)\pmod {p^{2h}} .
$$
The subtraction retains the exact lower shell for arbitrarily large $h$, even when a low weight by itself would not remove it to the required precision. Thus one may use the single coefficient (5), or an explicit finite combination of weights at most $8h(p^2-1)+2$. Neither formula supplies the failure of (6) for infinitely many study primes.
