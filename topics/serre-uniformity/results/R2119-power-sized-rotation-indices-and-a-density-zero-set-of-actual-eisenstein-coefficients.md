# Power-sized rotation indices and a density-zero set of actual Eisenstein coefficient primes

Let $M=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_M$ and $p>37$ inert in $M$. Put $n=p+1$ and $\mathcal P=(\mathcal O/p)^\times/\mathbf F_p^\times$. Take the coefficient orbits of [the primitive mean](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md), including its §5 exact-order suborbits. Their parameter has the form $\psi\Theta^j$, $j$ modulo $n/a$, with at most one forbidden residue modulo each of a set of distinct prime divisors of $n/a$. Here $\Theta$ is a character of $\mathcal P$ with kernel of size $a$. The primitive members on the chosen coefficient orbit have the same sign and common rational conductor $C^2p^2$, including when the original target has bad reduction at $p$. The character $\psi$ incorporates every actual cancellation. We use the two CM embeddings separately whenever they give different coefficient orbits.

**Theorem 1.** Fix $0<\delta<1/4$, $\eta>0$ with $2\delta+\eta<1$, and $\epsilon>0$. In each interval $[P,2P)$ there is one effective set $\mathcal E_\delta(P)$ of at most $O_{\delta,\eta,\epsilon}(P^{4\delta+\epsilon})$ primes, such that for every other inert $p$ in the interval and all the orbits just described satisfying
$$
                    a\le18p^\delta,\qquad C\le p^{1-2\delta-\eta},       \tag{1}
$$
the positive-sign orbit has a nonzero central value, and the negative-sign orbit has a nonzero central derivative. The Mordell–Weil multiplicity in the specified CM type is respectively zero and one per character. The exceptional set uses only Eisenstein integers and $P$ (and a fixed choice of margin below). It serves simultaneously for all original curves, fixed characters, signs, true conductors and kernel sizes in (1).

For the geometric consequence, an *actual positive-sign family* below means one of these two inputs.

* Use the six-point trace on the half ring class field for the original marked curve or the odd component of the three-point trace transported to the full ring class field, under the hypotheses and with the actual quadratic comparison of [the full ring class theorem](R2119-the-other-half-of-the-eisenstein-ring-class-field-and-cancellation-of-the-positive-quartic-conductor.md). Here $C^2=N_A/p^{v_pN_A}$ for the actual curve $A$ in this family.
* Use either faithful cubic orientation and either of its positive-sign parities in [the faithful cubic theorem](R2119-faithful-cubic-orientations-at-every-actual-eisenstein-prime-including-a-bad-coefficient.md). The original elliptic curve $E/\mathbf Q$ is non-CM, has $\Delta=-3s^2$, and every pole of $J=j(E)$ outside $2,3$ has order divisible by three. The actual prime has rotation field $K_p=M$. Write $z=c_6/(72s)$, $U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q$, $U'=U/p^{\mathbf1_{p\mid U}}$. The two original orientations have coprime supports $U_+U_-=U'$ and $C\asymp U_\pm$ on the respective orientation, with absolute constants. The sign and the transport at $2,3$ are those of that theorem.

**Theorem 2.** Fix $0<\epsilon_0<1$. Among primes $p$ for which there exists some original $E/\mathbf Q$ and an actual positive-sign family with
$$
                              C\le p^{1-\epsilon_0},                    \tag{2}
$$
the count up to $x$ is $o_{\epsilon_0}(\pi(x))$. One may vary $E$, $J$, the conductors and the choice of actual positive-sign family simultaneously. There is no integrality, archimedean height, auxiliary nonvanishing, or bound on $\omega(p+1)$ beyond the hypotheses of the selected original comparison. The same zero relative density holds inside the inert primes.

More precisely, for a fixed $k$, if at most $k$ full prime-power parts of $p+1$ can be retained together with those at $2,3$ so that the product of the omitted parts is $\le p^\delta$, the count on $[P,2P)$ of such original primes under (2) is $O_{\delta,\epsilon_0,\epsilon,k}(P^{4\delta+\epsilon})$ for each $0<\delta<\min(1/4,\epsilon_0/2)$. The analytic constant is effective. For this bounded-length geometric deduction one first passes the uniform short-sum threshold for the selected $k$.

