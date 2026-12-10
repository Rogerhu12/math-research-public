# R1653 — The opposite-prime denominator of the original ordinary tangent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-opposite-prime-denominator-of-the-single-original-ordinary-tangent-approximation.md)。以下保留全部证明正文。

# The exact opposite-prime denominator of the single original ordinary tangent approximation

Use the actual coefficient-225 numerator $C$, the split prime $q=\pi a,\ a=\bar\pi$, and the two connected Igusa markings on $E:y^2=x^3+1$. Write $g=1+q$, $D=q^{s-1}$, $N=q^s$, $s\ge2$. Enlarge the fixed exceptional set for the old field and the integral models. Write $m_\pi,m_a$ for the two tame-trivial first logarithmic moments on the units. We use the finite *single-numerator* approximation
$$
          A_s=\sum_{j\bmod N}L_s(j)\,\mu_{\pi,C}(j+N\mathbf Z_q).
$$
Here $L_s(j)$ is the ordinary logarithmic index modulo $D$, represented in $[0,D-1]$, and is zero at nonunits. Then $A_s\equiv m_\pi\bmod q^{s-1}$ in the first completion. Its exterior denominators at places away from $q$ are bounded by one fixed old scaling, by the [algebraic formula for each marked cylinder](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). All valuations below at the opposite completion satisfy $v_a(q)=1$.

Let $F(Y)=\int_{\mathbf Z_q^\times}(1+Y)^{\ell(x)}\,d\mu_{a,C}(x)$, $\ell(x)=\log\langle x\rangle/\log g$, using the *other* original measure. It has $F(0)=0,\ F'(0)=m_a$. When $F\ne0$, let $\mu$ be its coefficient content valuation and $\lambda$ the initial order of $q^{-\mu}F\bmod q$. In particular $\lambda\ge1$. Put
$$
                        w(n)=n+\lceil n/(q-1)\rceil .
$$
If $\lambda\ge2$, the same algebraic number that approximates $m_\pi$ satisfies
$$
       v_a(A_s)=\mu-1+\frac{w(\lambda-1)}{q^{s-1}}
                   \qquad\text{whenever }q^{s-1}>w(\lambda-1).        \tag{1}
$$
In all cases $v_a(A_s)\ge-1$. For $\lambda=1$, $v_a(A_s)=\mu-1$ whenever
$\sum_{e=0}^{s-2}\kappa_a^e\not\equiv0\bmod q$, with $\kappa_a=\eta_{a,C}/\pi$ from the actual connected Euler identity. This occurs at infinitely many depths, including $s=2$. The estimate $v_a(A_s)\ge-1$ holds at all opposite places for the corresponding old conjugates. These statements leave the two markings distinct. In particular, for $\mu=0,\lambda\ge2$, a negative opposite valuation in (1) is compatible with $m_a=0$.

## The exact integral transform

On integral power series in $T$ over the unramified study ring, set
$$
 \Theta(T)=\sum_{\epsilon\in\mu_{q-1}}(1+T)^\epsilon,\qquad
 \sigma f(T)=f((1+T)^g-1),\quad \Delta=\sigma-1,\qquad
 \mathcal H(T)=(F(Y)/Y)(\Delta)\,\Theta(T).                           \tag{2}
$$
The series of operators converges in the $(q,T)$-adic topology. Indeed $\sigma(T)-T\in(q,T)^2$, and subtraction after substitution raises the $(q,T)$-adic filtration on series with zero constant. The operator $\Delta$ kills constants.

Fix compatible generators of the opposite connected line and primitive Fourier roots $\xi_k$ of orders $q^k$ in that marking. At $k\ge2$, define
$$
 H_k(\xi)=q^{1-k}\sum_{v\bmod q^k} L_k(v)\xi^v.
$$
At a primitive root the finite Fourier multiplier satisfies the exact identity
$$
 H_k(\xi^g)-H_k(\xi)=\sum_{\epsilon\in\mu_{q-1}}\xi^\epsilon
                       =\Theta(\xi-1).                               \tag{3}
$$
Indeed when replacing $v$ by $g^{-1}v$ the logarithmic index decreases by one with a wrap at the zero index. The constant decrease sums to zero over units at a primitive character of conductor $q^k,\ k\ge2$. The wrap has exactly the Teichmüller lifts as its support. At fixed $k$ the operator on the finite orbit is power-bounded and topologically nilpotent after subtracting the identity: its order is a power of $q$. Therefore the definition of the Mellin transform by integrating $g^{\ell(u)}$-translations, or integral approximation by locally constant functions, gives
$$
          \int_{\mathbf Z_q^\times}H_k(\xi^u)\,d\mu_{a,C}(u)
                   =\mathcal H(\xi-1).                                \tag{4}
