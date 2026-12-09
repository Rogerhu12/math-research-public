# R1539 — 仅检测原ordinary证书的固定椭圆Hurwitz级数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md)。以下保留全部证明正文。

# An elliptic Bernoulli–Hurwitz series with integral coefficients at inert primes and the original ordinary fourth-order test

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\delta^2=-3$, the marked CM character $\psi$ and the differential $dx/(2y)$. Write $t=-x/y$, $z=\log_E(t)$ and $t_E(z)=\exp_E(z)$ in this coordinate. The original elliptic function and its coefficients are
$$
 G(P)=\sum_{A\in\mathcal A}
  \left(Z_A-\frac{x(A)^2y(A)}{x(P)^3-x(A)^3}\right),\qquad
       G(\exp_E z)=\sum_{n\ge1} a_n z^n .
$$
Here $\mathcal A=(\ker\eta)\Omega/90$ is the complete primitive orbit of 648 points. In particular $G(0)=0$, $a_n/\delta\in\mathbf Q$ and only $6\mid n$ occur. All local restrictions on this factor will use the original measure of $G$ and its primitive orbit. See [the ordinary Teichmüller comparison](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md) and [the scalar Bernoulli and Gauss tests](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md).

Define rational elliptic Bernoulli–Hurwitz numbers by
$$
            J(z)=\frac{1}{t_E(z)},\qquad
              zJ(z)=\sum_{n\ge0} H_n z^n/n!,\quad H_0=1 .          \tag{1}
$$
The function in (1) is prescribed by the Néron parameter. The auxiliary logarithm used in the final answer is also independent of $p$. Let $A_m$ denote the coefficients of the classical Hecke series of $\psi^5$, with ideals prime to the fixed conductor, and put
$$
                l_5(T)=\sum_{m\ge1} A_m T^m/m .
$$
Its coefficients are rational and $A_m$ are integers by conjugate pairing and integrality. It has leading coefficient one. Removing the Euler factors of the fixed bad places throughout gives the same arguments. Our series is
$$
    \mathscr H(T)=\left.\frac{d}{dz}\sum_{n\ge1}a_n
                       (H_n/n)^4 z^n\right|_{z=l_5(T)} .             \tag{2}
$$
It belongs to $\delta\mathbf Q[[T]]$ and has constant term zero.

At every sufficiently large good split prime, with the original marked place and the unramified integer ring $I$, and at every sufficiently large inert prime, one has respectively
$$
 \begin{split}
     \mathscr H(T)\in I[[T]]
       &\quad\Longleftrightarrow\quad C_p(X)\in X^4 I[[X]],\\
     \mathscr H(T)/\delta&\in\mathbf Z_p[[T]]\quad
                                 \text{at inert }p.                 \tag{3}
 \end{split}
$$
Here $C_p$ is exactly the trivial tame component of the *original* unit-restricted measure, in the multiplicative coordinate $[\gamma]=1+X$ with $\gamma=1+p$. In particular every sufficiently large prime in the reduced denominator of a coefficient of $\mathscr H/\delta$ is a split prime of finite usual primary group. If only finitely many good split primes have finite usual primary group, then a single fixed finite set $S$ suffices for all the coefficients of $\mathscr H/\delta$ to lie in $\mathbf Z[1/S]$.

## The elliptic smoothing and its single ordinary pole

Fix a good split $p>5$, mark $\mathfrak p$, and write $\pi=\psi(\mathfrak p)$ with $\pi\bar\pi=p$ and $v_p(\pi)=1$. On the ordinary connected group use the Igusa isomorphism $\iota:\widehat{\mathbf G}_m\to\widehat E$ over $I$, normalized so that $z=\Omega_p\log(1+u)$ with $\Omega_p\in I^\times$. For any integral power series in $u$ its bounded additive Amice measure on $\mathbf Z_p$ will be used with this same choice. We use $J$ also for the algebraic function $-y/x$ on $E$.

Take a positive integer $c>1$ generating $(\mathbf Z/p^2)^\times$. The series of $J_c=J-cJ\circ[c]$ at zero is integral: in the parameter $t$ its two simple singular terms cancel, and $[c]t/(ct)$ is a unit series. On $E$, the residues of $J(z)\,dz=-dx/(2x)$ are $1$ at $O$ and $-1/2$ at each of the two nonzero points of $E[\delta]$. Thus on the connected $p$-kernel the following meromorphic identity, including its scale, holds:
$$
       \sum_{V\in E[\pi]}J(P+V)=\pi J([\pi]P).                       \tag{4}
