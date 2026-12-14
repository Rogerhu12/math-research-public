# R4183 — An integral eta product undoes both integrations in the actual Fermat digit and transfers every denominator to its own norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-integral-eta-product-undoes-both-integrations-in-the-actual-fermat-digit-and-transfers-every-denominator-to-its-own-norm.md)。以下保留全部证明正文。

# An integral eta product undoes both integrations in the actual Fermat digit and transfers every denominator to its own norm

Let $p=6N-1$ be a sufficiently large prime and keep the two actual unprojected rows $F_{q,p}$, $q=19,37$, in the [single-normalizer-quotient convolution](../notes/2026-12-14-a-single-hypergeometric-convolution-of-the-unprojected-norm-correspondences-reads-both-original-fermat-first-digits.md). There is a single sequence of integers $B_j$, independent of every marking, such that
$$
 \frac{U_{q,p}}p =
 -2\frac{\displaystyle\sum_{j=0}^N B_{N-j}
                       \frac{a_m(F_{q,p})}{m^2}}
          {\displaystyle\sum_{j=0}^N B_{N-j}
                       \frac{a_m(f_0)}{m}}\pmod p,\qquad m=3j+1.         \tag{1}
$$
The denominator is a unit. The integers have $B_0=1$ and generating function
$$
 B(u)=E(u)^3\big(uv(u)-729u/v(u)\big),\qquad
 E(u)=\prod_{d\ge1}(1-u^d)(1-u^{3d}),\qquad
 v(u)=u^{-1}\prod_{d\ge1}\frac{(1-u^d)^{12}}{(1-u^{3d})^{12}} .
                                                                         \tag{2}
$$
In particular $|B_j|\le \exp(C\sqrt{j+1})$. The single integral form in (2) gives all external denominators of the *weights* in (1): each summand uses only its own correspondence norm squared. This includes the first and last norm. In the actual correspondence model one power of the norm in the numerator is supplied by the classical-to-definite conversion.

## The twice-differentiated kernel

We write $Q=e^{2\pi iz}$, $u=Q^3$, $e=Q^{1/2}E(u)$, and $\Theta=Q\,d/dQ$. Let $\mathcal K(u)=\sum k_j u^j$ be the hypergeometric convolution in the linked result. On the order-three translation quotient $Y^2=X^3+C$ write $\omega=a\,dX/(2Y)$ and
$$
 J=\frac{C}{X^3}=-\frac{(v+27)^2}{108v},\qquad
 x=1/J,\qquad M(x)=\sum_{d\ge0}m_d x^d,\quad
 m_d=(-1)^d\frac{(1/3)_d(1/6)_d}{(1/2)_d^2}.
$$
The fixed differential equation on the original level-$27$ curve gives $\mathscr L=D^2+C/(a^2X^2)$ on the translation quotient, with $D=d/\omega=e^{-2}\Theta$. The identities of the previous calculation give an exact equality of germs at the cusp
$$
 Q^{-3/2}\mathcal K(u)
    = e^{-3}\frac{\Theta x}{3x}M(x)
    =e^{-1}\frac{2Y}{aX}M(X^3/C).
$$
The Bol identity $\Theta^2(e^{-1}T)=e^3\mathscr L T$ allows differentiation without inverting a period. Since $aDX=2Y$ and $aDY=3X^2$, for every $d\ge0$ one has
$$
 a^2\mathscr L(YX^{3d-1})=Y\left[
 2(6d+1)(3d+1)X^{3d}+(6d-3)^2 C X^{3d-3}
 \right].
$$
Multiply by $m_d C^{-d}$ and sum. The recurrence defining $m_d$ cancels every power except the initial $9CY/X^3$. Thus
$$
       \Theta^2(Q^{-3/2}\mathcal K(Q^3))= e^3\frac{18}{a^3}YJ .
$$
Since $Y^2J^2=CJ(J+1)=C(v-729/v)^2/108^2$, the right side is a constant times $e^3(v-729/v)$. At the original cusp $\mathcal K(0)=1$, $e^3=Q^{3/2}(1+O(Q^3))$ and $v=Q^{-3}+O(1)$. Comparing the coefficient of $Q^{-3/2}$ gives the exact identity with its sign
$$
        \Theta^2(Q^{-3/2}\mathcal K(Q^3))
                      =\frac94 e^3\,(v-729/v).                          \tag{3}
$$
The derivative is a fixed meromorphic weight-three form on the original sign cover, regular off the cusps. In particular for every integer $j\ge0$ there is a global rational identity
$$                           (2j-1)^2 k_j=B_j .                          \tag{4}$$
Integrality follows from the power products in (2), since $uv$ and its inverse have integral series with constant term one. For the growth bound, take $|u|=e^{-t}$, $0<t\le1$. Each of the two products in (2), with finitely many initial $u$ powers removed, is bounded by $\prod_{n\ge1}(1-e^{-nt})^{-C_0}$. Its logarithm is at most $C_0\sum_{l\ge1}1/(l(e^{lt}-1))\le C_1/t$. Cauchy's coefficient estimate with $t=(j+1)^{-1/2}$ gives the stated bound.

For $m=3j+1$ and $0\le j\le N$, $3(2(N-j)-1)=p-2m$. Hence $k_{N-j}\equiv9B_{N-j}/(4m^2)\bmod p$, including when $j=N$. Substitute in both rows of the preceding convolution. The $9/4$ cancels and yields (1), with exactly the same nonzero denominator up to a unit. Globally (4) gives the sharper individual denominator bound $(2j-1)^2$ in characteristic zero. No reduction of a list of projectors or choice of a representative of a residue class enters (3) or (4).