$$
Here $H_k$ is invariant under the Teichmüller factor of $u$. Every value in (4) is algebraic, since it uses a finite sum of the actual algebraic cylinder masses. At a primitive $q$th root $\Theta(\xi_1-1)=-1$ and $\sigma$ fixes the argument, so $\mathcal H(\xi_1-1)=-m_a$ exactly. At the origin, $\mathcal H(0)=(q-1)m_a$.

To apply (4) to the one number $A_s$, the marked opposite-ray formula gives the cylinder at $j$ as $(\eta_{\pi,C}/a)^s C_a(Q_j)$ with $Q_j$ linearly indexed. In the $a$-completion $C_a(Q_j)=\int \xi_s^{r j x}\,d\mu_{a,C}(x)$, for the actual unit index $r$ of that generator under the second Igusa marking. This is the same torsion frame in both formulas. After summing over $j$, let
$$
               J_s=\frac{a^s A_s}{\eta_{\pi,C}^s q^{s-1}} .
$$
For a root of order $q^k,\ k\ge2$, the Fourier transform of $L_s$ divided by $q^{s-1}$ is $H_k$: summing the lifts of each unit class gives $q^{s-k}L_k$ plus a constant on units, which contributes zero. On the roots of exact order $q$ it is constant, as it is on the root of order one. Both of these shell contributions integrate to zero. Indeed the full mass is zero, and on $q^e\mathbf Z_q$ the connected Euler identity is the pushforward by $(a/\pi)^e$ with unit multiplier $\kappa_a^e$. Thus each complete shell and the innermost disc have zero mass. Using $k=s-e$ gives
$$
              J_s=\sum_{e=0}^{s-2}\kappa_a^e
                    \mathcal H(\xi_{s-e}^{\,r_e}-1),\qquad
              r_e=r\big(a/(q\pi)\big)^e\in\mathbf Z_q^\times .       \tag{5}
$$
As usual $a,\pi$ in $r_e$ are taken in the $a$-completion. This formula gives $J_s$ integral and $v_a(A_s)=v_a(J_s)-1$. In particular at depth two the same native approximation reads the opposite digit via $J_2\equiv-m_a$ in the residue field. At all depths it gives
$$
                J_s\equiv -m_a\sum_{e=0}^{s-2}\kappa_a^e
                                      \pmod{\mathfrak m_a}.            \tag{6}
$$
Here reduction is in the residue field of the ramified torsion extension, not modulo its ideal generated by $q$.

## Exact order in the formal parameter

For every $n\ge0$ one has the purely integral-series identity of orders
$$
            \operatorname{ord}_T\big(\Delta^n\Theta\bmod q\big)
                  =qn+((-n)\bmod(q-1))=(q-1)w(n),                    \tag{7}
$$
where the residue in parentheses is taken between $0$ and $q-2$. In particular these orders are strictly increasing, including order zero for $n=0$.

To prove it, the coefficient of $T^m$ is the $n$th forward difference at $z=0$ of
$$
             \sum_{\epsilon\in\mu_{q-1}}\binom{\epsilon g^z}{m}.
$$
For each $\epsilon$, write $c=\epsilon\bmod q\ne0$, and use base-$q$ digits $z_i,x_i$ of $z$ and $x=\epsilon g^z$. We have $x_0=c$ and
$$
                     x_{i+1}=c z_i+
                    f_{\epsilon,i}(z_0,\ldots,z_{i-1})\pmod q .
$$
Indeed $g^{q^i}\equiv1+q^{i+1}\bmod q^{i+2}$, including $i=0$. Thus a change in $z_i$ has the displayed linear effect on $x_{i+1}$. For $m=q h+b,\ 0\le b<q$, Lucas's formula gives $\binom{x}{m}$ modulo $q$ as $\binom cb\prod_i\binom{x_{i+1}}{h_i}$. In the basis $\binom{z}{j}$ its largest possible index is $h$; the coefficient at $h$ is $\binom cb c^{\sum h_i}$. To check the index bound, expand first in the highest digit $z_i$ in the basis $\binom{z_i}{a}$: degree is at most $h_i$ and the coefficient at $h_i$ is $c^{h_i}$ times the product on lower digits. Terms with a smaller highest digit always have smaller total index, since any function of the lower digits has an expansion using each digit degree at most $q-1$. Induction and Lucas identify these product basis functions with $\binom{z}{j}\bmod q$. This argument applies at every nonnegative integer $z$, which suffices for the finite difference.