$$
Indeed $[\pi]$ permutes the two nonzero old poles, and at every pullback pole the two sides have the same residue for the invariant differential. Their difference is constant; inversion changes its sign, so it is zero. The same identity holds for $J_c$ because $[c]$ permutes $E[\pi]$. Thus the projection to units of the bounded measure $\beta_c$ of $J_c(\iota(u))$ has transform $J_c(P)-(\pi/p)J_c([\pi]P)$. This follows by averaging the $p$ translations of the multiplicative coordinate. This is the Euler operation on the auxiliary kernel. On $G$ itself it is still $G-(\pi/p)G\circ[\pi]$ with the original old orbit.

In the total quotient ring of the multiplicative measure algebra of $\mathbf Z_p^\times$ define
$$
        B_{E,p}=\frac{x^{-1}\beta_c|_{\mathbf Z_p^\times}}{1-[c]} .
$$
For every integer $n>0$ its value at the character $x^n$ is
$$
 B_{E,p}(x^n)=
    \Omega_p^{n-1}(1-\pi^n/p)H_n/n.                                \tag{5}
$$
In fact the $(n-1)$st moment of the unprojected $\beta_c$ is $\Omega_p^{n-1}(1-c^n)H_n/n$ by (1); (4) gives just the displayed Euler factor, while $1-[c]$ evaluates to $1-c^n$. This shows independence of the smoothing in the total quotient ring by uniqueness on each component.

One also has an exact integral comparison that pays the polar residue of (5). In the Igusa variable write
$$
 J(\iota(u))=\Omega_p^{-1}u^{-1}+R(u),\qquad R(u)\in I[[u]] .
$$
This follows by inverting $t(\iota(u))/u$, with constant term $\Omega_p$. Write $\mu_R$ for the bounded measure of $R$. Denote by $B_{\mathrm{cl},p}$ the ordinary Bernoulli pseudomeasure obtained, with the same smoothing, from $1/u-c/((1+u)^c-1)$. Restriction to the units and division by $x$ transform the contribution of $R(u)-cR((1+u)^c-1)$ into $(1-[c])x^{-1}\mu_R|_{\mathbf Z_p^\times}$. Consequently
$$
 B_{E,p}=\Omega_p^{-1}B_{\mathrm{cl},p}
                            +x^{-1}\mu_R|_{\mathbf Z_p^\times}.       \tag{6}
$$
The classical pseudomeasure is integral on the nontrivial tame components and is $X^{-1}$ times a unit on the trivial component. For the last assertion its smoothed moments $(1-c^n)(1-p^{n-1})B_n/n$ at $n=(p-1)p^j$ are units by von Staudt–Clausen and the valuation of $1-c^n$; taking the limit preserves their nonzero reduction. The denominator $1-[c]$ has exactly a simple zero there. It is a unit on every other component because $c$ is primitive modulo $p$. Equation (6) gives precisely the same simple pole with unit polar coefficient for the *elliptic* pseudomeasure, without assuming any equality of two $p$-dependent periods. In particular on positive multiples of $p-1$ it gives $v_p(H_n/n)=-1-v_p(n)$: $1-\pi^n/p$ is a unit, and the integral error in (6) cannot cancel the polar term. This is the needed ordinary von Staudt type denominator statement in the Néron marking. For the wider setting of elliptic Kummer congruences see [Katz, The Eisenstein Measure and $p$-adic Interpolation](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf).

## A fixed logarithm absorbing all five Igusa factors

Let $\sigma$ be the arithmetic Witt Frobenius of $I$. We first record the convention
$$
                    \Omega_p/\sigma\Omega_p=\bar\pi .               \tag{7}
$$
The reduction of $[\pi]$ on the ordinary CM curve is the arithmetic $p$-power Frobenius. Thus $[\pi]\circ\iota$ and $\sigma(\iota)\circ[p]_{\widehat{\mathbf G}_m}$ have the same reduction: in the Néron coordinate it is $\sigma(\bar\iota)(u^p)$. Reduction on these homomorphisms is injective. Indeed after composing with the inverse of an Igusa isomorphism it is reduction on endomorphisms of the formal multiplicative group, and a nonzero $b\in\mathbf Z_p$ gives nonzero $[b]$ after reduction, with first degree $p^{v_p(b)}$. The two homomorphisms are equal in characteristic zero. Taking their derivatives gives $\pi\Omega_p=p\sigma\Omega_p$, proving (7).

