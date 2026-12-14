# R4063 — The twice-divided genuine ordinary vector is integral on the whole affine curve and has a pole of exact order three p minus two

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-twice-divided-genuine-ordinary-vector-is-integral-on-the-whole-affine-curve-and-has-a-pole-of-exact-order-three-p-minus-two.md)。以下保留全部证明正文。

# The twice-divided genuine ordinary vector is integral on the whole affine curve and has a pole of exact order three p minus two

Use the [first global division](../notes/2026-12-14-the-first-global-division-of-the-actual-old-eisenstein-vector-and-a-nonzero-fixed-cartier-image-on-the-original-cm-curve.md), with $R$ the $p$-adic completion of the integral coordinate ring of $E:y^2=x^3+225$ away from $O$. Write
$$
 e=p-1,\qquad c=-1/e!,\qquad L=c h^{-1}D^e,\qquad
 F_p=cD^{e-1}x,\qquad Z=\pi^{-1}D\log\Psi_\pi,
 \qquad \Psi_\pi=1+\pi B
$$
where $h=p/\pi$ and $\deg_x\bar B=e/2$ with nonzero leading coefficient. At all sufficiently large split ordinary marks there is an integral vector
$$
       K_p=\frac{F_p-Z-(\log L)Z}{p^2}\in R,\qquad
                 g_e=-p^2\sum_U r_U K_p(U).                            \tag{1}
$$
The logarithm here acts only on the integral unit spectral summand defined below. Its contribution to the old sum vanishes in characteristic zero by the actual first moment at the original center. On the special fiber the function $\overline K_p$ has just the pole $O$ of **exact order $3p-2$**. More precisely, with the bound referring to pole order at $O$,
$$
  \overline K_p=\frac{\overline B^{\,2}D\overline B}{2\bar h^2}
                         +R_{\le 2p-1},\qquad
                 \operatorname{pole}_O(D\overline K_p)=3p-1 .           \tag{2}
$$
The fixed original functional of this nonzero vector is precisely the missing digit modulo $p$, up to the known nonzero scalar in the [native jet formula](../notes/2026-12-14-two-canonical-arithmetic-jets-of-the-fixed-elliptic-parameter-give-the-third-witt-digit-of-the-original-central-moment.md).

## The domain of the spectral logarithm

The bounded operator $D$ preserves $R$ since the invariant derivation is integral. On its reduction $D^p=\bar h D$, and Wilson's theorem gives $\bar c=1$. Thus $\bar L$ is idempotent. In the complete ring of integral bounded endomorphisms put $P=\lim_{s\to\infty}L^{p^s}$. Indeed $L^p\equiv L\bmod p$ and taking $p$th powers of these commuting operators improves their congruence one digit at every step. The limit is idempotent: it satisfies $P^p=P$, and $P^{p-1}$ is an idempotent lifting the same residue; the two commuting lifts $P,P^{p-1}$ coincide by uniqueness of the root of $X^p-X$ congruent to a given element in their commutative complete subalgebra, since its derivative is $-1$ modulo $p$. Equivalently decompose using the idempotent $P^{p-1}$ and apply the scalar Hensel identity on the two summands. The direct summand $PR$ is saturated and $L-1$ carries it into $pPR$. On $PR$ alone the usual series for $\log L$ therefore converges in operator norm and takes values in $pPR$.

We check $PZ=Z$ inside $R$. On an ordinary residue disc away from $O$, after unramified coefficient extension and the ordinary formal multiplicative parametrization, $D=\rho(1+T)\,d/dT$ with a period unit $\rho$. The bounded series of an integral function on that translated disc is an Amice transform. The multiplier for $L$ on its measure is $k_0 u^e$, $k_0=c\rho^e/h\equiv1\bmod p$. The last congruence follows by comparing $D^p=\bar hD$ in this coordinate on the reduction, where the $p$th power of $(1+T)d/dT$ equals itself. Uniformly in $u\in\mathbf Z_p$, the powers $(k_0u^e)^{p^s}$ converge to the indicator of $\mathbf Z_p^\times$. The complementary projector on the disc is averaging translations by the connected group $E[\pi]$, which is $\mu_p$ in the multiplicative coordinate. Formula $Z=\zeta(\pi P)-h\zeta(P)$ makes this average identically zero by the preceding calculation. Equality on a translated disc detects equality in $R$: if an integral element has nonzero reduction, its rational reduction on the smooth integral special fiber has a nonzero germ there, and one applies the same observation successively modulo $p^n$. This proves $Z\in PR$ without asserting convergence of a logarithm on the other summand.

## The exact old functional

Differentiating $DZ=h x-\pi\Phi^*x$ gives the identity
$$
                  LZ=F_p-\pi^e h^{-1}\Phi^*F_p,\qquad
                          F_p-LZ\in p^e R.                               \tag{3}
$$
Pullback by $\Phi$ is integral on this completion: it maps the ordinary residue complement of $O$ to itself, or use the division-polynomial denominator which is a unit in $R$. Equations (3) and $((L-1)-\log L)PR\subset p^2 PR$ prove the integrality of (1).

For the old functional, use the actual pole positions $U$ and residues $r_U$. The original completed-zeta trace and the change $U\mapsto -U$ give $\sum_Ur_U E_1^*(P+U)=-G(P)$; the fixed normalization at $O$ gives the same zero constant. Geometric Frobenius permutes the old marks with $t(\pi)=1$. Applying the zeta difference (2) in the preceding note gives the analytic identity on the origin disc
$$
                 \sum_U r_U Z(U+P)=hG(P)-G(\pi P)=hG^\times(P).
$$
The derivative operator and its bounded spectral limits commute with these finite translated disc evaluations. On the unit measure of the right side the multiplier of $\log L$ is $\log k_0+e\log\langle u\rangle$. Its evaluation at $O$ is exactly zero by the genuine zeroth and first central moments. Also $\sum r_U Z(U)=0$ and $\sum r_U F_p(U)=-g_e$. This proves (1), including the absence of an additional period or linear moment in its functional.

## The high pole after both divisions

For $p>5$ the spectral logarithm series and (3) give
$$
                   K_p\equiv\frac{(L-1)^2 Z}{2p^2}\pmod {pR}.
$$
Use (3) again to replace $LZ$ by $F_p$ and $L^2Z$ by $LF_p$, with errors in $p^eR$. Expand $Z=DB/(1+\pi B)$ through $p^2$. An integral representative modulo $p$ for the result is
$$
          \frac{L F_p-2F_p+DB-\pi BDB}{2p^2}
                       +\frac{B^2DB}{2h^2}.                             \tag{4}
$$
The first numerator is a polynomial function on the affine elliptic model with pole order at most $2p-1$: $F_p$ has order $p$, $D^eF_p$ has order $2p-1$, and $BDB$ has order at most $2p-1$. Its quotient by $p^2$ is integral by (4) and the integrality just proved. The model's polynomial filtration by pole order is saturated here: in the basis of monomials $x^i$ and $x^iy$ the distinct pole orders also form a basis after reduction. Thus dividing all coefficients by $p^2$ cannot increase the pole order. On the other hand $\overline B$ has pole order $p-1$, prime to $p$, so $D\overline B$ has order exactly $p$ and its leading coefficient is nonzero. The second term has exact pole order $3p-2$, which the first term cannot change. Since $3p-2$ is prime to $p$, one more invariant derivative gives exact order $3p-1$. This establishes (2). The original central digit is read by the fixed *sum* in (1); the nonzero polar coefficient in (2) does not by itself imply that this sum is nonzero at any study prime.