Terms with $m<qn$ therefore have zero $n$th difference. At $m=qn+b$, summing the top coefficient over $c$ gives
$\sum_{c\in\mathbf F_q^\times}\binom cb c^{\sum n_i}$.
For $b<(-n)\bmod(q-1)$ all power sums vanish. At the first allowed $b$ only the leading term survives; the result is $-1/b!\ne0$. This proves (7).

After removing $q^\mu$ in (2), the first nonzero coefficient of $F/Y\bmod q$ has index $\lambda-1$. By (7) this one index supplies the first nonzero $T$-term of $q^{-\mu}\mathcal H\bmod q$. Set $d=(q-1)w(\lambda-1)$. For $k\ge1$, specialization at any primitive argument therefore has valuation at least
$$
              \mu+\min\{1,d/\varphi(q^k)\},
$$
with equality whenever $d<\varphi(q^k)$. Indeed the first unit coefficient of the integral series dominates all others in that case. If $\lambda\ge2$ and $d<\varphi(q^s)$, every earlier summand of (5) has strictly greater valuation than the last-depth term $e=0$. This proves (1), without a bound on $\lambda$. If $\lambda=1$, use (6) after removing $q^\mu$, as justified directly by (2) and (5). Its geometric sum is nonzero infinitely often since $\kappa_a$ is an unramified unit of finite residual order. The zero threshold in the first completion is still determined by the original tangent; the opposite denominator law describes the very same numbers.


## 补证：The absolute height of a single fixed-field product

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-absolute-height-of-one-fixed-field-product-of-the-original-finite-ordinary-tangent-readings.md)。以下保留全部证明正文。

# The absolute height of one fixed-field product of the original finite ordinary tangent readings

Let $q=\pi a$ be a sufficiently large ordinary split prime, $K=\mathbf Q(\sqrt{-3})$, $g=1+q$, $N=q^s$ and $D=q^{s-1}$, with $s\ge2$. Keep the true single-section sum [whose opposite denominator is known](../notes/2026-12-10-the-exact-opposite-prime-denominator-of-the-single-original-ordinary-tangent-approximation.md). For $u\in(\mathbf Z/D)^\times$ use the generator $g^u$ and write $A_{s,u}$ for that sum. Its coefficients on units are the least nonnegative representatives of $u^{-1}\ell(x)\bmod D$, where $\ell(x)=\log\langle x\rangle/\log g$. Its coefficient on nonunits is zero. Choose a fixed old field over $K$ containing the normalization, and let $L_s$ contain that field and the $a^s$-division line. Define
$$
 Z_{q,s}=\operatorname{N}_{L_s/K}
        \left(\prod_{u\in(\mathbf Z/D)^\times} \frac{A_{s,u}}D\right),
 \qquad T_s=[L_s:K]\varphi(D).
$$
Enlarging $L_s$ raises both the product and its degree normalization by the same power. This norm is taken to the imaginary quadratic field, so the two study places remain distinct.

Let $m_\pi$ be the actual native tangent at $\pi$. Let $\mu,\lambda$ be the content valuation and the residual Weierstrass degree of the nonzero opposite unit Mellin series in the preceding source. For $\lambda\ge2$ set $w=\lambda-1+\lceil(\lambda-1)/(q-1)\rceil$. For $D>w$ the product is nonzero, and its absolute logarithmic Weil height satisfies
$$
 \begin{split}
 b_{q,s}\ \le\ \frac{h(Z_{q,s})}{T_s}
     &\le b_{q,s}+\tfrac12\log(1+C_1q)+C_2,\\
 b_{q,s}&=\frac{\log q}{2}
   \left[(s-1-v_\pi(m_\pi))_+
                    +(s-\mu-w/D)_+\right].                            \tag{1}
 \end{split}
$$
The constants are absolute for the fixed physical section, in particular independent of the prime and the depth. A vanishing $m_\pi$ contributes zero in its positive-part expression. When $\lambda=1$, the same bounds hold with $w=0$ at all depths with $\sum_{e=0}^{s-2}\kappa_a^e\not\equiv0\bmod q$. This gives infinitely many depths. Thus for each fixed prime the limit of $h(Z_{q,s})/(T_s s\log q)$ is $1$ if $m_\pi\ne0$ and $1/2$ if $m_\pi=0$, through all the indicated depths.

