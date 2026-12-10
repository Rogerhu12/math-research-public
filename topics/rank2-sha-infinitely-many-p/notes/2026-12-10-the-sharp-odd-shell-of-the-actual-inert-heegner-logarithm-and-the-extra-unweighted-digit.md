# The sharp odd shell of the actual inert Heegner logarithm and the extra unweighted digit

**Proved.** Use the inert [signed CM trace formula](2026-12-10-an-exact-global-pole-lattice-for-the-signed-cm-traces-of-every-depth-and-the-horizontal-constant-term.md), including its notation $A=\Phi_0,B=\Phi_1,D=AB/u,W=B'A-BA'$ in the strict Honda coordinate $u$. Write $Z=c B/A$ with $c$ a unit. The actual elliptic logarithm on the marked disk, with the full old projection for $C:y^2=x^3+225$, is
$$
     G=\sum H_n Z^n,\quad H_1=0,\quad \operatorname{ord}G=7,\quad
            g=[u^{p+2}]G=c^{p+2} H_{p+2}.
$$
Here the last equality follows from $Z=cu+O(u^{p+2})$ and the absent linear term. Retain $e=p+1$, $e_s=ep^{s-1}$, $S_h=\sum_{s\le h}e_s$. The marked CM orbits $Y_s$ are in the one fixed target disk. For any tame-invariant integral weight $R\in O[[u^e]]$ put
$$
      E_h(R)=\sum_{s=1}^h(-1)^s\sum_{y\in Y_s}
                          R(u(y))G(y)/u(y).
$$
No constant term at the center is needed here. Let $\sigma$ be arithmetic Frobenius on the completed unramified base.

For all $j\ge1$ one has
$$
 \begin{aligned}
 E_{2j}(R)&\in p^{j+1}O,\\
 E_{2j-1}(R)&\equiv
       (-1)^j p^j\,\sigma^{2j-2}(g)\,[u^{d_j}]\,R W
                                             \pmod{p^{j+1}},\\
 d_j&=2(1+p+\cdots+p^{2j-3}),\qquad d_1=0 .                       \tag{1}
 \end{aligned}
$$

In particular at **every even conductor depth** $2j$ the single, unsigned sum
$$
 \sum_{y\in Y_{2j}} u(y)^{d_j-1}G(y)
             \equiv (-1)^{j+1}p^j\sigma^{2j-2}(g)\pmod{p^{j+1}}     \tag{2}
$$
has valuation $j$ exactly in the original unit case. Indeed subtract the two rows of (1) using $R=u^{d_j}$ and $W(0)=1$. On the other hand
$$
                   E_{2j-1}(1)\in p^{j+1}O\quad (j\ge2).            \tag{3}
$$
Thus the unchanged inverse-uniformizer weight has an extra digit, and using only that weight in (2) for $j\ge2$ would always miss the unit. For $j=1$ the second-layer sum in (2) equals the first-layer sum modulo $p^2$.

## Outer residue through the first possible digit

The residue calculation in the signed trace formula still applies on each compact subdisk: the elliptic logarithm converges there, without a uniform integrality requirement as the radius increases. Hence $E_h(R)$ is the constant coefficient on the annulus just outside $Y_h$ of
$$
                         G\, R W/(u D) .
$$
Consider a term of $G$ in degree $n\ge7$. Its coefficient has valuation at least $-b$, $b=\lfloor\log_{p^2}(n/7)\rfloor$ by the [supersingular logarithm bound](2026-12-10-the-full-wild-trace-zero-lattice-and-the-native-inert-heegner-coefficient-at-conductor-p-squared.md). Its contribution thus has valuation at least
$$
                h-b+\left\lceil\frac{n-1-S_h}{e_{h+1}}\right\rceil, \tag{4}
$$
by the outer-radius estimate, using the order $n-1$ rather than a pole.

In particular (4) tends to infinity with $n$. The ceiling is always nonnegative. If $h=2j$ and $b\le j-1$ this suffices; for $b=j+a$, $a\ge0$, the ceiling is at least $a+1$ since $7p^{2j+2a}-1>S_{2j}+a e_{2j+1}$. The latter follows from $S_h<2p^h$, $e_{h+1}<2p^{h+1}$ for large $p$, directly for $a=0$ and by geometric growth thereafter. For $h=2j-1$ and $b\ge j$ use $7p^{2j+2a}-1>S_{2j-1}+(a+1)e_{2j}$ instead, giving valuation at least $j+1$. Thus for odd $h$ only $b=j-1$, $n\le S_h+1$ can contribute modulo $p^{j+1}$.