For $m$ prime to $p$ and $j\ge1$ the Euler factor of $\psi^5$ gives
$$
     A_{p^jm}-\bar\pi^5 A_{p^{j-1}m}=\pi^{5j} A_m .
$$
It follows coefficientwise after division by $p^jm$ that $l_5(T)-(\bar\pi^5/p)l_5(T^p)\in\mathbf Z_p[[T]]$. Put $H=l_5/\Omega_p^5$. Equation (7) implies $H-p^{-1}\sigma(H)(T^p)\in I[[T]]$. The Dieudonné–Dwork exponential criterion now gives the integral invertible parameter
$$
              u_5(T)=\exp(l_5(T)/\Omega_p^5)-1\in T I[[T]],
                          \qquad u_5'(0)=\Omega_p^{-5}.              \tag{8}
$$
See [Hazewinkel, Functional Equation Lemma, §§2.2–2.3](https://math.bu.edu/people/jsweinst/AWS/Files/HazewinkelFormalGroups.pdf). In particular $l_5^{-1}(l_5(T)+l_5(S))$ is an integral formal group in the ordinary lattice and every scalar in $\mathbf Z_p$ induces an integral endomorphism by (8). This proves the requisite period relation directly. An arbitrary rescaling of the Néron parameter by an unramified unit would not justify the descent in (8).

Let $\mu^\times$ be the original bounded measure of $G$ restricted to $\mathbf Z_p^\times$. By (6) the product $\lambda=\mu^\times B_{E,p}^4$ is integral on the full multiplicative measure algebra exactly when $X^4$ divides $C_p$. When integral, extend it by zero to $\mathbf Z_p$ and take its additive Amice transform in the coordinate (8), writing $z=l_5(T)$. Its positive coefficient of degree $n$ in $z$ is
$$
    \Omega_p^{-4} a_n (H_n/n)^4
                 (1-\pi^{n+1}/p)(1-\pi^n/p)^4 .                    \tag{9}
$$
Indeed the original $n$th moment is $\Omega_p^n n!a_n(1-\pi^{n+1}/p)$. The four moments (5) introduce $\Omega_p^{4n-4}$ in addition, and a coefficient in the new chart divides the product by $(\Omega_p^5)^n n!$. In particular the scalar remaining in (9) is a single unit independent of $n$.

Take the invariant derivative $d/dz$, integral on the chart (8) since it is $\Omega_p^{-5}(1+u_5)d/du_5$. If $\rho_\pi$ now denotes the scalar endomorphism of this chart, the differentiated transform multiplied by $\Omega_p^4$ is
$$
           (1-(\pi^2/p)\rho_\pi)(1-(\pi/p)\rho_\pi)^4
                                                     \mathscr H(T). \tag{10}
$$
On series of zero constant the two operators have integral inverses on every finite jet: $\rho_\pi$ is triangular with positive-degree diagonal values $\pi^i$ and is topologically nilpotent there. The inverses are compatible under truncation. This proves integrality in (3) when the original divisibility holds.

Conversely, assume $\mathscr H(T)$ integral at this split prime. Let $\nu$ be the bounded additive Amice measure in $u_5$ whose transform is $\Omega_p^{-4}$ times (10); define its moments without presuming $\lambda$ integral. By comparison of coefficients of degree $n-1$ in $l_5(T)$ the $(n-1)$st moment of $\nu$ is exactly the formal product $\mu^\times(x^n)B_{E,p}(x^n)^4/\Omega_p^5$, for all $n>0$, using (9) and its factor of $n$. These moments are bounded. If the order of $C_p(X)$ were less than four, taking $n=(p-1)p^j$ and using the simple pole in (6) would make their valuations tend to minus infinity. This proves the reverse implication.

## The entire integer lattice at inert primes

Let $p>5$ be inert and $q=p^2$. Then $A_{p^{2j+1}}=0$, $A_{p^{2j}}=(-p^5)^j$ by the good Euler factor of $\psi^5$. Multiplicativity shows directly that $l_5(T)\in\mathbf Z_p[[T]]$. Its inverse for composition is integral as it has unit linear coefficient.

The original curve at this prime has $[-p]$ lifting $q$-power Frobenius. Its formal group over the unramified quadratic ring is a Lubin–Tate group for the uniformizer $-p$. In a strictly isomorphic integral parameter its logarithm is the Honda logarithm $\sum_{j\ge0}t^{q^j}/(-p)^j$. See [Hazewinkel, §8.3, in particular Proposition 8.3.6](https://math.bu.edu/people/jsweinst/AWS/Files/HazewinkelFormalGroups.pdf). The marked differential is unchanged by the strict isomorphism; an additional integral unit scaling would also preserve the following valuations. In a finite extension take $\varrho$ with $v_p(\varrho)=1/(q-1)$. Scaling the Honda log by $t=\varrho X$ and dividing by $\varrho$ makes every coefficient integral since $(q^j-1)/(q-1)\ge j$. Its inverse has the same property. Integral strict changes of parameter preserve it, so $t_E(\varrho X)/(\varrho X)$ is a unit in the integral power-series ring. Formula (1) then gives
$$
 \begin{split}
   v_p(a_n)&\ge-\lfloor n/(q-1)\rfloor,\\
   v_p(H_n/n)&\ge v_p((n-1)!)-\lfloor n/(q-1)\rfloor.              \tag{11}
 \end{split}
$$
The first estimate uses $G\in\mathcal O_p[[t]]$, since the marked points have exact order prime to $p$. It uses the integral value group of the original coefficients to take the floor. For the second estimate invert $t_E(\varrho X)/(\varrho X)$ and take the coefficient of $X^n$. This treats $n$ divisible by $p$ without losing a further power of $p$.

Set $d=\lfloor n/(q-1)\rfloor$. Then $\lfloor(n-1)/p\rfloor\ge(p-1)d$ for $d\ge1$, since $d(p^2-1)-1\ge dp(p-1)$. The coefficient of $z^{n-1}$ before composition in (2) satisfies
$$
     v_p\{n a_n(H_n/n)^4\}
       \ge v_p(n)+4v_p((n-1)!)-5d\ \ge 0 .                          \tag{12}
$$
For $d=0$ the last inequality is immediate. Composing with the integral $l_5$ proves the inert assertion of (3). In fact in the additive variable the liminf of the valuation divided by $n$ is at least $4/(p-1)-5/(p^2-1)>0$; integrality in the fixed $T$-coordinate follows without requiring its logarithm to converge beyond the open unit disc.

## The complex size and the arithmetic consequence

The auxiliary factor also has a classical description in the same hexagonal lattice $\Lambda=\Omega\mathcal O_K$ with the specified differential. With $\zeta_\Lambda$ its Weierstrass zeta function,
$$
 J(z)=\tfrac32\zeta_\Lambda(z)-\tfrac{\delta}{2}\zeta_\Lambda(\delta z),
 \qquad
 \frac{H_n}{n}=(n-1)!\,\frac{\delta^n-3}{2}
            \sum_{0\ne L\in\Lambda} L^{-n}\quad(6\mid n,\ n>0).      \tag{13}
$$
The right side of the first identity is elliptic since $\eta(\delta L)=\bar\delta\eta(L)$ for the quasi-period map. The residues and parity agree with $-y/x$, proving the identity. The second follows by Laurent expansion at zero. The lattice sum is absolutely convergent. Factoring out $\Omega^{-n}$, its six shortest terms have sum six and the remaining absolute sum tends to zero as $n\to\infty$ through multiples of six. Likewise $|a_n|$ has an exponential upper and lower bound on this subsequence by the original absolutely convergent primitive Hecke series. It follows that
$$
      \log\left|n a_n(H_n/n)^4\right|=4n\log n+O(n),
                                 \qquad 6\mid n,\ n\longrightarrow\infty .
$$
The coefficients of $l_5$ grow at most polynomially by their ideal sum, so it and its inverse converge at the complex origin. In particular (2) still has zero complex radius; local invertible substitution cannot change zero into positive radius.

The ordinary equivalence in (3) and the one-sided Selmer bound for the original $C_p$ now give the denominator implication stated after (3). It concerns the usual primary group of $E_{225}/\mathbf Q$. The antecedent of the finite-$S$ assertion allows finitely many exceptional ordinary primes and the fixed finitely many bad primes; (12) removes every sufficiently large inert prime from $S$. The arithmetic property which would finish this approach is that the denominators of the fixed rational coefficients of (2) divided by $\delta$ use infinitely many distinct primes. Neither (12) nor the complex factorial size in (13) proves that property.