## The two finite valuations survive in the norm

The true ordinary section is rational in its fixed reduced frame, up to its specified fixed scalar. Over the old field the primitive $a^s$-point is acted on by the full unit group modulo $q^s$ (already by inertia at $a$). Over any old embedding the masses are the same marked conjugate mass vector, with a scalar reindexing and the fixed old normalization. For the rational $C=\sigma^{90}P_{225}(x^3)$ any change of Igusa generator acts by a unit on the argument. A principal logarithm then acquires a constant which is killed by the zero unit mass. In particular for every conjugate over $K$ the negative valuation at $\pi$ of $A_{s,u}/D$ equals $(s-1-v_\pi(m_\pi))_+$. If the latter is positive all the valuations have the same negative sign and the same size. Otherwise all are integral.

At $a$ the transformation from $g$ to $g^u$ multiplies the logarithmic coordinate by a unit. The opposite Mellin series undergoes the substitution $(1+Y)^{u^{-1}}-1$, which preserves $\mu,\lambda$. In the proof by base-$q$ digits, replacing $g^z$ by $g^{uz}$ multiplies the leading digit coefficients by the nonzero residue of $u$ to the corresponding digit sums, so the first surviving degree is unchanged. Equivalently, the operator $\sigma^u-1$ equals $(\sigma-1)$ times a unit power series in $\sigma-1$. Thus formula (1) of the preceding source applies to every orientation and conjugate. Their common valuation at $a$ after division by $D$ is $\mu-s+w/D$; in the stated case $\lambda=1$ it is $\mu-s$. The geometric sum specifying the depths does not depend on $u$. Conjugating the primitive division generator only introduces a unit reindexing inside that formula. These exact valuations also give nonvanishing. It follows that the two normalized negative valuations in (1) persist under multiplication and the norm. Each has weight $\log q/2$ in the absolute height on $K$.

At every remaining place the integer coefficients of $A_{s,u}$ add no denominators. The model norm of the physical holomorphic section at prime-to-residue-characteristic torsion is integral away from a fixed old set. At the old places one fixed scalar bounds it, by potential good reduction and the rigidified line bundle. The factor $\eta_{\pi,C}^s/a^s$ is a unit outside the study prime. The exterior finite height of the product divided by $T_s$ is therefore at most a fixed $C_2$. See [the connected and opposite torsion evaluations, final section](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

## Removing the depth from the archimedean error

At a complex embedding the same torsion evaluation yields $|m_j|\le C/\sqrt N$ for the additive masses $m_j$, uniformly at every old embedding. Put $E_i=\sum_{\epsilon\in\mu_{q-1}}m_{\epsilon g^i}$ for $i\in\mathbf Z/D$. Then $\sum_i E_i=0$ and $\sum_i|E_i|^2\le (q-1)C^2$. The conjugates over the old field sample all cyclic shifts $i\mapsto i+r$ uniformly. The extra tame reindexing permutes the finite sum defining $E_i$.

Let $a_u(i)=[u^{-1}i]_D/D$, with the least nonnegative residue, and use the unnormalized Fourier transform on $\mathbf Z/D$. The coefficient at a nontrivial character $\chi$ has modulus $|1-\chi(u)|^{-1}$, by summing an arithmetic progression. If $\chi$ has order $f=q^l>1$, averaging its squared modulus over $u$ gives exactly
$$
    \frac1{\varphi(f)}\sum_{\zeta\ {\rm primitive\ of\ order}\ f}
                       |1-\zeta|^{-2}
           =\frac{f(1+1/q)}{12}.                                      \tag{2}
$$
Indeed the sum over all nonidentity $f$th roots is $(f^2-1)/12$, by twice logarithmically differentiating $(X^f-1)/(X-1)$ at $1$ and using $|1-\zeta|^{-2}=-\zeta/(1-\zeta)^2$. Subtracting the corresponding sum for $f/q$ proves (2).

Parseval for the shifts supplies a factor $D^{-2}$ on the squared coefficient sum. Since the trivial character of $E$ vanishes, (2) gives
$$
 \frac1{D\varphi(D)}
     \sum_{r\bmod D}\sum_{u\in(\mathbf Z/D)^\times}
       \left|\sum_i a_u(i)E_{i+r}\right|^2
 \ \le\ \frac{1+1/q}{12}\sum_i|E_i|^2
 \ \le\ \frac{C^2(q-1/q)}{12}.                                       \tag{3}
$$
The quantities inside the absolute value are exactly the conjugates of $A_{s,u}/D$. Applying $\log^+|z|\le\frac12\log(1+|z|^2)$, and then concavity of $\log$, bounds the positive logarithm of the norm divided by $T_s$ by $\frac12\log(1+C_1q)$. This proves (1), including its lower bound since the two known finite negative valuations alone contribute $b_{q,s}$.

One may instead use a single compatible generator $g^u$ through all depths for almost every $u\in\mathbf Z_q^\times$. At depth $s$ let $H_s(u)$ be the archimedean part of $h(A_{s,u}/D)$. Jensen applied over the embeddings gives $\mathbf E_u e^{2H_s(u)}\le1+C_1q$. For any $\delta>0$ the proportion with $H_s(u)>\frac12\log(1+C_1q)+(\frac12+\delta)\log(s+1)$ is at most $(s+1)^{-1-2\delta}$. Summability gives the asserted compatible choice and the same two limiting slopes. The fixed-field product in (1) requires no choice of a generator. The strict separation in these height slopes tests $m_\pi$ individually; to obtain the desired infinitude one still needs the larger slope for infinitely many study primes.

## 补证：The normalized primitive and its prime divisors

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md)。以下保留全部证明正文。

