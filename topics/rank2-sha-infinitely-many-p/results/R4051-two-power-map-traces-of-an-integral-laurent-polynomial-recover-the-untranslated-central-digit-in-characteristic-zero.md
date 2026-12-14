# R4051 — Two power-map traces of an integral Laurent polynomial recover the untranslated central digit in characteristic zero

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-power-map-traces-of-an-integral-laurent-polynomial-recover-the-untranslated-central-digit-in-characteristic-zero.md)。以下保留全部证明正文。

# Two power-map traces of an integral Laurent polynomial recover the untranslated central digit in characteristic zero

On $E:y^2=x^3+225$ write $\omega=dx/(2y)=dz$, $D=d/dz$ and $\alpha=G\omega$ for the original rational differential. Put $w=y^2/225$, the quotient by $\mu_6$. Its fiber at infinity consists of $O$ with index six, and its fiber at zero consists of the three nonzero two-torsion points with index two. Let $H\in\mathbb Q[w^{-1}]$ be a fixed polynomial of degree $d\ge1$ with $H(\infty)=1$ and $H=0$ on the primitive poles of $G$. For example, take the product of the factors $1-w(U)/w$ over the distinct $w(U)$ in the full Galois-stable primitive conductor orbit. The [fixed-filter CM calculation](../notes/2026-12-14-one-fixed-old-multiplier-removes-every-primitive-fermat-term-from-the-global-frobenius-trace-of-the-untranslated-ordinary-digit.md) uses the same quotient with a different choice at the points of order three.

For $m\ge2$, $m\equiv1\bmod 6$, define
$$
 F_m=\frac{(-1)^{m-2}}{(m-1)!}D^{m-2}x,\qquad
 \Delta_m=(1-(1-H)^m)F_m\,\alpha .
$$
There is a unique Laurent polynomial $A_m(w)=\sum_j a_{m,j}w^j$ with
$$
 \Delta_m=A_m(w)d\log w,\qquad
 -dm\le j\le (m-1)/6,\qquad
 a_{m,0}=-\frac{[z^{m-1}]G(\exp_E z)}6.                              \tag{1}
$$
Pullback from the $w$-line is understood. Up to the fixed field and fixed finite denominator set of the original normalization, $(m-1)!A_m$ is integral. In particular $A_p$ is integral at each sufficiently large split study prime $p$. If $[p]_{\rm mult}:w\mapsto w^p$ is the ordinary split torus power map and $p>d$, then **in characteristic zero**
$$
 \big([p]_{\rm mult}^2\big)_*(A_p(w)d\log w)
             =-\tfrac16 g_{p-1}\,d\log w .                              \tag{2}
$$
There is no choice of a CM Frobenius lift or study prime in the definition of the family $\Delta_m$. At the original ordinary embedding the [actual central digit](../notes/2026-12-14-two-canonical-arithmetic-jets-of-the-fixed-elliptic-parameter-give-the-third-witt-digit-of-the-original-central-moment.md) is $12a_{p,0}/(hp^2)\bmod p$, with $h=p/\pi$. In particular its vanishing is equivalent to the entire left side of (2) vanishing modulo $p^3$.

To prove (1), $x(\exp_E z)=z^{-2}+O(z^2)$, so $F_m$ has its only pole at $O$, with exact principal part $z^{-m}$. Differentiating an analytic series leaves an analytic series. The factor $1-(1-H)^m$ vanishes at every primitive old pole. At $O$ it is $1$ modulo $z^m$, since $1-H$ vanishes there. Hence the residue at $O$ is exactly $g_{m-1}$. The remaining possible poles lie at the three points above $w=0$. The six rotations act on $F_m$ by the inverse $m$th power of their action on $z$ and on $\alpha$ by their first power. The product therefore descends to a differential on the quotient line. At a ramification point, a pole of order at least one downstairs gives a pole upstairs, so the descended form has poles only at $0$ and $\infty$. It is a Laurent polynomial times $d\log w$. A term $w^j d\log w$ with $j>0$ has pole order $6j+1$ at $O$, where the product has order at most $m$. For $j<0$ it has pole order $2|j|+1$ at all three points over zero, where the order is at most $2dm$. Finally the residue at $O$ is $-6a_{m,0}$. This proves (1).

For integrality, clear a fixed finite set of primes for $G,\omega,H$ and the model. The invariant derivation is regular on the smooth elliptic model. The differential $(m-1)!\Delta_m$ consequently has nonnegative valuation at the generic point of every remaining special fiber. The map to the $w$-line is separable on those generic special fibers, and $d\log w$ is a unit there. The Gauss valuation of the descended Laurent polynomial, which is the minimum of its coefficient valuations, is nonnegative. For the trace, summing over the $p$ preimages and dividing by the derivative sends $w^j d\log w$ in the source to zero for $p\nmid j$ and to $w^{j/p}d\log w$ otherwise in the target. After two traces (1) leaves only $j=0$. After a single trace one already has a polynomial in $w^{-1}$ of degree at most $d$.

The corresponding exact-form term can be kept. Put
$$
 B_p(w)=\sum_{j\ne0} a_{p,j}\frac{w^j}{j}.
$$
Then $\Delta_p+(g_{p-1}/6)d\log w=dB_p$ on the quotient. The same support bound shows $pB_p$ is integral for $p>d$, since every nonzero $j$ in the range has valuation at most one. The first power-map trace of $\Delta_p$ has an integral primitive after subtracting the constant logarithmic part, because its remaining exponents have absolute value at most $d<p$.

At every sufficiently large ordinary prime $\ell$, the factorial denominator of this *whole* vector cannot be removed by a common scalar cancellation: $(m-1)!A_m$ has a coefficient which is a unit at $\ell$ for every $m$ above. Indeed in the function field of the ordinary reduction $D^\ell=c_\ell D$ for a nonzero Hasse scalar $c_\ell$. Since $Dx=2y\ne0$, every iterate $D^k x$ is nonzero: vanishing of any iterate would contradict $D^{1+r(\ell-1)}x=c_\ell^rDx$ for large $r$. The original $G$ has nonzero reduction and $1-(1-H)^m$ has nonzero reduction for every $m$ since the reduction of $H$ is nonconstant. Their product times $\omega$ is nonzero. The Gauss valuation is therefore exactly zero after factorial multiplication. This assertion concerns the complete Laurent vector, not its constant coefficient.

Lastly this is one geometric family with a varying Taylor index. For formal time $u$ the identity
$$
 \sum_{m\ge2}(m-1)F_m(P)u^{m-2}=x(P-\exp_E u)
$$
follows from Taylor's formula. Multiplying coefficients by $1-(1-H(P))^m$ subtracts $(1-H(P))^2x(P-\exp_E((1-H(P))u))$ from the right side. Both additions use the fixed original curve and the same fixed rational $H$. Equation (2) still selects derivative index $p-2$ before taking the two traces. It gives a global characteristic-zero extraction and a fixed-degree first image, while the nonvanishing of its constant coefficient to the required study precision remains open.
