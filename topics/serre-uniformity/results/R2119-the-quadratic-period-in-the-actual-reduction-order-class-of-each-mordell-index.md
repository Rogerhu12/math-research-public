# The quadratic residue period in the actual reduction-order class of each Mordell index

Keep the four curves $M_d:y^2=x^3+(3d)^3$, their specified rational generators $G=G_d$, and $B_m^2=\operatorname{den}x([m]G)$ from [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md). The complete integral-multiple table is already proved in [R1605](R1605-original-all-integral-indices-and-fixed-divisor-finiteness-for-bare-Mordell-powers.md): for $d=19$ the positive indices with $B_m=1$ are $1,2$, and for $d=43,67,163$ the only such index is $1$. We use that established result without repeating its proof.

Write $D_m=B_{|m|}(B_{|m|}/d)$ for signed indices prime to six, $t=\operatorname{ord}(\bar G)$ at the actual coefficient prime $p>37$, and let $r$ be an original prime index in [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md). In particular $p\nmid 6d,\ D_r=1\bmod p$. For any $t\ge3$ and $s\notin\{\pm1\}$ prime to six with $s=\pm r\bmod t$, put

$$
              E=\frac{p-1}{\gcd\!\left(p-1,(r^2-s^2)/t\right)} .

$$
Then $p\mid D_s^{12E}-1$, with a nonzero integer on the right, and

$$
                     \log p\ \le\ 12E\log B_{|s|}+\log2
                             \ \le\ C_d E s^2.                              \tag{1}

$$
No divisor of $r-s$ other than the reduction order has to be given in advance. In particular (1) tests congruences $r^2=s^2$ in which different prime factors of $p-1$ can receive opposite signs.

## 1. A single quadratic exponent

At any $p\nmid6d$ with $t\ge3$, use the division values $F_i(G)$ in [Silverman's Theorem 8(a)](https://arxiv.org/pdf/math/0404412#page=6). Thus $F_{m+ht}=a^{hm}b^{h^2}F_m$ for units $a,b$. Comparing the two translations from 1 to $2t+1$, using $F_1=1$, gives $b^2=a^t$, as also recorded in [R1553 §2](R1553-original-adjacent-denominator-ratio-and-two-CM-projective-Frobenius-readouts.md). Hence for $r=m+ht$ with $p\nmid F_m$,

$$
                         (F_r/F_m)^2=a^{(r^2-m^2)/t}.

$$
Take $m=\pm s$ to match $r\bmod t$. Both values are units by finite nonzero reduction of $[r]G$, and all our indices are odd. In the signed denominator normalization $D_m=(-1)^{(m-1)/2}F_m/C_m$, write $W=(3d)^6 2^4 3^3$. Then $C_m^{12}=W^{m^2-1}$. Raising the last identity to the sixth power gives the exact equality

$$
                  (D_r/D_{s})^{12}=
                    (a^6/W^t)^{(r^2-s^2)/t}\quad\bmod p .                  \tag{3}

$$
The formula applies whenever the two multiples of the generator have finite nonzero reduction and agree up to sign. At an actual index $D_r=1$. The order of the right side divides $E$; the already established integral-multiple table in R1605 gives $|D_s|>1$ for every allowed $s\ne\pm1$. This proves (1), including $r^2=s^2$ with the displayed gcd convention.

## 2. All actual indices in the established height window

In the effective window of the [two-fibre descent](R2119-exact-descent-through-the-bounded-eisenstein-neighbour-and-the-combined-order-divisor.md) and its rough-divisor refinement, take $W_0=\exp(C_d(1+(r/p)^2))$, with $\log p>C'_d W_0^4$, and the actual signed $s$ supplied there. The published reconstruction gives $s=-1\pm6n_0$, $n_0>1$, $|s|\ll W_0$, and $6n_0V_s t\mid r-s$ in the remaining doubly inert-index branch. In particular $s\ne\pm1$. For every such pair,

$$
 \frac{p-1}{\gcd(p-1,(r^2-s^2)/t)}
       \ \gg_d\ \frac{\log p}{W_0^2}.                                       \tag{4}

$$
This statement applies without assuming that $r-s$ or $r+s$ has few factors. The entire integer $6n_0V_s(r+s)$ divides the quadratic exponent, so it can replace that exponent on the left of (4), giving the same lower bound for this larger complementary divisor. For $p\equiv5\bmod6$, $t\mid p+1$, whence $\gcd(t,p-1)\le2$; replacing $(r^2-s^2)/t$ by $r^2-s^2$ itself costs at most a factor two. Thus for example along **all** actual $r\le Dp$ in this branch with supersingular $M_d\bmod p$,

$$
                   \frac{p-1}{\gcd(p-1,r^2-s^2)}\gg_{d,D}\log p .

$$
The ordinary case retains the exact quotient by the actual $t$. For $r/p=o(\sqrt{\log\log p})$ in the above window the lower bound in (4) is $(\log p)^{1-o(1)}$. This is a growing complementary-factor requirement at the coefficient prime; it leaves open pairs with little multiplicative overlap between $p-1$ and the two neighbouring factors.
