# R2037 — The Kronecker diagonal and all negative integer terms of the original Gram

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-kronecker-diagonal-and-all-negative-integer-terms-of-the-original-gram.md)。以下保留全部证明正文。

# The Kronecker diagonal and all negative integer terms of the original Gram

Let $p\ge1000$ be inert in $K=\mathbf Q(\sqrt{-3})$ outside the fixed old primes. Put $r=p+1$, $q=p^2$, $n=rd+b$, $0\le b\le p-5$, $6\mid b$, $d\ge0$. Use $v(p)=1$ and a fixed unramified coefficient ring. We give the actual negative-integer contributions to the quotient of [the full binomial theorem](../notes/2026-12-11-the-full-binomial-divisor-of-the-marked-gram-at-all-angular-residues.md). This also gives a more precise exception test than the one obtained there by the angular Euler operators.

## The fixed diagonal

Use the old modulus $M$, period lattice $\Lambda=\omega_0\mathcal O_K$, area $A$, old character $\chi(u)=\eta_{144}(u)^{-2}$ and $z_u=\omega_0 u/M$ of [the exact adjoint formula, (1) and (7)](../notes/2026-12-11-the-exact-adjoint-hecke-value-in-every-sixfold-physical-hermitian-norm.md). The sum is over $(\mathcal O_K/M)^\times$. Use
$$
 E_u(z)=e^{-\pi z\bar z_u/A}\frac{\sigma(z_u+z)}{\sigma(z_u)\sigma(z)},
 \qquad
 K_\chi(z,w)=\sum_u\chi(u)e^{-\pi w\bar z_u/A}
       \frac{\sigma(z+z_u+w)}{\sigma(z+z_u)\sigma(w)} ,
 \qquad
 h_j=[z^{j+1}w^j]K_\chi(z,w).
$$
The pole $1/w$ disappears since $\chi(\epsilon)=\epsilon^2$ on sixth roots, so the sum of the characters is zero. In particular $K_\chi(0,w)=\sum\chi(u)E_u(w)$. Write $G_n=\mathcal G_n$ for the original transported Hermitian Gram. We have
$$
                 \frac{G_n}{G_0}=90^n(n+1)!\,n!\,\frac{h_n}{h_0}.           \tag{1}
$$
Indeed the Kronecker expansion (K. Bannai and S. Kobayashi, *Algebraic theta functions and the $p$-adic interpolation of Eisenstein–Kronecker numbers*, 2010, Theorem 1.17) gives $h_j=-\sum_u\chi(u)e^*_{j,j+2}(z_u,0)/(j!(A/\pi)^j)$. The minus sign is $(-1)^{2j+1}$. At $j=0$ this also follows by extracting the derivative of zeta. The adjoint formula (7) now gives the ratio, since $(\bar\omega_0/\omega_0)^n=1$ and $c=90\pi/A$ in that formula. In particular $h_0\ne0$ by the nonvanishing of its Hecke value. The poles of $E_u$ on $\mathbf C/M\Lambda$ are exactly the translates of zero by $\Lambda$, with residue one at zero. Indeed its translation multiplier at $y\in\Lambda$ is
$$
                \exp(\pi(\bar y z_u-y\bar z_u)/A).
$$
It is a nontrivial character of $\Lambda/M\Lambda$, by the perfect lattice pairing and the primitive label $u$. The divisor of $E_u$ is algebraic on the isogenous curve, with zeros over $-z_u$ and poles over zero. The residue normalization makes it an algebraic rational function over a fixed number field (apply base change to the one-dimensional space with this prescribed divisor). Thus these are fixed rational functions on one fixed elliptic curve, with the invariant differential pulled back from $y^2=x^3+1$.

## Removal of the two cross terms

Let $B=p[z^r]90\log(\sigma(z)/z)$, $L=rB/90$, $\varepsilon=r^2\,90^{p-1}$. Here $B$ is rational and a $p$-unit, $\varepsilon\equiv1\bmod p$. Write
$$
 \sum_{i,j\ge0}g_{ij}z^iw^j=K_\chi(z,w)
     \exp\bigl(-(L/p)(z^p w+zw^p)\bigr),
 \qquad \lambda=\frac{2p-1}{p(q-1)} .
$$
Then
$$
 v(g_{ij})\ge-\lfloor\lambda(i+j)\rfloor,
 \qquad g_{ij}\text{ is integral for }i+j<q-1 .                       \tag{2}
$$

To check (2) use $t(z)=-x(z)/y(z)$, $U(z)=\sigma(z)/t(z)$ and $D_u(z)=t(z)E_u(z)$. There is an exact product
$$
 K_\chi(z,w)=\frac{U(z+w)}{U(z)U(w)}\,\frac{1}{t(w)}
                   \sum_u\chi(u)\frac{D_u(z+w)}{D_u(z)}.
