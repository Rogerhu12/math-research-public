# Four samples of the original elliptic function determine the fourth-digit test

Use the fixed original function $g$ for $E:y^2=x^3+17$, the Abelian parameter $w=\int_O^P dx/(2y)$, $D_\varpi=d/dw$, and $\kappa=D_\varpi^{p-1}g(O)$. Put $b_n=[w^{6n}]g(w)$, so $b_0=0$. At a sufficiently large good split prime $p=6h+1$ put $e=p-1$ and choose the original Frobenius generator $\pi=\psi(\mathfrak p)$, with $\pi\bar\pi=p$. Valuations are normalized by $v_\mathfrak p(p)=1$. For the strict integral coordinate of [the $p$-typical note](2026-12-05-a-p-typical-coordinate-for-the-complete-original-test.md) set
$$
 I_m=[X^{me}]g(w(X))\,\frac{dw}{dX},\qquad m=3,4.
$$
Then $I_m\in\mathbb Z_p$ and
$$
 v_\mathfrak p(\kappa)<4
 \quad\Longleftrightarrow\quad
 v_\mathfrak p\left(I_3-\frac{5\pi}{3}I_4\right)<2 .
 \tag{1}
$$
Each coefficient uses just the original fixed elliptic sequence:
$$
 I_m=\sum_{l=1}^m\pi^{l-m}
 \left(\binom{le}{m-l}+p\binom{le}{m-l-1}\right)b_{lh}.
 \tag{2}
$$
Throughout, a binomial with negative lower argument denotes zero. Indeed $w(X)=X+X^p/\pi$ through degrees $<p^2$, and $dw/dX=1+\bar\pi X^e$ through degrees $<p^2-1$. Extracting the coefficient gives (2). Its integrality follows by substituting the strict integral $t(X)$ into the integral $g(t)$ and the invariant differential. Define $C_l(p)$ to be the difference of the two displayed binomial weights in (2) for $m=3$ and $5/3$ times that for $m=4$ (the weight is zero for $l>m$). Explicitly these four rational polynomials are
$$
 (C_1,C_2,C_3,C_4)=
 \left(\frac{(p-1)(-10p^2+41p-24)}9,\
 \frac{-20p^2+44p-21}{3},\
 \frac{18-20p}{3},\ -\frac53\right).
$$
Thus $\pi^2(I_3-5\pi I_4/3)=\sum_{l=1}^4\pi^{l-1} C_l(p)b_{lh}$.

## The finite-difference proof

Let $\mathfrak b$ be the formal multiplicative period and $\mathcal M$ the actual tame-trivial unit Mellin branch of [R1142](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md). Its original derivative comparison is
$$
 D_\varpi^{le}g(O)=\mathfrak b^{le}(1-\pi^{le+1}/p)^{-1}\mathcal M(le).
$$
The [finite-Weil-period note](2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md) gives $\sigma\mathfrak b=\bar\pi\,\mathfrak b$, where $\sigma$ induces residue Frobenius; hence $\mathfrak b^e\equiv\bar\pi\bmod p$. Write $\alpha=p^2 A_2/2$, $\beta=p^3 A_3/6$ for the coefficients of the original double-zero Mellin expansion. Thus
$$
 \mathcal M(le)\equiv l^2 e^2\alpha+l^3e^3\beta\pmod{p^4}
$$
for $1\le l\le4$. Set $s=3$ if $v(\alpha)=2$ and $s=4$ if $v(\alpha)\ge3$. All four moments then belong to $p^{s-1}$. For $1\le l\le4$, Wilson's theorem gives
$$
 U_l=(le)!/p^{l-1}\equiv(-1)^{l-1}(l-1)!(p-l)!\equiv-1\pmod p.
$$
Here there are $l-1$ complete nonzero residue blocks, $l-1$ multiples of $p$, and a last partial block. In $\pi^{m-1} I_m$, (2) and $b_{lh}=D_\varpi^{le}g(O)/(le)!$ give the congruence
$$
 \pi^{m-1} I_m\equiv
 -\bar\pi\sum_{l=1}^m(-1)^{m-l}\binom{m-1}{l-1}\mathcal M(le)\pmod {p^s}.
$$
Indeed $\pi^{l-1}/p^{l-1}=\bar\pi^{1-l}$, the Euler factor reduces to one and $\binom{le}{m-l}\equiv\binom{-l}{m-l}$. Every discarded unit correction multiplies a moment in $p^{s-1}$. The finite differences of $l^2,l^3$ are $2,12$ for $m=3$ and $0,6$ for $m=4$. Hence
$$
 \pi^2\left(I_3-\frac{5\pi}{3}I_4\right)
 \equiv -2\bar\pi\,\mathcal M(e)\pmod {p^s}.
 \tag{3}
$$
When $s=3$ the right side has valuation two. When $s=4$ this congruence reads the entire threshold. Since $\kappa$ differs from $\mathcal M(e)$ by a unit, this proves (1).

The four samples give the whole test at each split prime. Their valuations have not been bounded at infinitely many such primes.