# The normalized cyclic primitive of the original ordinary masses and its prime divisors

Let \(q=\pi a\), \(a=\bar\pi\), be a sufficiently large ordinary split prime for the coefficient-225 numerator \(C=\sigma^{90}P_{225}(x^3)\). Take \(s\ge2\), \(N=q^s\), \(D=q^{s-1}\), \(d=(q-1)/6\), and \(n=dD\). Work over a fixed old field containing the CM rigidifications, unramified at the study prime. Put \(m_j=\mu_{\pi,C}(j+N\mathbf Z_q)\) with its actual opposite-ray algebraic value. All six labels in a \(\mu_6\)-orbit give the same mass. Choose a generator \(G\) of the group \((\mathbf Z/N)^\times/\mu_6\). Its principal index \(u=\log\langle G\rangle/\log(1+q)\) is a unit modulo \(D\). For \(r\in\mathbf Z/n\) write \(b_r=m_{G^r}\). In the cyclic ray field of these values the automorphism \(\sigma\) induced by \(G\) sends \(b_r\) to \(b_{r+1}\). One may use the degree-\(n\) fixed field of \(\mu_6\) on the full division line, including when a particular value has a stabilizer.

## The actual common divisor of the masses

Every \(b_r\ne0\). The quotient \(b_i/b_j\) is an algebraic unit at **every** finite place. At the two study places the individual values satisfy
\[
                  v_\pi(b_r)=0,\qquad
                  v_a(b_r)=-s+6/\varphi(N).
\]
Indeed the [opposite-ray evaluation](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) identifies \(b_r=(\eta_\pi/a)^s C_a(Q_r)\) at a primitive point \(Q_r\) on \(E[a^s]\). At \(a\) the local parameter has valuation \(1/\varphi(N)\), and \(C\) has its first nonzero term \(35z^6\). At \(\pi\) the line is étale and the reduction of the primitive point avoids all six fixed kernels in the divisor of \(C\).

Here is the verification at the old places, including the places of bad reduction. Pass to a fixed field of good reduction at the chosen place. The rigidified symmetric line extends over the resulting abelian scheme, with the cubical identification and its torsion norm. Changing a fixed extension of the section contributes a common vertical multiple of the special fiber, since that fiber is irreducible. Its horizontal divisor is the sum of the six kernels [in the original sigma factorization](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md). Their supports in the special fiber are annihilated by a fixed integer prime to \(q\). All the \(Q_r\) remain of exact order \(q^s\) when the residual characteristic differs from \(q\). Consequently none meets this divisor, and the valuation from the vertical multiple is identical for each \(r\). The torsion rigidifications have unit norm in the cubical model, by its integral multiplication isomorphism. Taking quotients and descending proves the assertion also at the old places.

There is an absolute normalization check:
\[
        \prod_{j\in(\mathbf Z/N)^\times}m_j
                  =a^6\left(\frac{\eta_\pi^s}{1296a^s}\right)^{\varphi(N)} .
\]
Indeed the product of \(C_a(Q)\) over nonzero points of \(E[a^s]\) is \(a^{6s}1296^{-(N-1)}\). Dividing by the product on \(E[a^{s-1}]\) leaves precisely the primitive points. [Full division product](../notes/2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md).

