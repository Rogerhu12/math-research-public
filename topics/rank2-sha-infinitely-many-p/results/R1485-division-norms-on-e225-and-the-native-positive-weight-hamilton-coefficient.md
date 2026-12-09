# R1485 — 原225曲线上的除点范数与正权Hamilton系数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-hamilton-shell-as-a-division-norm-on-the-original-curve-and-its-positive-weight-harmonic-coefficients.md)。以下保留全部证明正文。

# The Hamilton shell as a division norm on the original curve and its positive-weight harmonic coefficients

Use $E:y^2=x^3+225$, its Néron differential $dx/(2y)$, and $K=\mathbf Q(\delta)$, $\delta^2=-3$. Fix the CM action with differential $a$ for $[a]$. Put $g=-x/y$, which has expansion $z+O(z^2)$ in the additive coordinate for this differential. Keep the signed old coefficient $W(q)=w((q^{-1})^{\rm old})\in\mathbf Z$ from [the rational Hamilton Hecke transform](../notes/2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md), where $f=a+\delta w$ is the normalized $\pi_{300}$ vector for the original ordered pair $E_{225},E_{400}$. In the Hurwitz order let $\mathcal P_N$ consist of all primitive elements of reduced norm $N$, $(N,30)=1$. For $q=x_0+b y_0\in\mathcal P_N$, $b^2=-2$, put $X_q=\delta x_0$ and $Y_q=\delta y_0$. These are in $\mathcal O_K$, and $N_KX_q+2N_KY_q=3N$. All formulas retain every one of the $24$ generators per ideal. A zero exponent is omitted, including at $x_0y_0=0$, where the old weight is zero. Write
$$
V_N=\prod_{q\in\mathcal P_N}(X_q/Y_q)^{W(q)}.
$$
The scaling of $w$ is the one for which the native signed formula is $2\delta\log_pV_{p^{2m}M}\equiv-24(-p)^m c(M)A_p\bmod p^{2m}$, with $p\nmid30M$ inert and $c(M)$ the integral eigenvalue of the primitive $M$-sphere. A further common integer multiple of $w$ scales both sides accordingly.

## An elliptic function with the complete tangent mark

Define over $K$ the isogeny of $E^2$ given by the integral CM matrix
$$
M_q^{\rm int}=\delta\begin{pmatrix}x_0&-2\bar y_0\\y_0&\bar x_0\end{pmatrix}
$$
where the factor multiplies every matrix entry. Its determinant is $\delta^2 N\ne0$. This definition uses the scalar matrix $\delta I$ in $M_2(K)$. On $E^2$ take the product, with powers $W(q)$, of $g$ on the first coordinate of $M_q^{\rm int}(P,Q)$ divided by $g$ on the second. The leading ratio along the tangent direction $(T,1)$ at the origin is exactly
$$
F_N(T)=\prod_{q\in\mathcal P_N}\left(\frac{x_0T-2\bar y_0}{y_0T+\bar x_0}\right)^{W(q)}.
$$
This is an identity of rational functions in $T$, obtained by pulling back the two simple local parameters. On the first coordinate axis the entire ratio is the rational function
$$
{\cal R}_N(P)=\prod_q\left(\frac{g([X_q]P)}{g([Y_q]P)}\right)^{W(q)},\qquad
{\cal R}_N(O)=V_N,\qquad S_N={\cal R}_N/V_N.                      \tag{1}
$$
The value at $O$ uses cancellation of the two simple zeros in each ratio in characteristic zero. The function $S_N$ takes value one there.

The zero fiber of $g$ consists of $O,(0,15),(0,-15)$, each once. These points form $E[\delta]$, since they are exactly the fixed points of the nontrivial cubic CM automorphism. Its poles are the three nonzero points of $E[2]$, each once. Thus for every integer $r$ prime to $6$ the division norm of $g$ is a constant times $g$: indeed the sum of the divisors of all $g(Z+D)$ for $D\in E[r]$ is $[r]^*\operatorname{div}g$ since $[r]$ permutes each of the zero and pole sets. If every $X_q,Y_q$ with nonzero weight is invertible on $E[r]$, this gives the stronger identity of rational functions
$$
  \prod_{D\in E[r]} {\cal R}_N(Z+D)={\cal R}_N([r]Z),\qquad
  \prod_{D\in E[r]\setminus\{O\}} S_N(D)=V_N^{1-r^2}.              \tag{2}