On faithful original inputs where each of the two orientations has some positive-sign parity, it follows that outside a set of primes of relative density zero, every such input satisfies $U'>p^{2-\epsilon_0}$ for sufficiently large $p$. In particular the primes supporting any such input with $\omega(U')\le1$ themselves have relative density zero. Both orientations pass when $z\in9\mathbf Z_3$. These assertions allow an unrestricted contact prime and a coefficient $p$ which is itself a positive contact.

## 1. A uniform weighted exception

Constants in this section are independent of the original curve. Choose $\xi>0$ sufficiently small in terms of the fixed exponents, for instance with $8\xi<\min(\epsilon,1-4\delta,\eta)$. Put $A=18(2P)^\delta$, $R_*=(2P)^{\delta+\xi}$. Use dyadic $R=2^i\ge1$ up to $R_*$, and put $H_R=\lceil 4A P^\xi R\rceil$. For a nonzero $\alpha\in\mathcal O$ with $\alpha/\bar\alpha\notin\mu_6$ define the positive integer
$$
                         I_h(\alpha)=|N_{M/\mathbf Q}(\alpha^h-\bar\alpha^h)|
                                   \qquad(h\ge1).
$$
It has $\log I_h(\alpha)\ll h\log(2R)$ when $R\le|\alpha|<2R$. Omitting the central directions here is essential since their analogous difference can vanish. Define the nonnegative cost
$$
 W_p=\sum_R{1\over R}\!
      \sum_{\substack{\alpha\in\mathcal O,\ R\le|\alpha|<2R\\
                               \alpha/\bar\alpha\notin\mu_6}}
      \ \sum_{\substack{h\le H_R\\p\mid I_h(\alpha)}}\min(1,A/h).      \tag{3}
$$
For a fixed $\alpha$ and $h$, at most $\log I_h(\alpha)/\log P$ distinct primes in our interval can divide this nonzero integer. There are $O(R^2)$ elements in the annulus. Using $\sum_{h\le H_R}h\min(1,A/h)\ll A H_R$, we obtain
$$
 \sum_{P\le p<2P} W_p
    \ll \sum_R R A H_R {\log(2R)\over\log P}
    \ll A^2 P^\xi R_*^2
    \ll P^{4\delta+3\xi}.                                               \tag{4}
$$
All prime sums in (4) are over rational primes. Take $\mathcal E_\delta(P)=\{p:W_p>P^{-\xi}\}$ within the interval (adjoining bounded small intervals if necessary). Markov gives $O(P^{4\delta+4\xi})$. Formula (3) specifies the set by rational integer divisibility independent of the elliptic curves. The exponent four uses the weight $A/h$ for the higher orders; a union bound discarding that weight gives only exponent six.

For each line $L\in\mathcal P$ choose a shortest nonzero $\alpha_L$ in its inverse-image Eisenstein lattice, of length $\lambda$. It is primitive in $\mathcal O$ and has nonzero reduction since $\lambda\ll\sqrt p<p$. Let $m_p$ be the order of its projective residue and $d$ its order under $\Theta$. The cyclic quotient gives $d=m_p/\gcd(m_p,a)\ge m_p/A$. The map $\alpha\mapsto\alpha/\bar\alpha$ identifies the projective group with the norm-one residues. Thus $p\mid I_{m_p}(\alpha_L)$. Distinct lines correspond to different chosen vectors. The normalized primitive weight $w(L)$ is zero or has absolute value $1/\varphi(d)$ by (5) of the primitive mean, so that, writing $y=1+\log\log(3P)$,
$$
                |w(L)|\ll y\min(1,A/m_p),\qquad \sum_L|w(L)|\le a\,2^{\omega(n)}.