## The integral affine difference equation

The unit sphere has total mass zero, so \(\sum_r b_r=0\). Take its unique cyclic primitive of mean zero and divide by its own mass:
\[
       B_r=\frac1n\sum_{i=0}^{n-1} i\,b_{r+i},\qquad Y_r=B_r/b_r .
\]
Cyclic reindexing gives \(B_{r+1}-B_r=b_r\), and hence
\[
       \sigma Y_r=\frac{b_r}{b_{r+1}}(Y_r+1),\qquad
       \operatorname N(Y_r)=\operatorname N(Y_r+1).
                                                               \tag{1}
\]
The norm is to the fixed old field; the product of the multipliers in (1) is one. The two norms are nonzero: if any \(B_r\) vanished, then all its conjugates would vanish, contradicting their nonzero successive differences. At all exterior places \(dY_r\) is integral, since \(D\) is a unit there and every ratio in its defining sum is integral.

At the native place, write \(A^{(r)}_{s,u}\) for the [original single-section logarithmic approximation](../notes/2026-12-10-the-exact-opposite-prime-denominator-of-the-single-original-ordinary-tangent-approximation.md) in orientation \(g^u\), with masses reindexed by \(G^r\). Its coefficient at \(G^i\) is \([i]_D\), the representative in \([0,D-1]\). Thus one has the exact comparison
\[
      Y_r=\frac{A^{(r)}_{s,u}}{6dD\,b_r}
                 +\frac{1}{d}\sum_{i=0}^{n-1}
                            \left\lfloor\frac iD\right\rfloor
                                      \frac{b_{r+i}}{b_r}.             \tag{2}
\]
The second term is integral at both study places. The first is the original native approximation with its full tame average, including all six equal labels. Its congruence modulo \(D\) is the actual logarithmic moment \(u^{-1}m_\pi\): moving the logarithm by a constant contributes zero against the total unit mass. Since \(v_\pi(b_r)=0\), this proves
\[
          \max(0,-v_\pi(Y_r))
                        =\max(0,s-1-v_\pi(m_\pi)).                    \tag{3}
\]

At \(a\), let \(\mu,\lambda\) be the content and the residual Weierstrass degree of the nonzero opposite unit Mellin series. Write \(w(k)=k+\lceil k/(q-1)\rceil\). For \(\lambda\ge2\), \(D>w(\lambda-1)\), the first term in (2) has valuation
\[
                \mu+\frac{(q-1)w(\lambda-1)-6}{\varphi(N)}>0 .
\]
For \(\lambda=1,\ \mu=0\), it has valuation \(-6/\varphi(N)\) at the infinitely many depths specified by the opposite-denominator formula. For \(\mu\ge1\) it is integral at all sufficiently large such depths, and for \(\lambda=1\) the general lower bound \(v_a(A_{s,u}^{(r)})\ge\mu-1\) follows by applying the integral transform to \(q^{-\mu}F\). Reindexing by the old Galois action preserves these valuations, as does changing the principal generator by a unit. In particular when both genuine tangents vanish, \(\lambda\ge2\) and \(dY_r\) is an algebraic integer for every sufficiently large \(s\) and every \(r\).

Whenever \(Y_r\) is integral at \(a\), its residue there is prescribed:
\[
                        \overline{Y_r}=(\bar G^{\,6}-1)^{-1}.
                                                               \tag{4}
\]
Indeed the line extension is totally ramified at \(a\); \(\sigma\) fixes the residue and \(b_{r+1}/b_r\equiv G^6\) by the actual leading term at the origin. The order of the image of \(G\) in \(\mathbf F_q^\times/\mu_6\) is \(d>1\). Reducing (1) proves (4) for every conjugate.

## Exterior support and size

At a place above a prime outside \(qd\) the elements \(Y_r\) are integral. If the decomposition group contains \(\sigma^j\) and \(Y_r\) vanishes in its residue field, then
\[
                      \sum_{i=0}^{j-1}b_{r+i}/b_r\equiv0 .
                                                               \tag{5}
\]
In fact \(\sigma^jY_r=Y_{r+j}\) vanishes there as well. Subtract \(B_r\) from \(B_{r+j}\) and use that \(b_{r+j}/b_r\) is a unit. In particular the norm in (1) has no prime divisor outside \(qd\) whose decomposition group is the whole cyclic group. At all other exterior places (5) retains an actual partial sum of the original marked values.

