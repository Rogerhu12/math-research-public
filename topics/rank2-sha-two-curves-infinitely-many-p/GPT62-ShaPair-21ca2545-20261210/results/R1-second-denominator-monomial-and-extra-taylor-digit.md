# R1. The second-denominator monomial and one additional exact Taylor digit

**Proved intermediate local coefficient theorem, 2026-12-10. Neither original Sha goal is proved.**

## 1. Input and normalization

Use the actual two weighted rows and notation of [9e41b6c2 R1, commit 273e4dbb6029f53298ec47c324a93b4fe22cf9b7](../../GPT62-ShaPair-9e41b6c2-20261210/results/R1-anisotropic-gaussian-and-growing-newton-tail.md), Sections 1–6. All identities below are for $d=137,219$, $D=d^2$, good inert $p\ge7$, $p\nmid 2d$. Work in its unramified local coefficient ring $\mathcal O$, with residue field $k$. Keep its original conductor $f=8d$, old points $Q$, weights $a_Q$, and central cancellations $\sum a_Q=\sum a_Qe_Q=0$. In particular no projection onto a different character is taken.

Put $N=p^2-1$, $M=p(p+1)$, $n_0=(p+1)/4$, and take the very same rational unit
$$u=-(-1)^{n_0}\binom{2n_0}{n_0}D^{n_0}/(2(p+1)).$$
Use the original weighted Kronecker kernel $H$ and $K=H\exp(-u(X^pY+XY^p)/p)$. The cited result proves:
- $U(z)=\sigma(z)z^{-1}\exp(-uz^{p+1}/p)$ is supported on degrees divisible by 4, has constant 1, is integral below degree $N$, has valuation at least $-1$ below $M$ and at least $-2$ below $2N$.
- In the local coordinate $w=x^{-1/2}$ with $y=-w^{-3}(1-Dw^4)^{1/2}$, $z=\ell(w)=\sum_{n\ge0}h_nw^{4n+1}/(4n+1)$, $h_n=4^{-n}\binom{2n}{n}D^n$. Its inverse $w(z)$ is integral through degrees below $p^2$; $J(z)=z/w(z)$ and its reciprocal are integral below $N$ and have valuation at least $-1$ below $2N$.
- The actual factorization is
$$K=\mathcal B T,\qquad \mathcal B=\frac{U(X+Y)J(X+Y)}{U(X)J(X)U(Y)}\exp(E),$$
$$T=\sum_Q a_Q\frac{U_Q(w(X+Y))}{U_Q(w(X))},\qquad
E=\frac u p((X+Y)^{p+1}-X^{p+1}-Y^{p+1}-X^pY-XY^p),$$
where $U_Q$ are the fixed integral formal units of the cited proof. $T$ has order at least 2, is integral through degree $p^2$, and has valuation at least $-1$ below $2N$. $E$ is integral homogeneous of degree $p+1$, and $\exp(E)$ is integral below $M$, has valuation at least $-1$ below $2N$.
- The weighted $K$ is integral through degree $p^2$, has valuation at least $-1$ below $M+2$ and at least $-2$ below $2N$.
- For the actual Newton sequence
$$R_j=j!(p/u)^j[X^{pj}Y^{j+1}]H,\quad b_l=\Delta^lR_0/l!,\quad \mathcal R(Z)=\sum_{l\ge0}b_l(Z)_l,$$
the complete two-Gaussian carry formula is
$$b_l=\sum_{0\le h,\ ph\le l+1,\ h\le pl}\frac{(p/u)^{l-h}}{h!}K_{pl-h,l+1-ph},\qquad K_{a,b}=[X^aY^b]K.$$
Here $b_0=0$, and $v_p(b_l)\ge\max(\min(l,p-1),\lceil cl-s\rceil)$, $c=(p^2-3p-2)/(p^2-1)$, $s=1/(p-1)$. The interpolation is analytic on a disc strictly larger than the unit disc. In particular all $b_l$ for $l\ge p-1$ vanish modulo $p^{p-1}$.

We use these as previously proved local inputs, not as a claim of any new cross-prime nonvanishing. The new point is the *support* of the second denominator and a separate single-denominator cancellation at the actual second carry.

## 2. Exact support of the second-denominator band

**Claim.** Let $\lambda=\overline{p^2[z^M]U(z)}\in k$ and let $K_{<N}$ denote the integral truncation of $K$ to total degrees below $N$. Then
$$\boxed{\quad p^2K(X,Y)\equiv \lambda(X^{p^2}Y^p+X^pY^{p^2})K_{<N}(X,Y)\pmod{p,(X,Y)^{2N}}.\quad} \tag{1}$$
The assertion means equality in the truncated residue-field polynomial algebra after multiplying the actual coefficients by $p^2$. It does not assert $\lambda\ne0$.

