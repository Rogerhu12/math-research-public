# A zero-initial auxiliary trace tower with four native digits and simple-pole extrapolation of every original jet

Take the original $G$ on $E:y^2=x^3+225$, $t=-x/y$, and fix an auxiliary prime generator $\lambda\equiv1\bmod90$ as in the [fixed-tower jet construction](2026-12-13-the-complete-native-jets-on-each-connected-layer-from-one-fixed-auxiliary-prime-tower-with-no-original-poles.md). Write $I_\lambda h(X)=\sum_{[\lambda]Y=X}h(Y)$. The actual functions
$$
 H_{k,r}(X)=G(X)\left[1-\frac1{2^r}
                \left(1+\frac{t([\lambda^k]X)}{t(X)}\right)^r\right]
$$
obey the characteristic-zero distribution
$$
       I_\lambda H_{k,r}=\lambda H_{k-1,r}\quad(k\ge1),\qquad
                 H_{0,r}=0,\qquad 1\le r\le4 .                        \tag{1}
$$
They have poles only on $E[2\lambda^k]$, of order at most $r$. At every sufficiently large marked ordinary prime where $\lambda^k\equiv-1\bmod\pi^b$, their integral Amice transforms differ from the original by a multiple of $((1+u)^{p^b}-1)^r$. Thus (1) includes the entire native finite wild tables through polynomial weight three and the comparison modulo $p^{4b}$ for all integral weights. For any fixed higher jet order one can stay within the single simple-pole tower $H_{k,1}$ by integral extrapolation at the study prime.

## Low pole orders and the trace

Put $A_j=G/t^j$ for $0\le j\le4$. The zero of $G$ at $O$ has order six. The [old distribution and six-unit symmetry](2026-12-13-a-transcendental-mixed-mellin-derivative-at-the-unmodified-ordinary-source-and-the-exact-simple-zero-of-its-radial-logarithmic-limit.md) give $G(U)=G(-U)=0$ at $U=(0,15)$. Its vanishing order at each is at least three, since the cube roots of unity fix each point and act faithfully on its local parameter. The only zeros of $t$ are $O,\pm U$, and they are simple. Consequently $A_1,A_2,A_3$ have only simple poles at the original ninety-division points. For $A_4$ there can also be simple poles at $\pm U$. All these points are fixed by $[\lambda]$. Hence $I_\lambda A_j-\lambda A_j$ has zero principal part at every point. The factor $\lambda$ is the inverse-branch residue scaling in the original invariant parameter. This difference is constant. Under the six units $A_j$ has weight $-j$, forcing the constant to vanish for $1\le j\le4$. For $A_0=G$ the original zeta distribution gives $I_\lambda G=\lambda G$ exactly. Since $t([\lambda^k]Y)=t([\lambda^{k-1}]X)$ on the fiber over $X$, the binomial expansion proves (1).

At all fixed old poles $t([\lambda^k]X)/t(X)=1$, so they cancel. The zeros of $t$ introduce no poles in this ratio since $\lambda^k$ fixes them. This proves the pole assertions. For the local congruence, $A_r$ is regular at $O$ with integral germ for large $p$. The difference from $G$ is $-2^{-r}A_r(t([\lambda^k]X)+t(X))^r$. The formal difference-of-arguments proof in the linked construction gives the integral divisibility and the assertions about finite and integral weights. Translation by $p^b$ preserves every multiplicative character of conductor dividing $p^b$ on unit support.

## Arbitrary jets in the simple-pole part

Fix $m\ge0$, write $n=\lambda^k\equiv-1\bmod\pi^b$, and put $n_i=n^{2i+1}$ for $0\le i\le m$. The globally algebraic coefficients
$$
       c_i=\prod_{j\ne i}\frac{-1-n_j}{n_i-n_j}
$$
are integral at the marked place for $p>2m+1$. Indeed each numerator has valuation $v_\pi(n+1)$, and each denominator has this same valuation, by factoring the odd and even powers at $-1$; the nonzero factors $2j+1$ and $2(i-j)$ are units. All nodes are distinct in characteristic zero. The single rational function
$$
                          \sum_{i=0}^m c_i H_{(2i+1)k,1}                \tag{2}
$$
has only simple poles on the same fixed auxiliary tower, is integral at the study prime, and agrees with $G$ through derivative order $m$ at every point of $E[\pi^b]$.

Indeed $H_{(2i+1)k,1}=(G-A_1\,t([n_i]X))/2$. At a fixed point $T$ of the study layer all $[n_i]T=-T$. The invariant $j$th derivative at $T$ is therefore a polynomial in $n_i$ of degree at most $j$, with coefficients independent of $i$, by Leibniz applied to $A_1$ and the pulled-back $t$. These functions are regular at $T$, including at $O$. Evaluation of this polynomial at $-1$ gives the derivative of $(G-A_1 t([-1]X))/2=G$. The coefficients $c_i$ are exactly interpolation at $-1$. This proves (2). The same argument with the unit-supported finite Mellin test gives exact equality through polynomial weight $m$ on every character of conductor dividing $p^b$. Equivalently, the integral Amice difference has zeros of multiplicity at least $m+1$ at every $p^b$th root of unity minus one, so division by the monic distinguished polynomial $((1+u)^{p^b}-1)^{m+1}$ in the complete unramified coefficient ring has zero remainder.

Every summand in (2) is killed by $I_\lambda^{(2i+1)k}$ by (1). As a result (2) is killed by $I_\lambda^{(2m+1)k}$ while realizing the complete jets. It is the auxiliary traces that vanish; their genuine study-prime specializations in (2) retain the unknown original central reading.