We need the following coefficient identity on that annulus for $h=2j-1$ and any integral series $V$:
$$
                  \operatorname{CT}_{\rm ann}(V/D)
                  \equiv (-p)^h [u^{S_h}]V \pmod{p^{h+1}} .         \tag{5}
$$
Indeed $D$ has leading vertex term $(-p)^{-h}u^{S_h}$, from the consecutive positions of the $2j$ singles for $A$ and $2j-1$ singles for $B$ in the [Honda expansion](2026-12-09-the-full-horizontal-reduction-and-its-characteristic-zero-determinants-for-the-first-robert-residue.md). The difference between the true vertex coefficient and this one has strictly larger valuation, which is enough.

Put $D=(-p)^{-h}u^{S_h}(1+J)$ and expand the inverse geometrically. Each term of $J$ has positive Gauss valuation at a radius with $r=v(u)$ just above $1/e_{h+1}$. A negative power in $J$ has coefficient divisible by $p$, thus has Gauss valuation at least $1-S_hr$. Any product involving one such term, after the exterior shift $u^{-S_h}$, still has positive Gauss valuation since $2S_hr<1$. For products without negative powers only degrees through $S_h$ in $J$ matter. All their coefficients are divisible by $p$. To see this, a Honda product with $2a$ and $2b+1$ singles in $A$ and $B$ has valuation $-a-b$. In degrees of $D$ at most $2S_h$, necessarily $a\le j$ and $b\le j-1$, since the next minimum degrees exceed $2S_h$. Equality $a+b=h$ requires both maxima. Changing any position from the consecutive minimum increases the last position of the affected list by at least two. This costs at least $p^{h-1}(p^2-1)>S_h$ in degree. Thus only the specified product survives. This proves (5).

## The genuine logarithm at the retained exponents

Write $t=t(u)$ for the integral elliptic parameter over the unramified base, choosing the parameter on $C$ itself defined over $\mathbf Z_p$. One has
$$
             pG(u)+(\sigma^2 G)(u^{p^2})\in pO[[u]].               \tag{6}
$$
Indeed $[-p]$ reduces to the square of Frobenius on $C$ by the trace-zero Frobenius polynomial. Thus $[-p]t(u)\equiv(\sigma^2t)(u^{p^2})\bmod p$. Applying the formal logarithm preserves this congruence: for a perturbation $pH$ the term of binomial order $k\ge1$ is divisible by $p^k/k$ since $i l_i$ is integral for logarithm coefficients $l_i$. This gives (6).

For $h=2j-1$, $P=p^{2j-2}$, iterating (6) gives
$$
          p^{j-1}G\equiv(-1)^{j-1}(\sigma^{2j-2}G)(u^P)
                                 \pmod{p,\ u^{S_h+2}},
$$
where both truncations are integral by (2) of the supersingular logarithm bound. Now $(S_h+1)/P=p+2+d_j/P< p+3$. The series $R W$ has degrees divisible by $e$: $A,B/u$ are in $F[[u^e]]$, so the same invariance holds for $W$. In extracting degree $S_h+1$ of the product with the right side, only original exponents $1\bmod e$ can enter since $P\equiv1\bmod e$. The exponent one is absent. This leaves just $p+2$, with remainder $d_j$. Apply (5) to the truncated $p^{j-1}G R W/u$ and divide by $p^{j-1}$. The discarded terms are harmless by (4). This gives (1) with the sign $(-1)^{h+j-1}=(-1)^j$.

Finally the exponents in each of $A$ and $B$ are sums of *distinct* powers of $p$. Each is zero or one modulo $p$. A nonzero coefficient in $W=B'A-BA'$ thus has degree congruent to $-1,0$ or $1\bmod p$. Since $d_j\equiv2\bmod p$ for $j\ge2$, its coefficient in $W$ vanishes even before reduction. This proves (3).

In the normalization of the [unweighted logarithm](2026-12-10-unweighted-frobenius-traces-of-the-actual-neighbors-and-linear-length-polynomials-for-every-local-digit.md), $u$ is a tame eigenparameter up to a tangent unit. Its first-orbit ratio to any other such parameter is invariant and a unit. Thus for $j\ge2$ the sum from $s=2$ through $2j-1$ with signs $(-1)^s$ and weight $G/u$, divided by $e$, gives the first-orbit logarithm average modulo $p^{j+1}$ in this normalization. For $j=1$ use $s=2$ alone. In particular these values recover the actual local index truncated at $j+1$. Formula (2) tests its first digit at arbitrarily deep conductors individually. None of these repetitions is an assertion of nonvanishing as the study prime varies.