Proof. Work first modulo degrees at least $2N$, over the coefficient field. Write $U=U_0(1+V)$ where $U_0$ is the truncation below $N$. Then $U_0$ and its inverse are integral, $V$ has order at least $N$ and valuation at least $-2$. The exact sigma addition identity from the cited proof is
$$U(z+t)U(z-t)=\mathcal D(z,t)U(z)^2U(t)^2\exp(E_+(z,t)),$$
$$\mathcal D=\frac{z^2t^2}{z^2-t^2}(x(t)-x(z)),\quad
E_+=\frac u p(2z^{p+1}+2t^{p+1}-(z+t)^{p+1}-(z-t)^{p+1}).$$
The cited homogeneous estimates give $\mathcal D$ integral below $N$, valuation at least $-1$ below $2N$, and $\exp(E_+)$ integral below $M$, valuation at least $-1$ below $2N$. Their product has valuation at least $-1$ below $2N$ since two nonintegral blocks have combined degree at least $N+M>2N$. Thus the same bound holds for
$$L=\mathcal D\exp(E_+)\frac{U_0(z)^2U_0(t)^2}{U_0(z+t)U_0(z-t)}.$$
The addition identity gives $L-1$ order at least $N$, and, since products of any two series of order at least $N$ vanish in the truncation,
$$1+V(z+t)+V(z-t)=L(1+2V(z)+2V(t))\pmod{(z,t)^{2N}}.$$
Multiplying by $p^2$ and reducing, $\Phi=\overline{p^2V}$ satisfies
$$\Phi(z+t)+\Phi(z-t)=2\Phi(z)+2\Phi(t). \tag{2}$$
For any $N\le m<2N$ divisible by 4, an even proper index $0<j<m$ with $\binom mj\not\equiv0\pmod p$ forces $\Phi_m=0$ by taking the mixed coefficient in (2). The base-$p$ digit sum of $m$ is even. If at least 4, choose two units from the digits to obtain such an even $j$ by Lucas. If the sum is 2, the possibilities below $2N$ are $2,p+1,2p,p^2+1,p^2+p$; only $p+1,M$ are divisible by 4, and only $M$ lies in the prescribed range. (The possible highest digit is in position 2 because $p\ge7$.) Thus $\Phi=\lambda z^M$, the coefficient being $\overline{p^2U_M}$ since $U_0$ is integral of constant 1 and $U$ has at most a single denominator below $M$.

Now normalize $J$ and $\exp(E)$ by their integral prefixes below $N$, and write $T=T_0+T_{\rm high}$ using the same truncation. All their high corrections have order at least $N$ and valuation at least $-1$; in the truncated products, two high corrections always disappear. Only the $V$ correction in the $U$ ratio contributes modulo $p$ after multiplying by $p^2$. The contribution is $\lambda((X+Y)^M-X^M-Y^M)$ times the integral product of the low prefixes. Since $M=p^2+p$, Frobenius gives precisely $X^{p^2}Y^p+X^pY^{p^2}$. The low product agrees with $K_{<N}$ below $N$, and $2N-M<N$, so it suffices for all coefficients in question. This proves (1), preserving the weighted row. In particular $K_{a,b}$ of total degree below $2N$ has valuation at least $-1$ whenever $a<p$ or $b<p$. QED.

## 3. The single denominator at the actual carry cancels

**Claim.** $K_{M-1,2}\in\mathcal O$.

First, the inverse formal logarithm has the following useful coefficient property. In the range of degrees below $2p^2-1$, $\ell(w)$ is integral except possibly at degree $p^2$, where it has valuation at least $-1$. Indeed a denominator $4n+1$ divisible by $p$ has least digit of $n$ equal to $(3p-1)/4$, causing a carry in $n+n$ and hence one factor of $p$ in $\binom{2n}n$. Only $p^2$ in this range can have denominator with valuation 2. Let $\ell_0$ be the integral truncation obtained by removing the degree $p^2$ term and all terms of degree at least $2p^2-1$; write $\ell=\ell_0+(A/p)w^{p^2}$ to this precision, $A\in\mathcal O$, and $w_0=\ell_0^{-1}$. Substituting and solving to first order in this correction yields the exact formal identity
$$w(z)=w_0(z)-(A/p)w_0(z)^{p^2}w_0'(z)\pmod{z^{2p^2-1}}. \tag{3}$$
Indeed the linear term of the change in $\ell_0$ is $\ell_0'(w_0)(w-w_0)$, while the quadratic Taylor terms and the change in $w^{p^2}$ have degree at least $2p^2-1$; $\ell_0'(w_0)w_0'=1$. This is an identity over the coefficient field, so does not assume integrality of the inverse.