$$
Consider first a noncentral line in a short annulus $R\le\lambda<2R$, $R\le R_*$. When $m_p\le H_R$ its contribution $|w(L)|/\lambda$ is bounded by a constant times $y$ times its term of (3) at $h=m_p$. When $m_p>H_R$, we have $d>4P^\xi R$. All $O(R^2)$ lines in this annulus together contribute $O(yP^{-\xi})$ in that case. For the remaining lengths use $\sum_L|w(L)|/R_*\le A\,2^{\omega(n)}/R_*\ll_\xi P^{-\xi/2}$, since $2^{\omega(n)}\ll_\xi n^{\xi/2}$. For $p\notin\mathcal E_\delta(P)$ we conclude
$$
 \sum_{\text{noncentral }L}{|w(L)|\over\lambda_L}
      \ll_\xi yP^{-\xi}\log(2P)+P^{-\xi/2}.                          \tag{5}
$$
Any deletion of lines whose shortest vector meets the actual conductor preserves this upper bound. There is no assumption that a noncentral vector in a large quotient kernel has nontrivial weight order.

## 2. Central values and derivatives

We recall the estimates used to turn (5) into a statement on whole coefficient orbits. With $u=2\pi/(Cp)$, $m=\operatorname{rad}(pC^2)$, $D_0=1+\log\log(3C^2)$, use the central weight $2e^{-uN\mathfrak a}$ or $2E_1(uN\mathfrak a)$ for the negative-sign derivative. On the rational shortest direction the algebraic coefficient at $(h)$ is $h\chi_{-3}(h)$ for $h>0$ prime to $m$. Unit associates are counted once. The trace-zero directions times units have a factor over three and their shortest row is deleted. Thus the main terms are $2L_m(1)$ and
$$
             2L_m(1)(-\gamma_{\rm E}-\log u)+4L'_m(1),\qquad
       L_m(s)=L(s,\chi_{-3})\prod_{\ell\mid m}(1-\chi_{-3}(\ell)\ell^{-s}).
$$
They are respectively $\gg1/D_0$ and $\gg\log p/D_0$ in (1). The Möbius smoothing errors here have size $O(2^{\omega(m)}\sqrt u)$ for the value or the derivative, up to an absolute logarithm harmless in (1). The extra conductor prime $p$ contributes only one Euler factor. For a noncentral shortest row of length $\lambda$ the sum over its rational multiples is bounded by $O(M_1/\lambda)$ for the value and $O(M_1\log(2Cp)/\lambda)$ for the derivative, where $M_1=\prod_{\ell\mid m}(1+1/\ell)\ll D_0$. These estimates use cancellation of $\chi_{-3}$ along the actual rational multiples. The remainder from the other parallel rows is $O(1/(p\sqrt u))$ in either smoothed formula, per unit of $|w(L)|$. They are the central and planar estimates of [the primitive mean, §§1–3](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md) and its cited derivative formula, with their parameters unchanged.

Use (5) for the shortest rows. The total planar error in (1) is
$$
                  O\big(a\,2^{\omega(n)}\sqrt{C/p}\big)
                                      =O_\eta(P^{-\eta/2+o(1)}).        \tag{6}
$$
For the central smoothing, $m\le pC^2\le p^3$ and $\sqrt u\ll p^{-1/2}$. The right sides, including the noncentral derivative logarithm, are little-oh of their respective positive main terms. The normalized average is therefore nonzero on each chosen coefficient orbit. This uses its sign and the conductor of the genuine product character; no functional equation at a deleted imprimitive label is required. Some member has nonzero central value or first derivative as claimed. The coefficient-orbit CM rank and multiplicity implications are precisely the Gross–Zagier–Kolyvagin–Logachev conclusions in the primitive mean and its derivative counterpart. This proves Theorem 1.

## 3. How a typical coefficient prime forces a genuine component

Suppose $m_0=n/6,n/3$ in the two marked ring class cases or $m_0=n,n/2$ for the faithful odd or even test. Select at most $k$ full primary parts, allowing in addition those at $2,3$ whenever present, and assume all omitted factors have product $\le p^\delta$. We may select them first in $n$ and then take their entire parts in $m_0$. The geometric input is the nonvanishing bounded-length projector of [the primitive mean, §5](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md), based on [short sums of original neighbors](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md). Impose the order-$\ell$ difference in the relevant traced quotient for each selected primary part (using a lift after the trace), with the specified three-term CM projector in the faithful case. The number of original summands after expansion is bounded in terms of $k$ alone. For $p$ sufficiently large in terms of $k$ a genuine marked component occurs whose exact order $v$ includes all those selected parts. Its cofactor $g=m_0/v$ hence divides the omitted product and is prime to six. All members of its orbit in the chosen CM embedding occur, with an occurring embedding taken in an unweighted projection. This conclusion imposes no primary differences for the unselected primes.

