# A linear bound in the primitive logarithmic denominator from one cubic fractional ideal

Let $p>37$, $p\equiv1\bmod3$ be an actual nonsplit-normalizer prime of a non-CM elliptic curve over $\mathbf Q$. Suppose $J=j(E)$ is **not integral**. Write
$$
       n_q=-v_qJ\quad(q\text{ a pole}),\qquad
       pd=\gcd_q n_q,\qquad
       B=\prod_{q\ {\rm pole}} q^{n_q/(pd)},\qquad
       \operatorname{den}J=B^{pd}.
$$
Here $d\ge1$ is integral and $q\equiv\pm1\bmod p$ at every pole by [the Tate argument](R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md), §1. Write $F$ for the cyclic cubic field of conductor $p$, with regulator $R$ and class number $h$. Let $H_\infty=1+\log^+|J|$.

**Theorem.** There is a fractional ideal $\mathfrak a$ of $F$, with valuations above each pole $q$ in some cyclic order
$$
                     0,\quad n_q/(pd),\quad -n_q/(pd)
$$
and no other support, such that for its actual ordinary class order $b$ one has
$$
  H_\infty\ll p R b\log(pd)\log B
             \ll \frac{b}{h}\, p^2(\log p)^2\log(pd)\log B.                    \tag{1}
$$
All constants are absolute and effective. In particular
$$
       \frac{H_\infty}{\log\operatorname{den}J}
                      \ll \frac{b}{h}\frac{p(\log p)^2\log(pd)}{d}.           \tag{2}
$$
There is no dependence of the implied constants on the number of poles, their sizes, the common exponent or the Cartan quadratic field. There is no $\log\log B$ loss. The ideal and an integer $M_p\asymp p^6$ are specified by the cusp orders below, with $b\mid\gcd(h,dM_p)$.

## 1. All finite valuations of the cubic product

Use the three products $U_i$ in [R2069, §1](R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md), with fixed order-three character $\chi$, generator $\zeta$ of its image and $\sigma U_i=U_{i+1}$ for a generator $\sigma$ of $\operatorname{Gal}(F/\mathbf Q)$. The transformation law and all cusp calculations there are independent of integrality. Let $v_i$ be the $q$-orders at the complex cusp in a reduced period frame (here the local series variable at the cusp is unrelated to a rational pole prime). Put
$$
 r_i=v_i-v_{i+1},\quad a_0=p r_1,\quad a_1=-p r_0,\qquad
 M_p=p^2(r_0^2+r_0r_1+r_1^2).
$$
As there $p v_i$ are integers, $\sum v_i=0$ and the nontrivial Fourier coefficients have size $\asymp p^2$, so $M_p$ is an integer of size $\asymp p^6$. The ordered triple $(v_i)$ is the same up to cyclic shift for **every** frame. Indeed any anisotropic norm form in such coordinates is $C((y+u x)^2-\lambda x^2)$ for $\lambda$ a nonsquare. For each fixed $x$, a translation in $y$ and rescaling $y$ by a square root of the ratio of the two nonsquares identify the rows of any two forms up to a common scalar independent of $x$. This scalar just shifts the colors. Thus $M_p$ is independent of the point, since $r_2=-r_0-r_1$. Reversing the character also leaves it unchanged.

Define as in the integral case
$$
  E_i=U_i/U_{i+1},\qquad G_i=\gamma_i/\gamma_{i+1},\qquad
                 W=(E_0/G_0)^{a_0}(E_1/G_1)^{a_1},
$$
using the complex cusp leading coefficients $\gamma_i$ there. Each $G_i$ is an ordinary unit. The $E_i$ are units outside the poles: at primes other than $p$ this follows by integrality of the Siegel functions and their inverses after inverting $p$ over the integral $j$-line. At $p$ the single prime of $F$ has equal valuation on the three conjugates $U_i$.

Each pole $q$ splits completely in $F$ since $q\equiv\pm1\bmod p$. Fix one embedding at $q$. Over the algebraic closure use the Tate curve with parameter of valuation $n_q$ and its basis of a $p$-th root of the parameter and a primitive $p$-th root of unity. Then the three $U_i$ have valuations $n_q v_{i+j}$ for a single shift $j$. Indeed in this frame the Bernoulli powers give exactly these orders by the preceding frame comparison. The leading factors $1-\zeta_p^y$ for $y\ne0$ are $q$-units, and all positive powers in the product give unit factors. This use of the same expansions follows also by evaluating the rational full-level functions on the Tate curve: their expansions at the standard cusp are the Siegel products of R2069, converging for every parameter of positive valuation. The possible quadratic twist acts by scalars $\pm1$, preserving the colors.

