# R1533 — 普通原平均的固定CM矩阵与同一特征零整解

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md)。以下保留全部证明正文。

# The ordinary Teichmüller average of the original marked elliptic function and its rank in fixed CM jet matrices

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=dx/(2y)$ and $\Lambda=\Omega\mathcal O_K$ with $\Omega$ purely imaginary. Write $\eta$ for the finite part of the arithmetic Hecke character $\psi$ of conductor $(90)$. Use all 648 points $\mathcal A=(\ker\eta)\Omega/90$ with the original orientation. The fixed rational function is
$$
 G(P)=\sum_{A\in\mathcal A}\left(Z_A-\frac{x(A)^2y(A)}
                                      {x(P)^3-x(A)^3}\right),
 \qquad Z_A=\zeta(z_A)-\bar z_A/A_\Lambda .
$$
It is the exact sixfold average of the original elliptic logarithmic derivative before smoothing, as in [the holomorphic comparison](../notes/2026-12-09-pure-holomorphic-values-from-the-actual-local-elliptic-unit-and-two-finite-sums-over-its-original-marks.md). Its value at zero vanishes by $L(E,1)=0$. Work in the Néron parameter $t=-x/y$ when defining a matrix over a fixed number field. At the finitely many excluded primes we impose no matrix assertion.

For an ordinary split study prime $p$, put $Q=p-1$. Let $\mathscr A_p G=(p-1)^{-1}\sum_{\epsilon\in\mu_{p-1}}G\circ[\epsilon]$ in the height-one formal group. These endomorphisms are integral at $p$. If the usual group $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, then
$$
                  \operatorname{ord}_t(\mathscr A_pG\bmod p)
                          \ \ge\ 5(p-1).                             \tag{1}
$$
Unconditionally the lower bound is $3(p-1)$. At an inert prime use $Q=p^2-1$ and the corresponding Lubin–Tate Teichmüller group. The same bounds with that $Q$ follow from the cited holomorphic comparison. In the inert case even nonzero $p$-torsion in the usual primary group suffices for the stronger bound. Below the average at either reduction type is represented by ranks of fixed characteristic-zero matrices in the original algebraic jet coordinate.

## From the one-sided ordinary main conjecture to a zero in the additive variable

Mark $\mathfrak p\mid p$ and set $\pi=\psi(\mathfrak p)$, so $\pi\bar\pi=p$ and $\pi$ has valuation one at the marked place. Let $I$ denote the completed unramified integer ring. Choose the ordinary isomorphism $\iota:\widehat{\mathbf G}_m\to\widehat E$ over $I$ in the differential normalization of Coates–Liang–Sujatha, so the additive uniformizer is $z=\Omega_p\log(1+u)$ with $\Omega_p\in I^\times$. The integral power series $G(\iota(u))$ is the Amice transform of an $I$-valued measure $\mu$ on $\mathbf Z_p$. The transform of $\mu$ restricted to $\mathbf Z_p^\times$ is, on writing $P=\iota(u)$,
$$
                     G^\circ(P)=G(P)-(\pi/p)G([\pi]P).              \tag{2}
$$
Indeed the projection onto $p\mathbf Z_p$ is the average of the $p$ translates by the connected kernel $E[\mathfrak p]$ in the multiplicative coordinate. For the completed zeta function, summing its translates by this kernel gives $\pi Z(\pi z)$. Poles, residues and the antiholomorphic part determine the identity up to a constant and oddness removes the constant. Apply this to every translated old point before the sixfold average. One has $\eta(\pi)=1$, since $\pi=a\eta(a)$ for a generator of $\mathfrak p$ and $\eta(v)=v^{-1}$ on $\mu_6$. Hence $\pi\mathcal A=\mathcal A$. Formula (2) includes the complete ordinary Euler correction, and $\pi/p=1/\bar\pi$ is integral.