$$
The constants for the two norms of $g$ cancel inside each ratio separately, as both CM endomorphisms permute $E[r]$. At $Z=O$ the cancelled value (1) is used and every nonzero $r$-torsion evaluation is finite and nonzero. In particular all of (2) holds for $r=p^a$ if $p>5$ is inert and divides $N$: primitivity and $N_KX_q+2N_KY_q\equiv0\bmod p$ make both coordinates units in $\mathcal O_{K,p}$. This gives a canonical normalization of the tangent value on the same elliptic curve for every such $p$.

## The exact positive weights

Let $\Lambda$ be the complex period lattice for the differential already fixed, with analytic functions $x=\wp_\Lambda(z)$ and $y=\wp_\Lambda'(z)/2$. For even $k\ge4$ use $G_k(\Lambda)=\sum_{\lambda\in\Lambda\setminus\{0\}}\lambda^{-k}$. The ordinary Weierstrass sigma function is normalized by $\sigma'(0)=1$. The quasi-period map $\eta$ on this lattice is anti-linear: it is real linear on its real span, and the equality $\eta(\omega\lambda)=\bar\omega\eta(\lambda)$ follows from the weight of the zeta function for $\omega\Lambda=\Lambda$. In particular $\eta(\delta\lambda)\delta=3\eta(\lambda)$. The quotient $\sigma(\delta z)\sigma(z)/\sigma(2z)$ has no exponential quasi-period, as $3+1=4$. Its residual sign is also trivial. On the hexagonal lattice the sigma translation sign is $+1$ on $2\Lambda$ and $-1$ on the other three classes of $\Lambda/2\Lambda$; $\delta\equiv1\bmod2$, while $2\lambda$ has sign $+1$. For the shift $z\mapsto z+\lambda$ the constant exponential factors cancel by the same norm equality. Thus the quotient is elliptic, with the divisor of $g$ computed above. Its differential at zero fixes the exact scale:
$$
 g(z)=\frac{2}{\delta}\frac{\sigma(\delta z)\sigma(z)}{\sigma(2z)},\qquad
 b_k=[z^k]\log(g(z)/z)=\frac{2^k-\delta^k-1}{k}G_k(\Lambda)\quad(6\mid k,\ k>0).       \tag{3}
$$
All other positive coefficients vanish. For example, expand the convergent canonical product for $\sigma(z)/z$ at zero; its logarithmic coefficient in degree $k\ge3$ equals $-G_k/k$, and the symmetries of $\Lambda$ kill weights outside $6\mathbf Z$. The expansion of the algebraic Weierstrass equation with the chosen differential identifies these coefficients with the Taylor coefficients over $K$ in the formal additive variable at every good prime. The degree six coefficient is nonzero since $E$ has nonzero sextic invariant. The proof below evaluates the coefficient at a varying higher weight directly over the study completion.

Write
$$
 H_{k,N}=\sum_{q\in\mathcal P_N}W(q)(X_q^k-Y_q^k),\qquad
 \log S_N(z)=\sum_{\substack{k\ge1\\6\mid k}} b_k H_{k,N}\,z^k.       \tag{4}
$$
These sums are genuine primitive coefficients of harmonic theta series. Extend $W(q)$ to the entire Hurwitz lattice as zero when its old reductions fail to be units and by its original finite old function otherwise. The weight is periodic modulo a fixed lattice multiple, since inversion on the old finite unit groups is well-defined. Let $a_k(n)$ be the sum now over the full norm-$n$ shell, including rational imprimitive elements. The series of $a_k(n)$ is a cusp form of weight $k+2$ on a fixed congruence group independent of $k$, for each positive $k$ divisible by six. Indeed the real four-dimensional norm is a positive scalar multiple of $|X|^2+2|Y|^2$, and $X^k-Y^k$ is harmonic for this norm, as is each complex monomial separately. Split the periodic weight into finitely many lattice cosets and apply the harmonic theta transformation. Equivalently Poisson summation of the polynomial times its Gaussian transforms the polynomial with its degree unchanged; the discriminant module and the finite level used for the cosets are fixed. Positive degree makes the zero-vector term zero at every cusp in this vector-valued transformation. See [Walling, The Eichler commutation relation for theta series with spherical harmonics](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/63/3/107781/the-eichler-commutation-relation-for-theta-series-with-spherical-harmonics).
For $(n,30)=1$, splitting off the rational integer content gives
$$
 a_k(n)=\sum_{d^2\mid n}d^kH_{k,n/d^2},\qquad
 H_{k,n}=\sum_{d^2\mid n}\mu(d)d^k a_k(n/d^2).
$$
The old weight is unchanged by the central unit $d$ at every old place. The fixed modular series is the one before this primitive inversion. The factor $d^k$ is required at every weight.

