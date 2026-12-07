# The original whole derivative as one étale orbit of logarithms and explicit higher moments

Date: 2026-12-07 (Asia/Taipei). For the actual degree-34 source on $E:y^2=x^3+17$, the full principal derivative can be evaluated on one orbit of the single étale $p$-kernel. The first term is an algebraically weighted $p$-adic logarithm; all higher terms are algebraic traces with increasing $p$-adic valuation.

## 1. The physical section and statement

Use the fixed ordinary CM embedding, differential $dz=dx/(2y)$ and prime conditions of the [compatible algebraic theta calculation](2026-12-07-one-compatible-algebraic-theta-system-and-a-fixed-function-for-the-actual-generic-kernel.md). Write $\pi b=p,\ v_p(\pi)=1,\ \kappa=\pi/b$, $L=K(E[b])$, $K=\mathbf Q(\sqrt{-3})$. Let $D=d/dz$. The [six-factor calculation](2026-12-07-six-sigma-factors-and-the-original-exceptional-cones.md) identifies
$$
 S=-\frac1{84}\prod_{c\in C}\sigma(cz),\quad
 C=(\delta,\lambda,\bar\lambda,1,2,2\delta),\quad
 \lambda=2+\delta,\quad N=\sum_{c\in C}c\bar c=34 .
$$
Use the actual R295 unit measure $\nu_S$, period $\Omega=\Omega_p$, and $J_S=\int_{\mathbf Z_p^\times}\log_p(x)\,d\nu_S/\log_p(1+p)$. For a nonzero $Q\in E[b]$, form
$$
 M(Q)=-\frac1{84}\prod_{c\in C}\Theta(cQ),\quad
 Z(Q)=\sum_{c\in C}c Z^*(cQ),\quad
 L_j(Q)=-\sum_{c\in C}c^j D^{j-2}x(cQ)\quad(j\ge2).
$$
Here $\Theta$ is the unique algebraic root defined in the compatible theta calculation; $Z^*(Q)=\zeta(Q)-\eta(Q)$ uses the real-linear extension of quasi-periods. Its algebraic evaluation at any such point is $-D^2r_b(Q)/(2p Dr_b(Q))$. For $r\ge0$ let $C_r(Q)$ be the complete exponential Bell polynomial evaluated at $0,L_2(Q),\ldots,L_r(Q)$, with $C_0=1,\ C_1=0$. Thus $C_2=L_2,\ C_3=L_3,\ C_4=L_4+3L_2^2$. For instance the recursion from the derivative of the exponential generating function is $C_{n+1}=\sum_{j=1}^{n}\binom nj L_{j+1}C_{n-j}$. All these data belong to $L$.

For one generator $Q$ of the cyclic group $E[b]$, the answer is
$$
\boxed{\quad
 b\log_p(1+p)\,J_S =
 \operatorname{Tr}_{L\otimes_K K_\pi/K_\pi}
 \!\left[M(Q)\left(
 \log_p(p Z(Q))+
 \sum_{r=2}^{\infty}\frac{(-1)^{r-1}C_r(Q)}{r Z(Q)^r}
 \right)\right].\quad}                                             \tag{1}
$$
All logarithms are applied componentwise at the chosen ordinary place. In each component $v_p(Z)=-1$, $M$ is a unit, and $C_r$ is integral. The trace of $M C_r/Z^r$ before completion is the ordinary algebraic trace from $L$ to $K$. The remainder after truncation at $r=R\ge1$ in (1) has valuation at least $\min_{r>R}(r-v_p(r))$. In particular modulo $p$ the true $J_S$ equals $b^{-1}\operatorname{Tr}(M\,\ell_p(p Z))$, where $\ell_p=\log_p/\log_p(1+p)$. Modulo $p^2$ one must also retain the $r=2$ term. A lower bound for the nonvanishing of the full trace in (1) for infinitely many primes is still needed.

## 2. The translated germ on the original torsion

Let $\Lambda$ be the complex period lattice of the specified differential. Write $S=\sigma^N v$, with $v$ its fixed rational coordinate. For nonzero torsion $P$ on either of the two CM lines at level $p$, define an entire germ in the complex additive variable $z$ by using any representative $h$ of $P$:
$$
 S[P](z)=\frac{\Theta(P)^N}{\sigma(h)^N}\exp(-N\eta(h)z)S(z+h).