$$
The second factor is regular in the two formal group parameters over the integers outside a fixed finite set. Here $D_u(0)=1$, and the sum vanishes at $w=0$ in the full formal ring. The fixed prime-to-$p$ isogeny from the $M\Lambda$ curve identifies the formal groups. The exponential coordinate $t(z)/z$ and its inverse have loss at most $1/(q-1)$ per degree by the $[p]$ recursion in [R1410](R1410-the-exact-newton-transform-of-the-original-supersingular-derivative.md). Hence the regular factor has the same estimate and the integral window of (2).

For $\sigma(z)/z$ remove $\exp((B/90p)z^r)$ and use [R614](R614-original-addition-integrality-window-and-complete-newton-tail.md) and [R618](R618-original-second-gaussian-exact-radius-and-newton-tail.md) in the common $b_{\rm curve}=1$ frame. Their full coefficient estimate and first integral window are exactly (2) in one variable. These estimates persist under inversion of a unit series of constant one, multiplication and substitution of $z+w$. The leading removed exponential contributes the difference $(z+w)^r-z^r-w^r$. Its two outer terms are precisely the ones removed in the definition of $g$. The remaining homogeneous polynomial in the logarithm is integral since $p\mid\binom{p+1}i$ for $2\le i\le p-1$. In its exponential, loss at degree $kr$ is at most $v(k!)\le k/(p-1)$ and is zero for $k<p$. This proves (2).

Define
$$
 J_b(d)=d!^2(p/L)^{2d}h_{rd+b},\qquad
 U_p(d)=\frac{(pd)!}{p^d d!((p-1)!)^d}.
$$
By (1), with $T_b(d)=p^dG_n/(n!(B\bar B)^d((p-1)!)^d\binom{n+1}d)$, we have
$$
 T_b(d)=\frac{90^bG_0}{h_0}\,\varepsilon^d U_p(d)
              \left(\prod_{j=1}^{b+1}(pd+j)\right)J_b(d).                  \tag{3}
$$
Every factor outside $J_b$ is a unit. In particular the apparent factorial denominator has been removed completely. In the notation $M_{F,b}(d)=d!(p/B)^d[z^{rd+b}]F$ of the full binomial theorem the actual projection at $n>0$ is
$$
 (n+1)X_n=\frac{D_* h_0}{\delta\,90^bG_0}\,
       \varepsilon^{-d}\frac{M_{C,b}(d)\overline{M_{S,b}(d)}}{J_b(d)}.       \tag{4}
$$
The formula uses the entire marked $S$, with $S(0)=2G_0$.

## Separating the rational terms

There is a power series $H_b$ over the integers converging on $|X|_p\le p^{1/2}$, constant modulo $p$ on the unit disk, and a family of actual constants $C_{b,h}$ such that for **every** nonnegative integer $d$
$$
 J_b(d)=H_b(d)+\sum_{h\ge1}\frac{C_{b,h}}{d+h},\qquad
 v(C_{b,h})\ge(p-3)h-b,\qquad v(C_{b,1})\ge p-b-2.                       \tag{5}
$$
The sum here is a pointwise formula. We make no assertion of meromorphy on a disk containing a dense set of possible poles. Each constant is recoverable independently from the actual Gram by
$$
                C_{b,h}=\lim_{j\to\infty} p^j J_b(p^j-h).                 \tag{6}
$$

Use $(X)_k=X(X-1)\cdots(X-k+1)$ for $k\ge0$, and $(X)_{-s}=1/((X+1)\cdots(X+s))$ for $s>0$. Multiplying back the two formal exponentials gives exactly
$$
 J_b(d)=\sum_{\alpha,\beta}
     (d)_\alpha(d)_\beta (p/L)^{\alpha+\beta}
                g_{b+1+p\alpha+\beta,\ b+\alpha+p\beta}.                   \tag{7}
$$
The indices on $g$ must be nonnegative. Indeed the two exponential orders are $d-\alpha,d-\beta$. An order below zero gives a vanishing falling factorial. Both $\alpha,\beta$ cannot be negative. For $\alpha,\beta\ge0$ and $m=\alpha+\beta\ge1$, the scalar valuation is at least $m-\lfloor\lambda(2b+1+rm)\rfloor$. This exceeds $m/2$ since $p\ge1000$, and the excess tends to infinity. Thus these terms give the asserted analytic contribution, with the $m=0$ term $h_b$.

If $\alpha=-s<0$, then $\beta\ge a_s=ps-b-1$, and this suffices also for the second index to be nonnegative. If $\beta=-s$ then $\alpha\ge a_s+1$. In either orientation write the positive index as $k=a_s+u$, $u\ge0$. The total degree of the two $g$ indices is
$$
        N_s+ru,\qquad N_s=(q-1)s-p-(p-1)b.
$$
The remaining rational function is $(X)_k/\prod_{j=1}^s(X+j)$. Polynomial division by this monic product gives an integral polynomial part of degree $k-s$. The coefficient of $1/(X+h)$ for $1\le h\le s$ is
$$
        \frac{(-h)_k}{(-1)^{h-1}(h-1)!(s-h)!}.