Writing the primitive exponents on this component after extracting $g$ gives a progression with $a\le18g$. Its sign, the retained cubic choice and its conductor away from $p$ agree with the prescribed family. At the coefficient prime the order $\gg p/g$ (up to the fixed index-three inertia or tame twist in the stated cases) exceeds six for large $p$; hence the character at $p$ retains conductor exponent one. In (2) choose $\eta=\epsilon_0-2\delta>0$. Outside $\mathcal E_\delta(P)$ Theorem 1 makes this positive-sign component zero, contradicting the marked component just obtained. This gives the dyadic bound in Theorem 2 under the stated $k$-part condition.

To remove that condition in density, take an integer $k\ge4$, $Y=(3P)^{1/k}$ and
$$
                             S_Y(n)=\prod_{\ell\le Y}\ell^{v_\ell(n)} .
$$
The product is over rational primes. At most $k$ distinct bases exceeding $Y$ can divide $p+1\le3P$. Select them and also select $2,3$ when present. Every omitted part then divides $S_Y(p+1)$. For $P$ sufficiently large in terms of $k$,
$$
          \sum_{\substack{P\le p<2P\\p\ {\rm prime}}}\log S_Y(p+1)
                         \ll P/k+o_k(P),                               \tag{7}
$$
with an absolute implied constant before $P/k$. Indeed for $\ell^j\le\sqrt P$ the Brun–Titchmarsh inequality on $[P,2P)$ gives $O(P/(\varphi(\ell^j)\log P))$ primes congruent to $-1\bmod\ell^j$. The sum of $\log\ell/\varphi(\ell^j)$ for $\ell\le Y$, $j\ge1$ is $O(\log(2Y))$, by Chebyshev's estimate for $j=1$ and convergence for $j\ge2$. For $\sqrt P<\ell^j\le3P$ use at most $\sqrt P+1$ integers in the residue class. Each fixed $\ell$ contributes at most $O(\log P)$ in the sum of the $j$-weights $\log\ell$, so this range contributes $O(Y\sqrt P\log P)=o_k(P)$. The interval version of Brun–Titchmarsh used here is [Montgomery–Vaughan, Theorem 2 (1.10), p. 121](https://doi.org/10.1112/S0025579300004708). The [author's published PDF, printed p. 121](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3) gives the interval estimate with denominator $\varphi(k)\log(y/k)$ for $y>k$.

By (7) at most $(O(1/(k\delta))+o_{k,\delta}(1))P/\log P$ primes in the interval have $S_Y(p+1)>p^\delta$. The remaining actual primes were bounded in the preceding paragraph, using at most $k+2$ primary differences. Choose the margin in Theorem 1 so $4\delta+\epsilon<1$. First let $P$ tend to infinity for fixed $k$, which pays its geometric threshold, and only then let $k$ tend to infinity. This gives $o_{\epsilon_0}(P/\log P)$ including the union over every original curve and every passing family. Dyadic summation and the prime number theorem give the asserted count up to $x$; the inert primes have positive density. On a pair of passing faithful sides apply (2) with $\epsilon_0/3$ and $C\asymp U_\pm$ to obtain the product bound with exponent $2-\epsilon_0$. When $\omega(U')\le1$, one side has $U_\pm=1$, so (2) applies on that side for all sufficiently large $p$.

The power saving in Theorem 1 concerns explicit analytic exceptions, and also actual exceptions when the bounded selection condition is given. Without that condition, the last passage gives density zero and allows an infinite exceptional set. No uniform growth rate for the fixed-length geometric thresholds, or nonvanishing of a full primitive projector of unbounded length, has been used.