The three values of $a_0 r_j+a_1 r_{1+j}$ for $j=0,1,2$ are exactly $0,M_p/p,-M_p/p$. Conjugating the $E_i$ by $\sigma$ advances the index, and the $G_i$ remain units. Thus
$$
                              (W)=\mathfrak a^{dM_p}                  \tag{3}
$$
with precisely the valuations stated. This proves the assertion on $b$. In particular $W$ is never torsion in the nonintegral case.

## 2. The lattice with one finite direction

Consider
$$
         \mathcal G=\{\alpha\in F^\times:(\alpha)=\mathfrak a^i
                                         \text{ for some }i\in\mathbf Z\}.
$$
The possible $i$ are exactly $b\mathbf Z$. The absolute norm of $\alpha$ is one. Map $\alpha$ to its triple of real logarithms of absolute values, in the plane of coordinate sum zero, together with the coordinate $i\log B$. This is a lattice of rank three with kernel $\{\pm1\}$ and covolume $\asymp R b\log B$: one adjoins to the unit lattice any generator of $\mathfrak a^b$ at transverse distance $b\log B$. For the corresponding vector $v(\alpha)$,
$$
                      h(\alpha)\asymp\|v(\alpha)\|,                   \tag{4}
$$
where $h(\alpha)$ here denotes the absolute logarithmic height. In fact the contribution of the finite denominators to $3h(\alpha)$ is exactly $|i|\log B$ and the archimedean contribution is half the sum of the absolute real log coordinates.

Take independent vectors $v_i'=v(\alpha_i)$ at the three successive Euclidean minima. Their lengths have an absolute positive lower bound by (4) and the bounded-degree height gap. By Minkowski's second theorem their length product is $\ll R b\log B$, and the index $I$ of their span is bounded absolutely by the same theorem and Hadamard's inequality. Write
$$
                     W^I=\pm\prod_{i=1}^3\alpha_i^{m_i}.
$$
Cramer's rule and the product bound give
$$
             |m_i|\max(1,h(\alpha_i))\ll\|v(W)\|.
$$
For at least one term with $m_i\ne0$ the finite coordinate is nonzero by (3), so its height is $\gg b\log B$. Order the terms so this one is last and omit zero coefficients.

## 3. Removing the extra logarithm of the denominator

Assume $H_\infty\ge C p\log p$ for a sufficiently large absolute constant. The remaining range satisfies (1) already. Let $L$ be minus the logarithm of the absolute complex cusp parameter, so that $L=H_\infty+O(1)$. The leading powers at this cusp cancel in $W$ by $a_0 r_0+a_1 r_1=0$. R2069 (3) therefore gives
$$
  0<\big|\log|W|\big|\ll p^6 e^{-L/p},\qquad
                      \max_{\tau:F\hookrightarrow\mathbf R}|\log|\tau W||\ll p^5(L+\log p).
$$
For the latter estimate the three real log coordinates have this upper bound by their cusp orders and leading coefficients. The finite coordinate is $d M_p\log B\ll d p^6\log B$. Adding the two bounds gives
$$
                  \|v(W)\|\ll p^5(L+\log p)+d p^6\log B.             \tag{5}
$$
The strict inequality uses reality and (3).

Apply [Matveev's refined parameter, as in Bugeaud, Theorem 1.1 (1.4)](https://arxiv.org/pdf/2209.00275#page=2) to $2I\log|W|=\sum m_i\log(\alpha_i^2)$ at the chosen real place. The field degree and number of terms are at most three. The modified height product is $\ll R b\log B$. With the term specified in §2 last, the parameter in the logarithmic factor is
$$
         \ll 3+\frac{\|v(W)\|}{b\log B}
         \ll p^6\left(1+d+\frac{L}{b\log B}\right).
$$

Comparison of the lower bound for the logarithmic form with the cusp error gives, on writing $x=L/(b\log B)$,
$$
                x\ll p R\big(\log(pd)+\log(2+x)\big).
$$
The cyclic cubic class number formula gives $Rh\ll p(\log p)^2$ as in R2069. It follows that $x\ll pR\log(pd)$: divide by $pR$, absorb $\log(2+pR)\ll\log p$, and use $y\ll A+\log(2+y)\Rightarrow y\ll A$ for $A\ge1$. This proves (1) and (2).

For example, if $|J|\ge\operatorname{den}J$ then $d\ll p(\log p)^2\log(pd)$ by (2), hence $d\ll p(\log p)^3$. More generally as $p$ grows, $d/(p(\log p)^3)\to\infty$ forces $H_\infty=o(h(J))$ by (2), now with $h(J)$ the full rational height. The common exponent can be arbitrarily large in the estimate itself.
