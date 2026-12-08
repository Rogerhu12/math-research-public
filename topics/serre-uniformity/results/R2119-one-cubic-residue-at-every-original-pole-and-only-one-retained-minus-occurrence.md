# A simultaneous cubic residue at every true pole and at most one retained minus occurrence

状态：已证明。会话 Astra-serre-272e3495-20261206；2026-12-08。适用于原分子为有号立方的同一非整曲线；没有证明每条曲线必有一个2非三次剩余的极点。

Let $E/\mathbf Q$ be non-CM with nonintegral $J=j(E)=A/H$ in lowest terms, $H>1$, and $A$ a **signed integer cube**. This includes any actual exceptional prime $p>37$ with $p=1\bmod3$ by [R15](../results/R15-ramification-splitting-and-cube-numerator.md), and includes every rational cube $J$. Let $P$ be a product of distinct actual prime powers $p^{h_p}$ of its nonsplit normalizers at $p>37$. The true quotient fields may all be different. Put $F=\mathbf Q(\sqrt{J(J-1728)})$ and choose either root $u$ of $u+u^{-1}=2-J/432$. Write $m$ for the largest divisor of $P$ for which $u$ is an actual $m$-th power in $F$. This divisor exists: coprime power exponents can be combined by Bézout, and the powers of a single prime are nested. The choice of the other root gives the same $m$.

If even one true pole $q\mid H$ has $2\notin\mathbf F_q^{\times3}$, put $m_-=\prod_{p=2\bmod3}p^{v_p(m)}$. Then
$$
    m_-=1\quad\text{or}\quad
    m_-=p,\quad p\mid A,\quad
            2p\in\mathbf F_r^{\times3}\ \text{ for every }r\mid H .            \tag{1}
$$
Thus $\Omega(m_-)\le1$ over **all** such coefficient primes and all their layers together. If $A$ is prime to all the selected $p=2\bmod3$, then $m_-=1$. One does not need to exhibit a nontrivial cube root at every pole: a single noncube $2$ suffices, while the condition on a potential remaining coefficient uses every pole. The signs of $J$ and $J-1728$ are arbitrary here.

In particular in the imaginary region $0<J<1728$, $v_2J\ge4,v_3J\ge3$, one has $m=P/b$ for the order $b$ of the **one** ordinary signed pole ideal class of [the true pole theorem](../results/R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md). So the product of all attained $p=2\bmod3$ powers divides this same $b$, up to only one possible factor $p$ characterized by (1). In particular choosing all highest attained layers is legitimate. The cube-numerator square-$c_4$ rational-root case is already excluded by [R2101](../results/R2101-signed-square-c4-and-a-cubic-original-numerator.md). The proof below also identifies the real quadratic unit which must be retained when $F$ is real.

## 1. The common factors at a numerator coefficient

Let $n>1$ be any divisor of $m$. Fix $z=z_n\in F$ with $z^n=u$. All primes in $P$ exceed $37$, so this root is unique in a field of degree at most two. In the quadratic case its conjugate is $z^{-1}$, and $x=z+z^{-1}=a/c$ is rational in lowest terms with $c>0$. In the rational case the same conclusion is immediate. Write $f=(n-1)/2$ and
$$
 D_n(z+z^{-1})=z^{-f}(1+z+\cdots+z^{n-1}),\qquad
                      Q_n=c^f D_n(a/c).
$$
This is an integral polynomial $D_n$ in its trace variable, monic of degree $f$: it is $1+\sum_{j=1}^f(z^j+z^{-j})$ and the monic trace polynomials obey $T_{j+1}=XT_j-T_{j-1}$. Thus $(c,Q_n)=1$. The nonzero original numerator gives $Q_n\ne0$. The symmetric geometric sum gives the exact identity
$$
                     J=\frac{432(2c-a)Q_n^2}{c^n}.                         \tag{2}
$$
Its cancellation divides $432$ because $(c,2c-a)=(c,Q_n)=1$. The original $J$ is integral at $2,3$ by the genuine original Tate congruences (every true pole is $1$ or $-1\bmod p$ at each coefficient). Since $n>37$, a factor of $2$ or $3$ in $c$ would have contributed a strictly positive denominator valuation even after cancellation by $432$. Hence $(c,6)=1$, $H=c^n$, and $A=432(2c-a)Q_n^2$ with sign. This also implies $v_2J\ge4,\ v_3J\ge3$. These two small-place conditions are automatic as soon as $m>1$; no sign or archimedean condition entered.

For each coefficient $\ell\mid(n,A)$ include its full $\ell^{v_\ell n}$ in a product $e_n$ exactly if the reduction of $z_n$ at a place over $\ell$ is $1$. Such a reduction exists since $x$ is integral at $\ell$ ($\ell\nmid H$); both roots of its trace polynomial are units. Conjugation inverts the root, so the condition is independent of the place and of the initial root. We show, in $\mathbf Q^\times/\mathbf Q^{\times3}$, the two identities
$$
                   [Q_n]=[e_n],\qquad [\,2c-a\,]=[4e_n].                  \tag{3}
$$
At $2,3$ the unit $z_n$ reduces in a field of at most $r^2$ elements. A zero of its geometric sum would be $z_n=1,\ r\mid n$, or a nontrivial $n$-th root. Both possibilities are excluded by $(n,r(r^2-1))=1$. Thus $2,3\nmid Q_n$. At a common prime of $2c-a$ and $Q_n$ outside six, $a/c=2\bmod\ell$ and the trace polynomial has double residue root $1$. Specialization gives $D_n(2)=n$, so $\ell\mid(n,A)$. Conversely every $\ell$ selected in $e_n$ divides both factors. In the actual degree-at-most-two local field normalize $v(\ell)=1$. Then $v(z_n-1)\ge1/2>1/(\ell-1)$ and $z_n\ne1$. Lifting the geometric sum by the binomial theorem gives
$$
 v_\ell Q_n=v(z_n^n-1)-v(z_n-1)=v_\ell n .