$$
The quasi-period rule makes this independent of $h$. Put $S[O](z)=S(z)$. The constant is $M(P)=\Theta(P)^N v(P)$. Its first logarithmic derivative at zero is $\sum_{c\in C}cZ^*(cP)$, since $\sum c\bar c=N$. Its higher logarithmic derivatives are the displayed $L_j(P)$ by $\zeta'=-x$. These equations give its Taylor series in the algebraic division field, with a common embedding understood.

For a formal point $P\in E[\pi]\setminus\{O\}$, it is important that this is the original $p$-adic translation. The R295 integral ordinary sigma $\Sigma(t)$ satisfies $D^2\log\Sigma=-x$ and the true division rule $\Sigma([c]t)=r_c(t)\Sigma(t)^{c\bar c}$. The power series converge on the open formal disk; on it they give the same meromorphic differential identities, with removable singularities wherever two sides are holomorphic. Differentiating the division identity for $c=\pi$ at $P$ gives $\Sigma(P)^p=\pi/Dr_\pi(P)$. The ratio to the algebraic root $\Theta(P)$ belongs to $\mu_p$. Let the primitive cubic unit $\xi$ act on $P$ by $[n]$, $p\nmid n^2-1$. Applying both division identities to the same point $[n]P=[\xi]P$ shows that the ratio equals its $n^2$-th power, hence is one. Differentiating the identity for $\pi$ a second time and using $D^2\Sigma(O)=0$ yields
$$
 D\log\Sigma(P)=-D^2r_\pi(P)/(2pDr_\pi(P))=Z^*(P).
$$
Applying the fixed differential equation to the higher derivatives now shows that the genuine formal translation of $S$ at $P$, in the invariant additive variable, is exactly $S[P]$ as a germ. The same argument works at formal $\pi^m$-division points, with $p$ replaced by $p^m$ in the division identities. Formula (1) uses only $m=1$.

## 3. The complete germ of each nontrivial cylinder

Let $\beta:\widehat{\mathbf G}_m\to\widehat E$ be the original formal isomorphism with $\beta^*dz=\Omega\,dT/(1+T)$. For $\zeta\in\mu_p$, write $P_\zeta=\beta(\zeta-1)$. For $i\in\mathbf F_p$, the additive-coordinate cylinder germ is
$$
 W_i(z)=p^{-1}\sum_{\zeta^p=1}\zeta^{-i}S[P_\zeta](z).
$$
In particular $W_i^{(r)}(0)=\Omega^{-r}\int_{i+p\mathbf Z_p} x^r\,d\nu_S$, by orthogonality and the formal translation just proved. R300's true measure identity $\nu_S|_{p\mathbf Z_p}=b^{-1}[\kappa]_*\nu_S$ gives $W_0(z)=b^{-1}S(\kappa z)$. This is an equality of algebraic Taylor coefficients. Under the chosen complex embedding both sides extend to entire functions, so quasi-period translations can be applied to the identity.

For $\lambda_0\in\Lambda$, translation by $\lambda_0$, followed by removal of the common factor $\epsilon(\lambda_0)^N e^{N\eta(\lambda_0)(z+\lambda_0/2)}$, multiplies the $S[P](z)$ summand by
$\chi_{\lambda_0}(P)=\exp(N(\eta(\lambda_0)h-\eta(h)\lambda_0))$.
These characters run over all $p$ characters on $E[\pi]$. Indeed the alternating form $(\eta(\lambda)h-\eta(h)\lambda)/(2\pi i)$ on the lattice is unimodular by the Legendre relation, and $N$ is prime to $p$. On $\pi^{-1}\Lambda/\Lambda$, the annihilator inside $\Lambda$ is $\bar\pi\Lambda=b\Lambda$ (the adjoint of multiplication by $\pi$ in this pairing is $b$). Thus the classes of $\lambda_0\bmod b\Lambda$ enumerate the characters, with the same kernel as $\lambda_0\mapsto Q=\kappa\lambda_0\bmod\Lambda\in E[b]$.

On the right, $\eta(\kappa\lambda_0)\kappa=\eta(\lambda_0)$ since $\kappa\bar\kappa=1$. The translated right side is $b^{-1}S[Q](\kappa z)$ times $e^N$, where
$$
 e=\epsilon(\lambda_0)^{-1}e^{-\eta(\lambda_0)\lambda_0/2}
                     \sigma(\kappa\lambda_0)/\Theta(Q)
 \qquad(Q\ne O).