For comparison, an upper bound over the complex embeddings is available for the unnormalized \(B_r\) uniformly in depth. Take every cyclic orientation \(\sigma^t,\ t\in(\mathbf Z/n)^\times\), using its own mean-zero primitive. The Fourier multiplier for a character of order \(f>1\) has squared modulus averaging to \(f\prod_{\ell\mid f}(1+1/\ell)/12\), by Möbius inversion of the exact sum over all nonidentity \(f\)-th roots. This multiplier acts on the discrete Fourier transform of \(b\) without a constant term. With the orbit average in \(r\), Parseval gives
\[
     \operatorname{avg}_{t,r}|B_{r,t}|^2
       \le \frac1{12}\prod_{\ell\mid n}(1+1/\ell)\sum_{r=0}^{n-1}|b_r|^2
       \le \frac{C_0^2}{72}\prod_{\ell\mid n}(1+1/\ell).
\]
Here the torsion model norm bounds \(|b_r|\le C_0/\sqrt N\) at every fixed old embedding. The normalized \(Y_r\) additionally contains \(1/b_r\); the full primitive product above has geometric mean modulus \(N^{-1/2}1296^{-1}|a|^{6/\varphi(N)}\). Thus integrality and the exterior restriction (5) apply to a normalized quantity with this real depth cost. The support restrictions and the two local readings do not yet force the native tangent to be nonzero for infinitely many study primes.

## 补证：Archimedean concentration and first exterior divisors

完整补证原稿见 [来源笔记](../notes/2026-12-10-archimedean-concentration-and-the-first-possible-exterior-primes-of-the-marked-ordinary-cyclic-primitive.md)。以下保留全部证明正文。

# Archimedean concentration and the first possible exterior primes of the marked ordinary cyclic primitive

Use the [normalized cyclic primitive](../notes/2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md) at a fixed ordinary prime \(q=\pi a>7\) outside the old set. Let \(s\) increase, \(N=q^s,\ d=(q-1)/6,\ n=dq^{s-1}\); the group \(H_s=(\mathbf Z/N)^\times/\mu_6\) acts on the entire primitive marked sphere. Choose a simultaneous system of division points and a compatible generator \(G\). Write \(b_{s,r}\) for the actual additive mass at \(G^r\), \(r\in\mathbf Z/n\). For any \(t\in(\mathbf Z/n)^\times\) set
\[
       B_{s,r,t}=\frac1n\sum_{j=0}^{n-1}j\,b_{s,r+tj},
             \qquad Y_{s,r,t}=B_{s,r,t}/b_{s,r}.
\]
All finite orientations occur among the possible generators. Two conclusions here retain the same \(Y\). At infinitely many depths some orientation satisfies
\[
       \#\{r:\ |Y_{s,r,t}|\ge c_q\sqrt{q^s}\}\ \ge\ c_q n             \tag{1}
\]
at one fixed complex embedding, for \(c_q>0\) independent of \(s\). Hence \(h(Y_{s,0,t})\gg_q s\log q\) along these depths. At an exterior prime a new numerator valuation, beyond all valuations at the immediately smaller depth with the induced orientation, requires complete splitting in the wild subextension of degree \(q^{s-1}\).

## Exact transfer of divisibility

The trace from layer \(s\) to \(s-1\) sends \(b_{s,r}\) to \(b_{s-1,r}\), since its \(q\) conjugates run through the lifts of the given cylinder. It also sends \(B_{s,r,t}\) to \(B_{s-1,r,\bar t}\). Indeed the trace commutes with the shift, the successive difference of the trace is the lower mass, and its average is zero. These two conditions determine the lower primitive in characteristic zero.

At every exterior place all \(b_{s,r}\) have the same valuation \( -v(1296)\), independent of \(s\). Injectivity of prime-to-residual-characteristic torsion and the six-factor divisor give equality across \(r\), as in the preceding source. Taking the valuation of the exact full primitive product there gives the stated value. Consequently the trace identities yield
\[
       Y_{s-1,r,\bar t}
        = \sum_{k\in\ker(H_s\to H_{s-1})}
                  \frac{b_{s,r+k}}{b_{s-1,r}}Y_{s,r+k,t},            \tag{2}
\]
where the coefficients are units at every exterior place and sum to one.