## Extracting the torsion trace in an integral parameter

Fix an inert $p>5$ dividing $N$ with $Q=p^2$. The formal parameter $t=g$ is integral at this good prime. On the special fiber the square of the $p$-Frobenius is $[-p]$, since the CM trace $a_p$ is zero. Thus the endomorphism $[-p]_E$ in $t$ is congruent to $t^Q$ as an entire power series modulo $p$; its tangent is $-p$. By the strict Lubin–Tate change of parameters this formal group is isomorphic over $\mathcal O_{K,p}$ to the Lubin–Tate law with
$$
                       [-p](u)=-pu+u^Q .
$$
Take the unique change with tangent one. In this coordinate $t(u)=u+O(u^2)$ has integral coefficients and the normalized additive coordinate is $z=\ell(u)$ with $\ell'(0)=1$. For clarity, the strict Lubin–Tate change follows by solving $t(-pu+u^Q)=[-p]_E(t(u))$ recursively with given tangent: the coefficient correction in degree $n>1$ is divided by $(-p)^n+p$, and the current composition error is zero modulo $p$ because the residue field is $\mathbf F_Q$. The recursion is integral and unique. Uniqueness of the two-variable intertwiner with specified linear part identifies the two formal group laws. This is the usual Lubin–Tate construction; see [J. Lubin and J. Tate, Formal complex multiplication in local fields](https://doi.org/10.2307/1970622).

With $X_q,Y_q$ units, $g([X_q]Z)/g([Y_q]Z)$ divided by $X_q/Y_q$ belongs to $1+u\mathcal O_{K,p}[[u]]$, by formal multiplication in this integral parameter and inversion of a unit series. The full $S_N$ does as well. Put $l_i=[u^i]\log S_N$. The logarithmic derivative $uS'_N/S_N$ shows $i l_i$ integral for all $i$. All the nonzero $p$-division points are in the formal group; their $u$-coordinates are precisely the $Q-1$ roots of $u^{Q-1}=p$. At each of these points the series $\log S_N$ converges, since $v_p(l_i u^i)\ge i/(Q-1)-v_p(i)$. Its value is the logarithm of the value of $S_N$ by convergence of the defining unit logarithm on the open unit disk. The first norm (2), specialized in the second form there, now gives the exact identity
$$
       \log_p V_N=-\sum_{j\ge1}p^j\,l_{j(Q-1)}.                       \tag{5}
$$
The branch kills $p$ and Teichmüller units. The finite sum of $i$th powers over the nonzero torsion coordinates vanishes unless $Q-1\mid i$, when it is $(Q-1)p^{i/(Q-1)}$. This cancels the factor $1-Q$ on taking logarithms of (2). Evaluations in (5) use the genuine integral variable $u$ throughout. The additive expansion (4) is used only to compute individual Taylor coefficients by formal composition, so it does not require convergence of the additive exponential at any nonzero $p$-division point. At precision $p^s$ all terms with $j-v_p(j)\ge s$ can be discarded. The remaining finite list only arises after the complete torsion trace has been taken.

At the first digit (5) has precisely one surviving term. Write $k=Q-1$. The formal logarithm of the displayed Lubin–Tate law satisfies $\ell(-pu+u^Q)=-p\ell(u)$, so
$$
   \ell(u)=u+\lambda u^Q+O(u^{Q+1}),\qquad
                         \lambda=\frac1{-p-(-p)^Q}.
$$
There are no terms in degrees $2,\ldots,Q-1$ by coefficient comparison. Hence $l_k=b_kH_{k,N}$ by (4). The value of $b_k$ in this varying weight is controlled on the same elliptic curve. The coefficient of $u^k$ in $\log(t(u)/u)$ is integral since $k$ is prime to $p$. On the other hand it is $\lambda+b_k$ by $t=g(\ell(u))$ and (3). Thus $p b_k\equiv1\bmod p$, and each $X_q^k-Y_q^k$ is in $p\mathcal O_{K,p}$. Equation (5) gives
$$
 \frac{\log_p V_N}{p}\equiv-\frac{H_{p^2-1,N}}p\pmod p.              \tag{6}
$$
In particular the known nonzero coefficient of the elliptic kernel is independent of whether the original logarithm vanishes. An elementary check is $x^{p^2-1}=1+(p^2-1)\log_p x\bmod p^2$ for every unit of $\mathcal O_{K,p}$.

## The full first coefficient as a Hecke series