$$
Here $e^p=1$: use $\Theta(Q)^p=\sigma(\kappa\lambda_0)^p/\sigma'(\pi\lambda_0)$ and the exact period derivative formula of the compatible theta calculation. The scalar $e^N$ is also in the completed maximal unramified extension at $\pi$. Indeed at $z=0$ the left side is the original integral cylinder mass and $b^{-1}S[Q](0)=M(Q)/b$ is a nonzero unramified unit. The last assertion follows from the étale reduction of the $b$-kernel: its nonzero points and all six indicated tame multiples avoid $O$, and both $Dr_b/b$ and $v(Q)$ are units there. The unramified completion contains no nontrivial $p$-power root of unity. This proves, including the phase, that for the corresponding character
$$
                           W_i(z)=b^{-1}S[Q_i](\kappa z).           \tag{2}
$$
Only that $i\mapsto Q_i$ is bijective is used in (1). In particular all nontrivial cylinder masses are units, and their sum is zero since the original unit mass is zero.

## 4. Exact integration on every unit cylinder

Divide the cylinder measure by its unit mass $M(Q_i)/b$. Its mean is $m_i=\Omega\kappa Z(Q_i)$ by (2). The measure is supported on $i+p\mathbf Z_p$; integrality gives $m_i\in i+p\mathcal O$ over the unramified completion. Hence $m_i$ is a unit and $v_p(Z(Q_i))=-1$. The centered exponential generating function for its moments is $e^{-m_i t}S[Q_i](\Omega\kappa t)/M(Q_i)$. Its logarithm has zero first coefficient and $j$-th derivative $(\Omega\kappa)^j L_j(Q_i)$ for $j\ge2$. Consequently
$$
 (M(Q_i)/b)^{-1}\int_{i+p\mathbf Z_p}(x-m_i)^r d\nu_S
                   =(\Omega\kappa)^r C_r(Q_i).
$$
All $L_j,\ j\ge2$, are integral there: $Dx=2y,\ Dy=3x^2$ and all six points have integral coordinates. The Bell coefficients are integers. The uniformly convergent expansion of $\log_p x$ about $m_i$ may now be integrated term by term; $x-m_i\in p\mathcal O$. After division by $m_i^r$, all factors $\Omega\kappa$ cancel from the centered terms. In the zeroth term write $\log_p m_i=\log_p(p Z(Q_i))+\log_p(\Omega\kappa/p)$. The latter constant drops out after summing the true zero unit mass. The first centered term is zero. This yields (1), using the transitivity of $\operatorname{Gal}(L/K)=\mathbf F_p^\times$ on the nonzero $b$-points from §2 of the compatible theta calculation.

Under $Q\mapsto\xi Q,\ \xi\in\mu_6$, $M$ is invariant, $Z$ transforms by $\xi^{-1}$, and $C_r$ by $\xi^{-r}$. Thus the logarithmic trace can also be written $\operatorname{Tr}_{L^{\mu_6}\otimes K_\pi/K_\pi}(M\log_p((p Z)^6))$; the algebraic correction traces are six times their traces from the same subfield. This reduces the actual orbit degree to $(p-1)/6$ if desired. The logarithmic trace and the higher algebraic traces appear together in the whole derivative.

The correction is one fixed formal germ along $Z=\infty$. Over $K(E)$ put
$$
 \mathcal H(P,X)=\sum_{r\ge2}(-1)^{r-1}C_r(P)X^r/r,\qquad
 \mathcal U(P,W)= Z\,\exp(\mathcal H(P,1/Z)),\quad Z=NW+D\log v(P).
$$
The $C_r(P)$ in this definition are the rational functions specified in §1, independent of the prime. In particular the same formal expression is evaluated at every study prime. At each distinguished component and each nonzero étale $Q$, the argument of the exponential has valuation at least two, so its exponential converges, and the scalar in parentheses in (1) is exactly $\log_p(p\,\mathcal U(Q,Z^*(Q)))$. Here the rational coordinate pair is $(Q,W=Z^*(Q))$. The convergent value lies in the completed local division field. Algebraicity over the number field, which would turn this into a pairing of finitely many global algebraic logarithms, is not established.