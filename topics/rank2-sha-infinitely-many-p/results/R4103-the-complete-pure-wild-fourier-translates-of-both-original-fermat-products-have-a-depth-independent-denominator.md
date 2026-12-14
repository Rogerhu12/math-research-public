# R4103 — The complete pure wild Fourier translates of both original Fermat products have a depth-independent denominator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-complete-pure-wild-fourier-translates-of-both-original-fermat-products-have-a-depth-independent-denominator.md)。以下保留全部证明正文。

# The complete pure wild Fourier translates of both original Fermat products have a depth-independent denominator

Let $K=\mathbf Q(\sqrt{-3})$. Fix the marked CM elliptic curve, its algebraic invariant differential $\eta_0$, the old level $M$, and the four unprojected weight-one forms of the [complete angular trace](../notes/2026-12-14-a-fixed-weight-two-hecke-resolvent-generates-the-complete-primitive-angular-product-traces-of-both-rank-two-fermat-targets.md). Enlarge their fixed field of definition $F$ to a finite Galois field containing $K$ over which the curve has good reduction everywhere. The $j$-invariant is integral, so this is possible. We can take the curve itself to be a fixed $j=0$ model over $K$. Write $D$ for the CM Hecke character of the passive Fermat cubic, with $D((a))=a$ on its primary progression. For $q=19,37$ write $\nu$ for the designated cubic character for which the target $D\nu$ has rank two and the inverse-cubic companion $D\nu^{-1}$ has nonzero central value. Keep the full old Euler deletions in every row. At the center each deleted unramified Euler factor is nonzero by its complex absolute value.

Take a sufficiently large prime $p=\pi\bar\pi$ with $\pi\equiv1\bmod M$ on the fixed primary progression, and put $\rho=\pi/\bar\pi$. Use the embedding with $v_p(\pi)=1$, where $v_p(p)=1$. Choose a generator $\gamma$ of $1+p\mathbf Z_p$. For $b=n+1\ge2$ put $N=p^b$ and $L=p^n$. For primitive characters of the whole unit group write
$$
 \ell_\xi(\chi)=N^{-1}\sum_{t\in(\mathbf Z/N)^\times}\chi(t)a_{\xi,b,t},
$$
with the true cyclic quotient evaluations and pulled-back differential of the [ring class table](../notes/2026-12-14-the-original-fermat-square-differences-on-every-split-ring-class-packet-have-a-uniform-positive-mean-already-at-the-first-study-layer.md). Fix the simultaneous reciprocity convention so that the character on the first Katz factor corresponds to the Fourier index on the first row. Inverting this convention on both sides replaces $j$ by $-j$.

For $j\bmod L$ set
$$
 S_{q,b}(j)=
 \sum_{\substack{\chi|_{\mu_{p-1}}=1\\ \operatorname{ord}\chi=p^n}}
 \chi(\gamma)^{-j}\ell_\nu(\chi)\ell_{\nu^{-1}}(\chi^{-1}).
 \tag{1}
$$
There are a fixed integer $D_0>0$ and a fixed constant $C$ such that simultaneously for both targets, all depths, all shifts and all retained primes,
$$
 S_{q,b}(j)\in F,\qquad D_0p^2S_{q,b}(j)\in\mathcal O_F,\qquad
 \max_{\iota:F\hookrightarrow\mathbf C}|\iota S_{q,b}(j)|
 \le C N\log(2N).                                                     \tag{2}
$$

## The interpolation factor

Use the integral Katz series on the anticyclotomic quotient in the branch through the inverse CM character for each row, imprimitive at the same fixed old primes. Denote by $F_{q,p}(X)$ the product of the series for the first row at $X$ and the inverse-cubic row at $(1+X)^{-1}-1$. The companion has nonzero constant term: the two ordinary Euler factors there are nonzero for large $p$ by their complex absolute values. Consequently the order at the origin is exactly that of the original target. The mass of the product is zero. The variable $X$ is the ordinary principal-unit character variable throughout.

For a primitive $L$th root $\zeta$ there is a common $p$-adic unit $c_p$, independent of $q,b,j$, such that
$$
 \sum_{a\in(\mathbf Z/L)^\times}\zeta^{-ja}F_{q,p}(\zeta^a-1)
                  =c_p\rho^b S_{q,b}(j).                              \tag{3}
$$
The unit includes the square of the $p$-adic CM period associated with the chosen differential. It belongs to the local period normalization. We make no assertion of global algebraicity for it.