For $N=p^2 M$, $p\nmid30M$, the original complete signed congruence and (6) give
$$
  \frac{H_{p^2-1,p^2 M}}p
                    \equiv-\frac{12}{\delta}c(M)A_p\pmod p .          \tag{7}
$$
There is a corresponding exact first-digit reading on every Fourier coefficient after applying $U_p^2$ to the harmonic series just constructed. Fix the old mask by setting coefficients at multiples of $2,3,5$ to zero as above. Let $f_{300}^{(30p)}$ denote the normalized newform of $E_{300}$ with every coefficient at a multiple of $2,3,5,p$ removed. Then coefficientwise in $\mathcal O_{K,p}[[q_0]]$, with $q_0$ the Fourier parameter, one has
$$
 \frac1p\,U_p^2\left(\sum_{n\ge1}a_{p^2-1}(n)q_0^n\right)
        \equiv-\frac{12}{\delta} A_p f_{300}^{(30p)}
                                                    \pmod p.           \tag{8}
$$
Here $U_p$ on Fourier expansions extracts the coefficients at multiples of $p$. The numerator of (8) is coefficientwise integral and divisible by $p$; (8) is a congruence of actual Fourier coefficients with all old factors fixed.

To check (8) when $(n,30p)=1$, apply (7) to $n/d^2$ in the relation for $a_k(p^2 n)$. The terms where $p\mid d$ already contain $p^k$. For $p\nmid d$, $d^k\equiv1\bmod p$. At every good prime $r$ the primitive sphere eigenvalue is $c(r^e)=a_{r^e}(f_{300})-\mathbf1_{e\ge2}a_{r^{e-2}}(f_{300})$. Thus $\sum_{d^2\mid n}c(n/d^2)=a_n(f_{300})$ with all multiplicities correct.

For $N=p^v M$, $(p,30M)=1$, $v\ge3$, group the original products by the ball of depth two of their $p$-image vertex. Every denominator coordinate is a unit by primitivity and the conic norm equation. On one such ball $x_0/y_0$ and hence its logarithm is fixed modulo $p^2$. Summing the weights over the $M$-components gives $24c(M)$ times the local table. If $v=3$, sum the children at each depth-two vertex: the result is the negative of the value at its depth-one parent since the complete $p$-Hecke eigenvalue is zero. Over the $p$ depth-two children of a single first direction, the sum of any choices of the logarithms of the lifts is zero modulo $p^2$. Indeed the norm conic supplies one smooth rational residue disk; the $p$ lifts of a fixed unit modulo $p$ differ in their next digit by an affine line over $\mathbf F_p$ in $\mathbf F_{p^2}$. Thus the sum of their logarithms is $p$ times a first logarithm in $p\mathcal O_{K,p}$, plus $p$ times a sum of the affine digits, which is also zero modulo $p^2$. If $v\ge4$, the two-step descendant sum on each non-root disk is $-p$ times its value; iteration, with the one-step parent formula if appropriate, then provides a factor $p$. Each logarithm is already in $p\mathcal O_{K,p}$. This proves $\log_p V_{p^v M}\in p^2\mathcal O_{K,p}$ in all these cases. By (6) every primitive $H_{k,p^v M}$ in question is divisible by $p^2$. Once again any term from rational content divisible by $p$ is covered by $p^k$, giving the stated missing coefficients of (8). Finally all terms with $(n,30)>1$ are identically zero by the old norm mask.

In arbitrary precision there is a useful independent positive-weight calculation on the primitive shell. For $r\ge0$ put $k_r=(p^2-1)p^r$. Each summand in (4) has
$$
 \frac{X_q^{k_r}-Y_q^{k_r}}{k_r}
      \equiv\log_p(X_q/Y_q)\pmod {p^{r+2}}.                          \tag{9}
$$
Indeed $k_r$ kills all residue-unit factors and $v_p(k_r\log_p X_q),v_p(k_r\log_p Y_q)\ge r+1$. The terms starting at degree two in the exponentials, after division by $k_r$, have valuation at least $r+2$. The bound is uniform in the good primitive shell and survives the exact integer weights. In particular at $N=p^{2m}M$ one can replace $\log V_N$ in the signed congruence modulo $p^{2m}$ by $H_{k_r,N}/k_r$ for any $r\ge2m-2$. Formulas (5), (8), and (9) therefore recover the same original scalar in the division norm on $E_{225}$, the first weight-$p^2+1$ modular projection, and the sequence of primitive positive weights. Proving that this scalar is nonzero at infinitely many primes requires control of the indicated weighted sums with respect to the study prime. The valuation of $b_{p^2-1}$ alone controls only the elliptic factor in (4).