Put $\gamma=1+p$, $\Gamma=1+p\mathbf Z_p$ and $\langle x\rangle=x/\omega_{\rm Teich}(x)$ for $x\in\mathbf Z_p^\times$. Average $\mu|_{\mathbf Z_p^\times}$ by all the Teichmüller multiplications with their probability measure, and identify the resulting measure with its pushforward to $\Gamma$. Write $C(X)\in I[[X]]$ for this multiplicative measure in the coordinate $[\gamma]=1+X$. With $H_p$ the series of Coates–Liang–Sujatha one has the exact equality
$$
 C(X)=\frac{90}{\Omega_p}(1+X)^{\log_p\langle90\rangle/\log_p\gamma}
                               H_p(\gamma(1+X)-1).                  \tag{3}
$$
For integers $k\ge0$ divisible by $p-1$ the moment of the restricted measure at $x^k$ is
$$
 \Omega_p^k(1-\pi^{k+1}/p)\, k!(90/\Omega)^{k+1}
                              L(\bar\psi^{\,k+1},k+1).
$$
Here $6\mid k$, as $p$ splits in $K$. For positive $k$ the fixed primitive lattice sum is absolutely convergent. Its terms identify with the ideal sum by the unique generator in $\ker\eta$. For $k=0$ use the established central value. The conductor at these indices is still $(90)$. Multiplicative evaluation is $X=\gamma^k-1$. Proposition 2.4, equation (28) of the cited paper gives (3) at all these points, since $90^k=\langle90\rangle^k$. Uniqueness follows by their accumulation in the open disk. In particular the additive variable $u$ of the fixed elliptic function and the variable $X$ of the one-sided characteristic series have different meanings.