$$
It is integral because the numerator is a multiple of $k!$ and $k\ge s$. The scalar multiplier has valuation at least
$$
      k-s-\lfloor\lambda(N_s+ru)\rfloor
        \ \ge\ (p-3)s-b,                                                 \tag{8}
$$
since $\lambda N_s<2s$ and $\lambda r<1$. More precisely its valuation minus $(k-s)/2$ tends to infinity with $s+u$ and is positive throughout: use $\lambda N_s<2s$, $\lambda r<1/100$ and $a_s-s\ge(p-1)(s-1)+3$. For $s=1$ the bound with the floor follows directly at $u=0$ from $N_1<q-1$ and (2), at $u=1$ from $N_1+r\le q$ and $\lambda q<2$, and thereafter by the slope in $u$. This proves convergence of the polynomial parts on the indicated disk, and summability of the coefficients of each $1/(X+h)$. For fixed $d$ the additional loss in these rational terms is at most $\log_p(d+s)$, so termwise partial fractions and rearrangement are legitimate. For (6), when $p^j>h$ the factors $p^j/(p^j-h+h')$ have valuation at least $-\log_p(1+h')$. For fixed $h'\ne h$ they tend to zero. The decay in (8) gives the limit.

## The first contribution and its Cartier reduction

Set $a=p-b-1$ and $m=(p-1)(p-b)-1$. Then the sharper first bound in (5) has the following exact digit:
$$
       p^{1-a}C_{b,1}\equiv
                 L^{1-a}a!\,[w^m]\sum_u\chi(u)E_u(w)\pmod p .             \tag{9}
$$
Only $s=1$ can contribute at this precision by (8). At $k=a$ only $\alpha=-1$ occurs and the indices are $(0,m)$. The coefficient is $(p/L)^{a-1}(-1)_a$ times that entry, where $(-1)_a=a!$ since $a$ is even. This entry is integral by (2). At $u=1$ the degree is $q-(p-1)b$. If $b>0$ this is less than $q-1$ and gives no loss. If $b=0$ the loss is at most one and $k=p$ gives a factor of $p$ in $(-1)_k$. At $u=2$ the loss is at most one if $b>0$, since $q+r-6(p-1)<q-1$; if $b=0$ it is at most two and $k!$ is divisible by $p$. For all $u\ge3$ the loss is at most $u-1$ by $\lambda N_1<2$ and $\lambda r<1/100$. These estimates give (9), including the claimed lower bound in (5).

For $b=0$ the last coefficient can be read at degree $p-2$. In the residue field,
$$
 \left([w^{q-p-1}]\sum_u\chi(u)E_u(w)\right)^{1/p}
          =\overline{\chi(p)}[w^{p-2}]\sum_u\bar\chi(u)E_u(w).            \tag{10}
$$
To prove this apply Cartier to $E_u\,\omega$ on the curve of lattice $M\Lambda$, with $\omega$ the pulled back Néron differential. The output has at most the same simple poles and the $p$th roots of the residues. These are exactly the residues of $E_{p^{-1}u}\omega$, with inverse modulo $M$, by the translation law. Their difference is holomorphic and transforms by the same nontrivial translation character, whereas holomorphic differentials on this elliptic curve are translation invariant. Hence the two differentials agree. The constant $\chi(u)^{1/p}$ reduces to $\bar\chi(u)$ since $p$ is inert. Relabeling gives the factor $\overline{\chi(p)}$. To justify the coordinate used in (10), truncate $t(w)$ through degree $q-1$. Its coefficients are integral there by the exponential recursion and it is an invertible formal change in the residue field. Its pullback of $\omega$ is $dw$ through order $q-2$. Both character sums are regular at zero, so their coefficients as differentials through this order are unchanged by truncation. Cartier takes the coefficient at $p(p-1)-1$ to its $p$th root at $p-2$, proving (10).

Finally let $e_h=(p-3)h-b$ for $h>1$ and $e_1=p-b-2$. For $d>0$, if
$$
             v(d+h)+v(h)<e_h\quad\text{for every }h\ge1,
$$
then $J_b(d)\equiv h_b\bmod p^{1+v(d)}$. Indeed subtract (5) at zero, using $1/(d+h)-1/h=-d/(h(d+h))$. By (3) and the factorial-unit estimate in the full binomial theorem this gives $T_b(d)\equiv G_b/b!\bmod p^{1+v(d)}$. In the opposite direction, if the digit (9) is nonzero, then $v(J_b(p^j-1))=p-b-2-j$ for every $j>p-b-2$. The $h=1$ term has precisely that negative valuation. For $2\le h\le p^j$ one has $v(p^j-1+h)=v(h-1)$, and for $h>p^j$ use the upper bound $\log_p(2h)$; the other terms are all integral by (5). Thus the extra contribution at extreme carries is detected by an actual torsion differential. This is distinct from asserting that the divided moment $N_p(0)$ of the original rank-two section is nonzero.