$$
Indeed prime-to-$\ell$ powers preserve the depth and each $\ell$-th power adds exactly one. This handles ramified residue places as well. At every other prime of $Q_n$ the cubicity of $A$ in (2) forces $3\mid v_\ell Q_n$. As $-1$ is a rational cube this proves the first identity of (3). The second follows from $[432]=[2]$ and $[A]=1$. In particular one keeps the specific coefficient factors even if their valuations are $1$ or $2\bmod3$; no coprimality of $n$ with $A$ is assumed.

## 2. The same local character at every genuine pole

For $r\mid H$ the two identities (3) can be reduced in $\mathbf F_r^\times/\mathbf F_r^{\times3}$, since all four entries are units there. Monicity and $r\mid c$ give $Q_n=a^f\bmod r$. Also $2c-a=-a\bmod r$. Thus $[e_n]=[a]^f=[4e_n]^f$ in this group. It follows that
$$
 \begin{array}{c|c}
 n\bmod6 & \text{a required cube in }\mathbf F_r^\times,\ \text{at every }r\mid H\\ \hline
 1 & e_n\\
 5 & 2e_n .
 \end{array}                                                          \tag{4}
$$
In the second line $f=2\bmod3$ and $[16]=[2]$. In particular if $(n,A)=1$ then $n=5\bmod6$ requires that $2$ be a cube at all poles. The previous integral-factor theorem tested primes of $A$ and small auxiliary primes from the true trace. Here it is the reduction **at the denominator itself** of both integral factors, with the exact common-prime correction, that gives (4). See [the integral cube factors](../results/R2119-integral-cubes-at-all-retained-original-pole-class-divisors-and-four-cm-fiber-budgets.md).

Fix a pole $q$ with $[2]\ne1$. For $n=p=2\bmod3$ retained, if $p\nmid A$, (4) immediately fails. If $p\mid A$ then $u=1\bmod\mathfrak p$ from its trace $2$. Reduction of its $p$-th root is also one in residue characteristic $p$. Thus $e_p=p$ and (4) gives $[p]=[2]^{-1}\ne1$ at $q$ and $[2p]=1$ at every pole. If $p^2\mid m$ then $e_{p^2}=p^2$ for the same reason, and the first line in (4) contradicts $[p]^2\ne1$ at $q$.

Suppose instead that $p<s$ are two distinct retained coefficients $2\bmod3$. Both divide $A$, and $[p]=[s]=[2]^{-1}$ at $q$. In the residue at $p$ the order of $z_{ps}$ divides $s$ because $u=1$ and the $p$-part of an element order in characteristic $p$ is trivial. This order is at most $p+1$: it divides $p-1$ in the split or ramified case and $p+1$ in the unramified quadratic inert case by conjugate inversion. As $s>p+1$, the root reduces to one, so $e_{ps}$ is either $p$ or $ps$. Neither class is trivial in $\mathbf F_q^\times/\mathbf F_q^{\times3}$. Yet $ps=1\bmod6$ requires $[e_{ps}]=1$, a contradiction. This proves (1).

There is also a common place constraint on every retained plus divisor when the exceptional minus prime survives. For any $a\mid m$ supported on the $1\bmod3$ coefficients, R15 gives $(a,A)=1$. Then $pa=5\bmod6$ and (4) at $q$ forces $e_{pa}=p$, hence $z_{pa}=1\bmod\mathfrak p$ and $z_a=z_{pa}^p=1\bmod\mathfrak p$. This holds at every place of $F$ above that *same* $p$.

## 3. The real unit and the ordinary class

If $v_2J<4$ or $v_3J<3$ we have already proved $m=1$. In the remaining quadratic case let $\mathfrak b=\prod_{q\mid H}(\bar{\mathfrak q}/\mathfrak q)^{-v_qJ/P}$, choosing $\mathfrak q$ to have negative $u$-valuation. Write $b=\operatorname{ord}[\mathfrak b]$ and $m_0=P/b$. The actual ideal identity $(u)=\mathfrak b^P$ shows $b\mid P$ and that any global $n$-th root, $n\mid P$, forces $n\mid m_0$. The norm-one unit construction of the original pole-class theorem gives $u=\eta z_0^{m_0}$ with $\eta$ an ordinary norm-one unit and $z_0\in F^\times$ of norm one. For $n\mid m_0$ the root exists exactly when $\eta$ is an $n$-th power among the ordinary units: an $n$-th root in $F$ of a unit has zero valuation everywhere, and its norm is one since $n$ is odd. In the imaginary case all units have order prime to $P$ and $m=m_0$. In the real quadratic case write $\eta=\zeta\epsilon^t$ with $\epsilon$ a generator of the free part of the norm-one units. Then
$$
                        m=\gcd(m_0,t).
$$
The residue of $t$ modulo $m_0$ is independent of the chosen factorization up to changing the sign of the fundamental generator. Consequently (1) applies to one actual class and one actual global unit exponent simultaneously, even when the class group is trivial in the real case.

This condition may be checked at every true pole and on each selected product. It makes no assertion that a true pole with $2$ noncubic must exist on every curve.