Let $d=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. Then $C(X)\in X^d I[[X]]$. Indeed Theorem 2.5 and (31)–(32) of Coates–Liang–Sujatha give the lower bound by the $\mathfrak p$-Selmer rank, and (37) identifies its excess above the Mordell–Weil rank with this rational corank. Their parity argument after (37) shows that a positive excess here is at least two, since $E$ has sign $+1$ and rank two. These inputs apply with the one-sided extension unramified outside $\mathfrak p$ at every sufficiently large good split prime. [Coates–Liang–Sujatha, §2, especially (24), (26)–(28), (32) and (37)](https://arxiv.org/pdf/0901.3832#page=6)

A power $X^d$ in the multiplicative measure acts on its additive Amice transform as $(\rho_\gamma-1)^d$, where $\rho_\gamma f=f\circ[\gamma]$. After dividing $C(X)$ by $X^d$, first lift that remaining bounded measure on $\Gamma$ to the units using the same probability measure on the Teichmüller group. Its additive transform is integral and invariant under that group. In a parameter $v$ with $[\epsilon]v=\epsilon v$ its nonconstant part starts in degree at least $Q$. Such a parameter is obtained by averaging $\epsilon^{-1}[\epsilon](t)$, and has unit linear coefficient. Modulo $p$, $[\gamma](v)-v$ has order $p$: this follows in multiplicative coordinate from $(1+u)^{1+p}-1=u+u^p+u^{p+1}$, and is preserved by an integral invertible change of parameter. Thus each $\rho_\gamma-1$ kills the constant and raises the order of every nonconstant monomial by at least $Q$. The tame average of $G^\circ$ has order at least $(d+1)Q$. By (2) this is also a lower bound for $\mathscr A_pG$ itself. Indeed its constant is zero and $[\pi](v)$ modulo $p$ has order $p$, so composing a nonzero series of positive order with $[\pi]$ strictly increases its order. This proves (1).

There is also exact information in this argument. Let $e=\operatorname{ord}_X(C(X)\bmod p)$, with $e=\infty$ if the reduction is zero. For $1\le e<p$ the two tame averages just considered both have order exactly $(e+1)Q$. The probability measure on the Teichmüller orbit of $1$ has first nonconstant order precisely $Q$ in its additive transform: in the multiplicative parameter its degree-$Q$ coefficient modulo $p$ is $(p-1)^{-1}\sum_{x=1}^{p-1}\binom{x}{p-1}\ne0$, with the lower positive coefficients zero. For the latter assertion the coefficients of $\binom{x}{j}$ for $0<j<p-1$ have zero constant as polynomials in $x$, so their sums on the multiplicative group vanish. A unit in $I[[X]]$ multiplies this leading term by its constant after applying the substitution $X\mapsto\rho_\gamma-1$. When applying $e$ further differences, the leading coefficients at the successive powers $Q,2Q,\ldots,eQ$ are multiplied by a fixed nonzero scalar and the successive exponents. All these exponents are nonzero modulo $p$. This proves the assertion including the absence of a leading cancellation. Conversely a nonzero coefficient of degree at most $4Q$ in the tame average suffices for finiteness of the ordinary usual primary group.

## A fixed matrix on one weight space

For the inert side, the fixed function $G$ above is exactly (1) of the holomorphic comparison. Its integral Honda coordinate makes the Teichmüller action linear. The conclusions (5)–(6) there imply that the degree-$Q,2Q$ coefficients of $G$ vanish modulo $p$ for every sufficiently large inert prime. So do the degree-$3Q,4Q$ coefficients if $\Sha(E/\mathbf Q)[p]\ne0$. The tame average selects precisely these weights, proving the two inert assertions. In both reduction types the formal multiplicative endomorphism $[1+pb]$, $b$ integral locally, differs from the identity in order at least $Q+1$ modulo $p$, by the height of the formal group.

For a fixed algebraic CM integer $\alpha$ write $\rho_\alpha$ for pullback on $V_m=\mathcal O[[t]]/(t^m)$, where the coefficient ring is that of a fixed number field with all fixed bad denominators inverted. Each of its entries is independent of the study prime. So is multiplication $M_G$ by the fixed rational function $G$. Start with any finite list $\alpha_i$ of CM integers which are units at the chosen study prime and whose reductions generate $\mathbf F_{Q+1}^\times$. For the split case this is $\mathbf F_p^\times$; for the inert case it is $\mathbf F_{p^2}^\times$. Take fixed algebraic integers $b_i$ whose reductions at this prime are linearly independent over that residue field. Fix $0\le a<m$, $m\le5Q$, and define
$$
 T_{m,a}=\sum_i b_i(\rho_{\alpha_i}-\alpha_i^a)^5,\qquad
 D_{m,a}=\begin{pmatrix} T_{m,a}&M_G\\0&T_{m,a}\end{pmatrix}.        \tag{4}
$$
Only $m,a$ vary in this characteristic-zero family.

Over the residue field extension write $V_{m,a}$ for the tame-weight subspace spanned in a linearizing parameter by the monomials of exponents $i<m$, $i\equiv a\bmod Q$. Put $d_a=\dim V_{m,a}$ and $\Pi_a$ for projection to this subspace. Each $\rho_{\alpha_i}$ commutes with all the local tame automorphisms. On a monomial of degree $u$ its diagonal coefficient is $\bar\alpha_i^{\,u}$. On a weight with $\bar\alpha_i^u=\bar\alpha_i^a$, subtracting that scalar raises each term by $Q$ or more: the remaining principal unit is $1+pb$ and the preceding order bound applies. Thus the fifth power in (4) kills the whole $a$ weight, since $m\le5Q$. On every other weight at least one of the residues $\bar\alpha_i^{\,u}-\bar\alpha_i^a$ is nonzero. Independence of the $b_i$ ensures that the triangular diagonal of $T_{m,a}$ is nonzero there. Its kernel and a complement to its image are both exactly $V_{m,a}$.

It follows by solving the two block equations that
$$
 \operatorname{corank}_{\bar k}D_{m,a}
      =2d_a-\operatorname{rank}_{\bar k}(\Pi_a M_G|_{V_{m,a}}).
                                                                     \tag{5}
$$
The compression in (5) is precisely multiplication by $\mathscr A_pG$ on that weight. In particular the ordinary bad assumption in (1), or the inert nonzero $p$-torsion assumption above, gives corank $2d_a$ for every $a$. For $m=4Q+1,\ a=0$, it gives corank ten. In the absence of such an assumption the exact compression can detect the two coefficients at $3Q,4Q$. For instance if the first of them is nonzero then the compression in that example has rank two, and if only the second is nonzero it has rank one. All these ranks concern the same fixed Néron jet lattice, after an invertible change of local coordinates. They use neither the distinguished polynomial cutting out a finite flat torsion group nor a divided-power basis with nonintegral coordinate changes.


A characteristic-zero check is useful for interpreting (5). Write
$$
 \tau_j(a)=\sum_i b_i(\alpha_i^j-\alpha_i^a)^5 .
$$
For the two fixed lists below the $b_i$ are independent over $K$, and at least one $\alpha_i$ has infinite order. In the additive parameter the diagonal values of $T_{m,a}$ are $\tau_j(a)$, zero exactly for $j=a$. Since $G(0)=0$, the characteristic-zero corank of (4) is exactly two. Deleting row and column $a$ in each of the two blocks, in the Néron parameter itself, gives the nonzero maximal minor $\prod_{j\ne a}\tau_j(a)^2$, by triangularity. The full determinant is zero. The displayed minor alone carries no information about $G$.

For $a=0$ this can be made precise over any good integer DVR. Put $\tau_j=\tau_j(0)$, and let $f(0)=0$ be the unique characteristic-zero solution of $T_{m,0}f=G\bmod t^m$. Its additive-coordinate series is $\sum_{1\le j<m}([z^j]G)\,z^j/\tau_j$, reexpanded in $z=\log_E(t)$. If $\delta_m=\max(0,\max_{j<m}-v([t^j]f))$, the valuation of the ideal of all maximal minors equals
$$
                    2\sum_{1\le j<m}v(\tau_j)-\delta_m .            \tag{6}
$$
Indeed the right nullspace is spanned by $(1,0),(-f,1)$. The left nullspace is spanned by the two coordinate constant-term evaluations, as $T_{m,0}$ and $M_G$ each have zero constant term. Complementary maximal minors of a matrix of corank two are a common scalar times the products of the two-by-two Plücker coordinates of these two nullspaces. This follows from the rank-one exterior power in degree $2m-2$. The omitted-row-and-column minor above fixes the scalar, since both corresponding normalized Plücker coordinates are units. The right coordinates have minimum valuation $-\delta_m$ and the left ones have minimum zero. Formula (6) accounts for the divisors already forced by the CM operator.

## The fixed lists and the number of primes

One can implement (4) on infinite sets without presuming that any prescribed integer is a primitive root for infinitely many primes. We give the quantitative ranges because they affect any determinant estimate.

For ordinary primes take a generator of $\mu_6$ and five distinct positive rational primes as the six $\alpha_i$. Use $b_i=1,\zeta_7,\ldots,\zeta_7^5$. Take $p\equiv7\bmod36$ and $p\equiv3\bmod7$. These split in $K$, both $2$ and $3$ occur to exponent one in $p-1$, and the $b_i$ are independent in the residue field over $\mathbf F_p$. In every sufficiently large interval $[X/2,X]$ there are $\gg X/(\log X)^2$ such primes for which every prime divisor of $p-1$ other than $2,3$ exceeds $X^{1/5}$. Indeed sieve out the congruence $p=1\bmod l$ for primes $l\nmid 36\cdot7$. The progression excludes $7\mid p-1$. The local sieve densities are $1/(l-1)$, of dimension one. Bombieri–Vinogradov supplies distribution up to $D=X^{1/2}/(\log X)^B$ in the fixed progression, with total error $O_A(X/(\log X)^A)$ on choosing $B$ large. At $z=X^{1/5}$ the lower linear sieve is positive since $\log D/\log z\to5/2>2$. The main factor is $\asymp1/\log z$ times the prime count in the fixed progression. [Iwaniec, Rosser's sieve, Theorem 1 and §2.2](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf)

If the five rational primes and $\mu_6$ fail to generate the residue group at one of these primes, their index has a prime factor $l>X^{1/5}$. The group generated by the five rational primes has size at most $X^{4/5}$. For a fixed list of $d$ multiplicatively independent algebraic numbers, the number of rational primes at which its reduced subgroup has order at most $Y$ is $O(Y^{1+1/d})$ outside fixed bad primes. For each such prime two products with exponent vectors in a box of side $\lceil Y^{1/d}\rceil+1$ agree upon reduction. Take the product of the numerators of $\prod_i\alpha_i^{e_i}-1$ over all nonzero difference vectors in the doubled box, and norm to $\mathbf Q$. Its logarithmic size is $O(Y^{1+1/d})$ by the elementary height bound; each numerator is nonzero. This proves the estimate, including for elements with fixed denominators. With $d=5$ the exception is $O(X^{24/25})$. Thus the stated ordinary lower count also holds with joint generation.

For inert primes choose ten distinct split rational prime norms, one of them $7$, and one integral generator of a prime above each of them in $K$. Use these ten generators and a generator of $\mu_6$ for the list, with $b_i=1,\zeta_{23},\ldots,\zeta_{23}^{10}$. Let $p\equiv5\bmod72$, $p\equiv3\bmod7$, and choose a primitive residue class modulo $23$ for $p$. Thus $p$ is inert, $v_3(p^2-1)=1$, and the degree of $\zeta_{23}$ over $\mathbf F_{p^2}$ is eleven. The norm-$7$ entry is a nonsquare in $\mathbf F_{p^2}^\times$, since its norm $7$ is a nonsquare modulo $p$ by quadratic reciprocity. It gives the full $2$-primary factor, and $\mu_3$ gives the $3$-part. Neither $7$ nor $23$ divides $p^2-1$.

Now sieve the two residue classes $p=\pm1\bmod l$ away from the fixed modulus. The local densities $2/(l-1)$ give dimension two. The required weighted remainder bound at the same level $D$ follows by Bombieri–Vinogradov with the elementary divisor-weight Cauchy–Schwarz argument, as worked out in Cohen, §1.1, Lemma 1.4: there are at most $2^{\omega(d)}$ forbidden residue classes for squarefree $d$, and the fixed progression is incorporated by CRT. In particular that argument permits the $3^{\omega(d)}$ remainder weight of the lower sieve. Take $z=X^{1/10}$, so the sieve parameter tends to $5$ and exceeds the stated positive lower-sieve threshold $4.42$. This gives $\gg X/(\log X)^3$ primes for which every further prime divisor of $p^2-1$ exceeds $X^{1/10}$. Only this choice of $z$ is used here. [Cohen, Primitive roots in quadratic fields II, Lemmas 1.4–1.5](https://arxiv.org/pdf/math/0501120#page=6)

If the subgroup misses any $l>X^{1/10}$ dividing $p-1$, all ten norms are $l$th powers in $\mathbf F_p^\times$, and their subgroup has size at most $X^{9/10}$. If $l\mid p+1$, the same bound, up to an absolute factor, applies to the ten conjugate ratios in the norm-one group. Both lists are multiplicatively independent, by the valuations at their distinct supporting primes. The small-order estimate with $d=10$ removes $O(X^{99/100})$ primes. This proves the inert lower count with joint generation. The cyclotomic coefficients in each of the two cases are independent over $K$ in characteristic zero as well: the quadratic subfields of the two auxiliary cyclotomic fields have discriminants $-7,-23$, respectively.

## The integral equation in every degree at an ordinary prime

A stronger comparison holds if at least one of the fixed entries satisfies $v_p(\langle\alpha_i\rangle-1)=1$ at the selected split prime, in addition to the joint generation and residue independence above. No count of primes with this extra condition is used. Here take exponent four and $a=0$:
$$
 L=\sum_i b_i(\rho_{\alpha_i}-1)^4,\qquad
 f(t)=\left.\sum_{j>0}\frac{[z^j]G}{\sum_i b_i(\alpha_i^j-1)^4}
                              z^j\right|_{z=\log_E(t)} .             \tag{7}
$$
The two series $G$ and $f$ in (7) are fixed characteristic-zero series in the Néron parameter. The algebraic denominators in the formula for $f$ are nonzero. It is the unique solution to $Lf=G$ with $f(0)=0$. At the specified prime one has
$$
              f(t)\in I[[t]]
                         \quad\Longleftrightarrow\quad
              C(X)\in X^4 I[[X]].                                   \tag{8}
$$
Hence an infinite ordinary usual primary group forces integrality of the whole fixed series (7) at that prime.

For the proof, decompose integral functions into their $p-1$ tame weights, using the integral projectors. On the nontrivial weights $L$ is an integral automorphism: it is triangular in the formal parameter with diagonal coefficient a unit at every degree in that weight, by the same independence and generation argument as in (4). Recursion in the degree gives the inverse on the whole power-series lattice. On the invariant weight, for measures supported on the units, $L$ acts as multiplication in the $\Gamma$-algebra by
$$
 \sum_i b_i\big((1+X)^{\log_p\langle\alpha_i\rangle/\log_p\gamma}-1\big)^4
                                   =X^4 U(X),\qquad U(0)\in I^\times .
$$
Residue independence of $b_i$ and the extra principal-unit assumption prove the last assertion. If $f$ is integral, its additive measure exists on $\mathbf Z_p$. Restrict its measure to the units and take the tame average. These operations commute with each $\rho_{\alpha_i}$, so (3) gives the forward implication. Conversely if $C/X^4$ is integral, use its quotient by $U(X)$ to produce an integral tame-invariant solution to $Lf^\circ=\mathscr A_pG^\circ$. Subtract its constant as $L$ kills constants. The operator $1-(\pi/p)\rho_\pi$ is an integral automorphism on series with zero constant: on each finite jet, $\rho_\pi$ is triangular with diagonal $\pi^i$ for $i>0$ and is topologically nilpotent. The resulting integral inverses are compatible in the degree. It commutes with $L$, and (2) now gives an integral solution on the full tame-invariant branch. Adding the other branches gives the unique zero-constant solution (7), proving (8).

For fixed $m,a$ with $a<m$, the entries of (4) have logarithmic heights $O(m)$ in the fixed coefficient field, by convergence of the finite list of algebraic germs at the archimedean and excluded finite places. The scalars $\alpha_i^a$ obey the same estimate, and all other places are integral. Thus every nonzero minor has logarithmic height $O(m^2)$. Formula (5) counts only $d_a$ monomials per weight and per block. Testing all $a$ separately introduces the corresponding matrices and their heights. In (6) the explicit scalar factors can already contribute before any condition on $G$ is imposed. The sieve counts above are lower bounds of order $X/(\log X)^2$ and $X/(\log X)^3$, respectively; they do not establish positive density. Even if order-$m$ rank loss could be obtained from a single size-$O(m)$ matrix at every ordinary prime in a family of size only $m/(\log m)^2$, the guaranteed valuation contribution weighted by $\log p$ on a dyadic interval would have size $m^2/\log m$. No contradiction with the present height bound or infinitude of nonintegral primes for (7) follows. An original ordinary prime with a nonzero third- or fourth-weight coefficient in (1), or a nonintegral (7) under the conditions of (8), does give finiteness at that prime.