## A fixed sequence in the rational multiplicative group

There is another way to retain the signed inputs in (1). Write $[a]$ for the element represented by a positive rational $a$ in $\mathbf Q^\times_{>0}\otimes_{\mathbf Z}\mathbf Q$, written additively. It has a basis $[\ell]$ indexed by rational primes. In particular forming $[a]$ and multiplying it by a rational number do not amount to choosing a root. For positive or zero $A,B$ with $A+B=H>0$ define
$$
              J(A,B)=A[A]+B[B]-H[H],                                    \tag{5}
$$
with the term of coefficient zero omitted. Define $J(0,H)=J(H,0)=0$. For every $m=1\bmod3$, the finitely many original norm-$m$ arrows give two fixed vectors $\mathcal B_q(m)$ in this rational prime space. On each normalized matrix coefficient of the finite logarithm take $J(A,B)/(2C_0)$ in place of its scalar, where $H=C_0m$, and sum with the given signed old coefficients. Take the difference for $hg$ and $h$ in the first-carry cocycle. The scale $C_0$ may differ between the finitely many old transition types. It comes from clearing their fixed denominators in $Na,Nb,Na+Nb$. The construction is independent of this clearing: scaling $A,B,H$ by $c$ scales (5) by exactly $c$. It also makes sense over the old coefficient field before taking the half trace. The raw seed is the fixed scalar weight-two vector times the normalized endpoint test; class representatives, stabilizer averages, $3$ projector and the real phase of each of the two old cubic packets are fixed. In the twisted high model the fixed old type is the same in both inert classes modulo twelve, as proved in the [extreme comparison](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md); in the finite logarithm of $Na/(Na+Nb)$ the split integral frame and its Teichmüller phase have already disappeared. One can check the absence of a quadratic study-dependent phase directly, before any identification with the untwisted extreme period. For $H=Na+Nb$, the exact endpoint coefficient in the twisted model is
$
   (H/p)\frac{a^{p+1}+\bar a^{p+1}+b^{p+1}+\bar b^{p+1}}
                          {2H^{(p+1)/2}} .
$
If $A=Na$ is a $p$-unit, both conjugate powers are $A$ modulo $p$; multiplying their differences from $A$ gives zero modulo $p^2$, hence their half sum is $(A^p+A)/2$ modulo $p^2$. If $p\mid A$, both sides are zero modulo $p^2$ by inertness; the same applies to $B=Nb$. Squaring $(H/p)H^{(p-1)/2}-1\equiv0\bmod p$ shows that $(H/p)H^{(p+1)/2}\equiv(H^p+H)/2\bmod p^2$. Subtracting one from the endpoint coefficient and dividing by $p$ therefore gives $(A^p+B^p-H^p)/(2pH)$ modulo $p$, both for an active norm $q$ and a composite norm $qm$ prime to $p$. The additional factor $(q/p)$ in the formula of the extreme comparison occurs only on changing to its *untwisted* characteristic-zero signed period $r_q(p+1)$. No such change is made for $F_{q,p}$. Equivalently the real color uses the symmetrized inverse old marking. Thus one may take the rational coefficients from this symmetrized packet, or apply the rational half trace to the fixed $K$-weights.

These finite vectors have no study parameter. For a prime $p=6N-1$ and $m=3j+1\le3N+1$, the actual residual coefficient in (1) is exactly the value of $\mathcal B_q(m)$ under the Fermat quotient
$$                       [l]\longmapsto (l^{p-1}-1)/p\bmod p .          \tag{6}$$
Indeed the [actual matrix coefficient](../notes/2026-12-14-a-short-integral-hecke-projection-and-a-positive-integer-supported-on-small-primes-for-each-original-fermat-first-digit.md) for a single arrow is $-m\mathcal L_1(A/H)/2$ after conversion to classical normalization. The binomial identity gives (6) on $J(A,B)/(2C_0)$. There is no contribution from $p$ in the indicated range: a nonzero $A$ or $B$ divisible by the inert prime $p$ would be divisible by $p^2$, whereas all are at most $C_2m$; the norm $m$ is prime to $p$. The fixed old denominator is a unit at all large $p$.

In this notation the *single sequence* of rational prime vectors
$$
            Z_{q,N}=\sum_{j=0}^N \frac{B_{N-j}}{(3j+1)^2}
                                    \mathcal B_q(3j+1)                  \tag{7}
$$
has Fermat quotient equal to the numerator of (1) at each such $N$. Its prime support lies below $C_3(N+1)$. All coordinate denominators divide a fixed integer times $\operatorname{lcm}_{0\le j\le N}(3j+1)^2$. For each of the two packets, the coefficient of any prime in $Z_{q,N}$ has absolute value at most $\exp(C_4\sqrt{N+1})$ with no denominator clearing. To see this, the number of good norm-$m$ correspondences from a fixed ideal class with finite stabilizer weights is bounded by a fixed multiple of $\sigma_1(m)$. Each entry of (5) has size $O(m\log(2m))$ in the prime basis, by the norm bound, and there are only finitely many old terms. The polynomial cost is absorbed in the coefficient bound from (2). Formula (7) retains all old signs and is defined equally at integers where $6N-1$ is composite. The results identify fixed rational weights and control the sizes of the actual source vectors; divisibility at the marked varying prime still depends on the Fermat quotient in (6).