Indeed the character $\lambda=(D\xi\chi)^{-1}$ has the critical type $(1,0)$ in the convention of Francesc Castella, [*Generalised Kato classes on CM elliptic curves of rank 2*, Theorem 2.1.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). Conjugating the ideals in the Dirichlet series, using $D^c=\mathrm N/D$ and $(\xi\chi)^c=(\xi\chi)^{-1}$, gives $L^{[M]}(\lambda,0)=L^{[M]}(D\xi\chi,1)$. Both primes over $p$ are already ramified. The common complex differential normalization is the one in $\ell$ by the lattice formula. In particular the fixed scalar relating the algebraic CM period conventions is the same in all four rows. At the marked place the modified Euler factor is the reciprocal of the local epsilon factor. For a multiplicative character of conductor $p^b$, the epsilon factor at zero is its unramified value on $p$ to power $b$ times the unnormalized Gauss sum of its inverse unit character, in a fixed conductor-zero additive character and self-dual measure. This formula follows by subdivision into the residue classes of $(\mathbf Z/p^b)^\times$ in Tate's local functional equation. An opposite choice of sign in the additive character multiplies the two unit-character factors reciprocally.

In the product the finite old characters are inverse and so are the varying ring class characters, including their values on a uniformizer. The unramified character left in the two factors has value $D(\mathfrak p)^{-2}=\pi^{-2}$. The two Gauss sums multiply to $\chi_{\mathfrak p}(-1)p^b=p^b$ for these pure wild characters. The product of the reciprocals is $\pi^{2b}/p^b=\rho^b$. The remaining factor in (3) is the common squared period times a fixed algebraic normalization, a unit away from finitely many primes. In particular (3) involves no depth-dependent phase indexed by $j$.

Write $m_{q,n}(j)$ for the class masses of the bounded integral measure corresponding to $F_{q,p}$ on $\gamma^{\mathbf Z_p}$. Orthogonality and subtraction of the parent level give
$$
 c_p\rho^{n+1} S_{q,n+1}(j)
  =p^n m_{q,n}(j)-p^{n-1}m_{q,n-1}(j\bmod p^{n-1}).
 \tag{4}
$$
The right side has valuation at least $n-1$. Thus $v_p(S_{q,b}(j))\ge-2$ in the chosen embedding.

## Descent and the other finite places

Over $F$ the CM Galois action on the two eigenlines of $E[N]$ is diagonal. A change of Galois label multiplies every slope by one common unit. In the product of opposite characters its phases cancel. Galois also permutes the primitive characters through its action on their values, including the shift in (1). This proves $S_{q,b}(j)\in F$.

Here is an independent local argument for all places over $p$. It avoids making an identification of the two local CM periods. Work over the completed maximal unramified extension of the local field, adjoining a primitive $N$th root to evaluate the points. The two marked CM lines split the ordinary $p$-divisible group of the original canonical lift into its multiplicative and étale parts. Choose bases once at this place. A unit slope determines the subgroup generated by $(\zeta_N^s,1/N)$ in these coordinates, where $s=c t^\epsilon\bmod N$, $c$ is a unit common to all slopes, and $\epsilon=1$ or $-1$. Interchanging the CM lines interchanges these choices. The $N$ sections of the subgroup have pairwise distinct reductions. Its closure is finite étale. All slopes consequently lead to the same reduced quotient with the same prime-to-$p$ marking; their pullbacks on integral differential lattices are isomorphisms.

In the Serre–Tate parameter for that marked reduced quotient the points have coordinates $Q=\zeta_N^{\pm s}$. To see the coordinate and differential simultaneously, start with the split extension of $\mathbf Q_p/\mathbf Z_p$ by $\mu_{p^\infty}$ and quotient by the indicated cyclic graph. With the quotient multiplicative line identified by the isogeny, the quotient étale coordinate is $N$ times the old one. Its section at $1/p^k$ lifts to the old section at $1/(Np^k)$. Multiplication by $p^k$ on that lift gives the class of $(1,1/N)$, identified in the quotient with $(\zeta_N^{-s},0)$. The resulting Kummer extensions of the étale basis have parameter $\zeta_N^{-s}$ (or its inverse with the dual convention). The canonical differential pulled back from the multiplicative formal group is unchanged by this isogeny, up to a common unit for the chosen base differential. In particular the integral Serre–Tate expansion of each fixed form in the canonical differential supplies an integral series $A_\xi(Z)$ with
$$
                     a_{\xi,b,t}=A_\xi(\zeta_N^{c t^\epsilon}-1).
$$
One can change $c$ by a sign or a change of basis. Here the series and the base units may depend on the place and the depth; only integrality is needed. The integrality of these expansions follows by evaluating the integral Hodge sections on the formal ordinary deformation with its trivialized multiplicative group. Fixed bad primes were excluded at the outset.