For any regular integral power series $F(w)$, the substitution (3) implies
$$pF(w(z))\equiv-Az^{p^2}(F(w_0(z)))'\pmod{p,z^{2p^2-1}}. \tag{4}$$
Use the chain rule, the fact that the integral baseline is killed modulo $p$ by multiplication by $p$, and $w_0(z)^{p^2}\equiv z^{p^2}$ in the indicated truncation by Frobenius. In particular the coefficient at degree $M-1=p^2+p-1$ is zero modulo $p$, since the derivative on the right contributes $p[z^p]F(w_0(z))$. Formula (3) gives at most a single denominator for the coefficient, so this proves integrality of $[z^{M-1}]F(w(z))$.

We now show that the actual quadratic coefficient is of this form up to errors of higher degree. Let
$$L_Q(w)=e_Q+\frac{y(w)-y(Q)}{x(w)-x(Q)},\quad x_Q(w)=x(\ell(w)+z_Q).$$
These are integral Laurent/regular expansions on the original good model: $L_Q=-w^{-1}+e_Q+O(w)$ (the pole expansion follows from the displayed Weierstrass parametrization), and $x_Q$ is regular integral by the formal translation at the old prime-to-$p$ point. Define
$$F_1(w)=\sum a_QL_Q(w),\qquad G_1(w)=\sum a_Q(L_Q(w)^2-x_Q(w)).$$
Both are integral regular, with $F_1$ of order at least 1, by the two central cancellations (they kill the two polar coefficients of the square). Expanding the original log kernel in $Y$ through degree 2 gives exactly
$$[Y^2]K(z,Y)=\zeta_c(z)F_1(w(z))+\tfrac12G_1(w(z)),\quad \zeta_c(z)=\zeta(z)-(u/p)z^p. \tag{5}$$
Indeed the linear logarithmic term is $\zeta_c+L_Q$, the quadratic term is $-x_Q/2$; $Y/\sigma(Y)$ has no degree 1 or 2 term, and the other Gaussian $XY^p$ has no term of degree 2. The common square of $\zeta_c$ drops by $\sum a_Q=0$. Thus (5) is the full actual $Y^2$ coefficient, not an unweighted probe.

Consider the Laurent expansion
$$\zeta_0(w)=w^{-1}-\sum_{n\ge1}\frac{h_n}{4n-1}w^{4n-1}-(u/p)\ell_0(w)^p.$$
It is integral through degree $M-1$, including the displayed pole. To see this, the exponents $4n-1$ are $3\bmod4$, so there is no multiple of $p^2$ in the positive range through $M-1$ (the first admissible multiple is $3p^2$). A multiple of $p$ has exponent $p(4m+1)$ with $0\le m\le(p-3)/4$, hence $n=n_0+mp$. Lucas gives $h_{n_0+mp}\equiv h_{n_0}h_m\pmod p$; the binomial digits do not overlap since $2n_0,2m<p$. Also $u\equiv-h_{n_0}\pmod p$ as in the cited proof (equivalently $2^{(p-1)/2}=(-1)^{(p^2-1)/8}$). Since $\ell_0$ has rational integral coefficients and $\ell_0^p\equiv\ell_0(w^p)$ modulo $p$, the corresponding coefficient after multiplying by $p$ is $-(h_{n_0+mp}+u h_m)/(4m+1)=0$ in $k$. At all other exponents $\ell_0^p$ has zero coefficient modulo $p$, and the original zeta coefficient is integral. This proves the asserted integrality.

Set $F(w)=\zeta_0(w)F_1(w)+G_1(w)/2$, a regular integral series to the necessary degree (extend its finite integral jet by zeros if desired). The exact integration formula for zeta in the $w$ coordinate, $\zeta(\ell(w))=w^{-1}-\sum h_n w^{4n-1}/(4n-1)$, shows that (5) differs from $F(w(z))$ by
$$(u/p)(\ell_0(w(z))^p-z^p)F_1(w(z))$$
to the required degree. But $\ell_0(w(z))-z$ has order at least $p^2$; the power difference has order at least $p^2+p-1$, and the factor $F_1$ raises this by at least one. It therefore cannot affect degree $M-1$. Applying (4) proves the claim. QED.

## 4. Extra digit of the full analytic interpolation