Fix a place over a prime of the old field away from \(q\), and use compatible prolongations. If its decomposition group at layer \(s\) contains the kernel in (2), all \(q\) summands \(Y_{s,r+k,t}\) have the same valuation. In the valuation on the fixed algebraic closure this gives
\[
       v(Y_{s,r,t}+x)\ \le\ v(Y_{s-1,r,\bar t}+x)                    \tag{3}
\]
for any \(x\) in the old field; one may take \(x=0\). The kernel is the unique subgroup of order \(q\) in \(H_s\). Every subgroup whose order is divisible by \(q\) contains it. If (3) fails, the entire decomposition group therefore has order prime to \(q\), which gives complete splitting in the degree-\(q^{s-1}\) wild subfield. For an unramified exterior prime with ray character value \(v\in\mathbf Z_q^\times/\mu_6\), the splitting condition is \(v^{q-1}=1\bmod q^s\). Formula (3) is valid for varying orientations provided the smaller layer has its actual reduction \(\bar t\).

## Positive complex energy carried by the highest wild conductor

Fix the old embedding and use the canonical complex metric on the marked theta line. At a primitive opposite-division point \(Q_r\), one has
\[
        |b_{s,r}|^2=N^{-1}\|C(Q_r)\|^2 .
\]
The kernel \(E[a^s]\) is the lattice \(a^{-s}\Lambda/\Lambda\). The full averages of the continuous function \(\|C\|^2\) on these points converge to its positive Haar integral. For example the mesh of the rotated lattice is \(O(N^{-1/2})\), so this follows directly from uniform continuity on the complex torus. Subtracting the sublattice for level \(s-1\) and accounting for the six equal labels proves
\[
       \sum_{r\bmod n}|b_{s,r}|^2\ \longrightarrow\
             c=\frac{1-q^{-1}}6\int_{E(\mathbf C)}\|C\|^2>0.           \tag{4}
\]
Let \(\widehat b_s(k)=\sum_r b_{s,r}e^{-2\pi i kr/n}\). The values at \(q\mid k\) come from the level-\((s-1)\) characters exactly, by the trace identity. Parseval at the two levels gives
\[
        \frac1n\sum_{q\nmid k}|\widehat b_s(k)|^2
                 \longrightarrow c(1-q^{-1}).                        \tag{5}
\]
In particular a highest-wild-conductor coefficient has magnitude bounded below at each sufficiently large depth. Write \(M_s=\max_k|\widehat b_s(k)|\); the trivial coefficient vanishes. This sequence is nondecreasing since all old coefficients persist. If it is bounded, (5) gives \(|\widehat b_s(k)|\ge c'_q M_s\) at some \(q\nmid k\) at every sufficiently large depth. If it is unbounded, choose the infinitely many depths where its value exceeds the preceding one, and take a maximizing coefficient. It necessarily satisfies \(q\nmid k\). Thus in either case infinitely many depths have a highest-wild frequency with \(|\widehat b_s(k)|\ge c'_q M_s\).

At such a depth the integer \(e=(k,n)\) divides \(d\). There exists a unit \(t\bmod n\) with \(kt=e\bmod n\): the inverse of \(k/e\) modulo \(n/e\) lifts to a unit modulo \(n\). The normalized Fourier coefficient of \(B_{\bullet,t}\) at \(k\) now has magnitude
\[
     \frac{|\widehat b_s(k)|}{n|e^{2\pi i e/n}-1|}
                       \ \ge\ \alpha_q M_s,\qquad
                    \alpha_q=c'_q/(2\pi d).
\]
Consequently the orbit average of \(|B_{\bullet,t}|\) is at least \(\alpha_q M_s\). On the other hand its orbit average square is bounded above by \(M_s^2/12\), using \(\sum_{j=1}^{n-1}|e^{2\pi i j/n}-1|^{-2}=(n^2-1)/12\). Cauchy–Schwarz on the set where \(|B_{\bullet,t}|\ge\alpha_q M_s/2\) shows that this set has proportion at least \(3\alpha_q^2\). Since \(M_s\gg_q1\) and \(|b_{s,r}|\le C_0/\sqrt N\), division by the actual mass gives (1). The \(n\) conjugates at the fixed old embedding have their usual common positive weight in the absolute height, even if some of the values coincide. This proves the asserted height lower bound.

The estimate concerns positive logarithms. To turn (3) into a growth estimate for the norm of \(Y\), the negative logarithms at the other complex conjugates must also be controlled. Neither (1) nor (5) replaces this missing bound, and they give no implication from finite-layer nonvanishing to an infinite family of nonzero central tangents.