By the elementary Amice correspondence $A_\xi$ is the transform of a bounded integral measure on $\mathbf Z_p$. For primitive $\chi$ its Fourier transform over $t$ therefore has a factor $N^{-1}\tau(\chi^\epsilon)$ times a character of $c$ and the integral of the inverse unit character against that measure. Indeed the inner Gauss sum is zero for nonunits $x$ and is a unit-character multiple of $\tau(\chi^\epsilon)$ for $x\in\mathbf Z_p^\times$. In the product of the two rows the characters of $c$ cancel, and the Gauss pair contributes $N$, since the character is pure wild. Hence the right side of (1) equals $N^{-1}$ times the primitive trace of the bounded integral multiplicative convolution of the two restricted measures, using inversion on one factor and full trivial tame projection. Orthogonality puts this trace in $p^{n-1}\mathcal O$. It follows once again that $v(S_{q,b}(j))\ge-2$, now for every place $v\mid p$. In the Katz normalization the local factor on the exchanged side uses $\bar\pi/\pi$ in place of $\pi/\bar\pi$, with valuation $+1$ at that side. The direct local calculation accommodates both orientations and arbitrary conjugate old markings.

At any finite place away from $p$, the quotient isogeny has degree prime to the residue characteristic and induces an isomorphism on integral invariant differentials of the two good models. A fixed scalar clears $\eta_0$ relative to the Hodge lattice in all the evaluations. A second fixed scalar extends the finitely many algebraic modular forms across an integral proper compactification of their fixed moduli of full markings, as sections of the Hodge line. This is extension of a section on the generic fiber of a proper model after clearing a denominator, or follows from the integral $q$-expansion principle. One may use a finite full auxiliary level and the normalized compactification at the old level primes. Properness extends the marked point after finite extension, and at a point with potentially good reduction the Hodge module is the invariant-differential module of its good model. Thus $a_{\xi,b,t}$ have bounded denominators away from $p$. All other factors of (1) away from $p$ are integral. Together with the marked-place arguments this proves the integrality statement in (2).

## Archimedean bound

In each complex embedding the weights and markings belong to finitely many conjugate old data. The periods of $\eta_0$ contribute fixed constants. If $\lambda_1(L_t)$ is the shortest nonzero length in the lattice of index $N$ determining the quotient, its cusp height is $\ll N/\lambda_1(L_t)^2$ on the fixed modular curve (using the maximum over its finitely many cusps). The weight-one Petersson norm satisfies $y|f_\xi|^2\ll1+\mathrm{ht}$ since the form is holomorphic at every cusp. The relation between it and the algebraic differential evaluation is $|a_{\xi,b,t}|^2\ll N(1+\mathrm{ht}(x_{b,t}))$, since the covolume of the outgoing lattice $N^{-1}L_t$ is a fixed constant divided by $N$.

For $1\ll A\ll\sqrt N$ there are $\ll A^2$ slopes with a nonzero vector of length at most $A$. Write the vector as $p^k\beta$ with $\beta$ not divisible by rational $p$. For $k<b$ its two split coordinates must both be units for a unit slope to occur. It then specifies the slope modulo $p^{b-k}$, hence at most $p^k$ possibilities at level $b$. There are $\ll (A/p^k)^2$ possibilities for $\beta$ whenever the range is nonempty, by packing in the fixed lattice. The resulting geometric sum proves the count. The case $k\ge b$ is excluded in the given range for all large $N$. Summation in dyadic ranges gives $\sum_t \mathrm{ht}(x_{b,t})\ll N\log(2N)$. Plancherel for the full unit group consequently bounds $\sum_\chi|\ell_\xi(\chi)|^2$ by $C N\log(2N)$ when the sum is restricted to any subset of primitive characters. Cauchy–Schwarz in (1) proves the archimedean estimate.

## The original quadratic coefficient

Successive addition in (4) recovers the whole measure:
$$
 p^n m_{q,n}(j)=c_p\sum_{k=1}^n
           \rho^{k+1} S_{q,k+1}(j\bmod p^k).
 \tag{5}
$$
The initial term is zero by the vanishing of the original target central value. Since $p>3$, $\binom{x}{d}$ for $0\le d\le3$ is integral and takes a constant value modulo $p^n$ on each class modulo $p^n$. In particular
$$
 [X^2]F_{q,p}(X)\equiv
              \sum_{j=0}^{p^n-1}\binom j2 m_{q,n}(j)\pmod {p^n}.
 \tag{6}
$$
Thus the depth-independent denominator in (2) applies to the actual primitive data of the specified original quadratic coefficient. At $j=0$ the full angular trace of the preceding note is the sum over **all** $p-1$ tame characters of the analogous primitive signed sums for $19$ and $37$; (1) is only the trivial tame summand. Equation (6) still requires a nonzero original quadratic coefficient for infinitely many study primes.