For $l=p+1$ the complete carry formula has exactly two terms, $h=0,1$. The $h=1$ term $(p/u)^p K_{M-1,2}$ is in $p^p\mathcal O$ by Section 3. For $h=0$ the index is $(M,p+2)$, with degree below $2N$. In (1) only the monomial $X^{p^2}Y^p$ contributes (the other has $Y$ degree too large), leaving $K_{p,2}$. As $b_1=(p/u)K_{p,2}$, this proves
$$\boxed{\ \overline{b_{p+1}/p^{p-1}}=\lambda\,\bar u^{-p}\,\overline{b_1/p}.\ } \tag{6}$$
At $l=p+2$, the $h=0$ index $(p^2+2p,p+3)$ has total degree below $2N$, hence valuation at least $-2$ before multiplication by $p^{p+2}$. The $h=1$ index $(p^2+2p-1,3)$ has degree below $2N$ and $Y$ degree less than $p$, so (1) improves its bound to $-1$ before multiplication by $p^{p+1}$. Consequently
$$b_{p+2}\in p^p\mathcal O. \tag{7}$$

For $p\ge19$, the earlier global slope bound handles *all* $l\ge p+3$, because
$$c(p+3)-s-(p-1)=\frac{p^2-11p-8}{p^2-1}>0,$$
and $c>0$ and valuations are integral. Thus the full interpolation in the integral Tate algebra satisfies
$$\boxed{\quad
\mathcal R(Z)\equiv \sum_{l=1}^{p-2}b_l(Z)_l+b_{p-1}(Z)_{p-1}+b_p(Z)_p
+p^{p-1}\widetilde\lambda u^{-p}(b_1/p)(Z)_{p+1}\pmod{p^p},
\quad} \tag{8}$$
where $\widetilde\lambda$ is any integral lift. No assertion about its nonzero value is used. All omitted terms are in $p^p\mathcal O\langle Z\rangle$ by (7) and the slope bound, which tends to infinity, and the coefficient of the retained correction is well defined modulo $p^p$. The finitely many smaller good inert primes need not satisfy this last stated tail.

## 5. A short Taylor condition without the two remaining unknown transition coefficients

Let $A_j=[Z^j]\mathcal R(Z)$ and $s(l,j)=[Z^j](Z)_l$ be signed Stirling numbers. The previous mod-$p^{p-1}$ theorem gave Taylor conditions at that precision. Here one obtains the following extra digit while avoiding the two unspecified coefficients $b_{p-1},b_p$.

In $k[Z]$,
$$(Z)_p=Z^p-Z,\qquad (Z)_{p-1}=(Z^p-Z)/(Z+1),\qquad (Z)_{p+1}=Z(Z^p-Z).$$
The sum of the quadratic and cubic coefficients of each of the first two is zero; that of the third is $-1$. Because the corresponding multipliers in (8) are in $p^{p-1}\mathcal O$, these reductions are sufficient for the next digit. Therefore
$$ A_2+A_3\equiv
\sum_{l=1}^{p-2}(s(l,2)+s(l,3))b_l-p^{p-1}\widetilde\lambda u^{-p}(b_1/p)\pmod{p^p}. \tag{9}$$
If the actual analytic interpolation has a zero of order at least 4, the previous valuation estimates show $b_1,b_2,b_3\in p^4\mathcal O$: modulo $p^4$ every $l\ge4$ vanishes, and the first three power coefficients and first three falling-factorial coefficients are related by an integral unitriangular matrix. In particular the correction in (9) vanishes modulo $p^p$. We obtain the exact necessary condition
$$\boxed{\quad
\sum_{l=1}^{p-2}(s(l,2)+s(l,3))b_l\equiv0\pmod{p^p}
\quad(p\ge19).\quad} \tag{10}$$
This implication uses the analytic order hypothesis on the very same row; it does not establish the arithmetic order hypothesis anew, nor a converse. In contrast to the previous precision $p^{p-1}$, the extra digit uses (1) and the specific cancellation of Section 3. No estimate of the actual cross-prime nonvanishing of (10) or of the original determinant is supplied.

## 6. Scope and literature

The exact second-denominator support refines the sigma addition bounds of the cited 9e41b6c2 result, whose method credits mother-topic R614/R616. The earlier eightfold trace and local inverse-coordinate results retain their priority; we make no claim to rediscover them. Full repository priority check is incomplete. The present proof needs only the cited local theorem, its factorizations and the explicit formal computations above.

Literature increment: the actual 114-page author version of M. Jaswal, rank-two congruent-number curves, dated 9 December 2026 (DOI 10.5281/zenodo.24993588), https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf, pp. 3, 36–39, 47–48 inspected; its Theorem 1.2 is a fixed-p bound, not an infinite-prime claim. No theorem of that manuscript is used here, nor any extra-axiom Lean result. Direct Hexagon and Zenodo access failed; earlier source scope retained.

**Both original Sha goals OPEN.** To reach them still requires independent nonvanishing across infinitely many distinct study primes for the original unmodified Kummer condition, not just improved local precision.
