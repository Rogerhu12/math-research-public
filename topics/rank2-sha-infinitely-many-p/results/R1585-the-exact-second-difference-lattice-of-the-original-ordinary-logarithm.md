# R1585 — The exact second difference lattice of the original ordinary logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md)。以下保留全部证明正文。

# The exact second difference lattice and its factorial index for the original ordinary jets

**Proved.** There is an optimal integral test for the split original logarithmic derivative in each Taylor window. Its extra elementary divisor is exactly
$$
                p^{e_p(N)},\qquad
 D=\lfloor N/(p-1)\rfloor,\qquad e_p(N)=D+v_p(D!).                \tag{1}
$$
It is one cyclic quotient, not one per tame character. The test below keeps the true connected Euler term and uses no reference denominators. It is optimal for the class of polynomial tests specified here, not an upper bound on the actual divisibility of the particular derivative.

## The finite lattice

Let $p\ge5$, $R$ the completed maximal unramified integer ring, $r=1+p$, and $W_N=R[1/p][t]_{\le N}/R[1/p]$. Constants are discarded. Write $\Delta_a P=P(at)-P(t)$ for $a\in\mathbf Z_p^\times$. Define
$$
 \mathcal I=\{P:P(t)-P(1)\in R\text{ on }\mathbf Z_p^\times\},
\quad \mathcal J=\{P:\Delta_a\Delta_b P(t)\in R
           \text{ on }\mathbf Z_p^\times\text{ for every }a,b\}.
$$
The first is a full lattice by interpolation. The quotient $\mathcal J/\mathcal I$ maps injectively into $R[1/p]/R$ by $P\mapsto P(r)-P(1)$. Indeed $t\mapsto P(t)-P(1)$ modulo $R$ is then a continuous homomorphism; it kills the tame subgroup and $r$ generates the principal units. Tame averaging thus gives an equivalent representative $P(t)=Q(t^{p-1})$, $\deg Q\le D$. One may equivalently work only with polynomials in $t^6$ if $6\mid p-1$.

Put $Y=t^{p-1}$ and normalize the character to $\ell(Y)=\log_p(Y)/\log_p r$. Its value at $t=r$ is $p-1$, a unit. If the character represented has order $p^a$, rescale the polynomial by a unit and by $p^a$. Then some degree $\le D$ polynomial $Q$ satisfies
$$
                 Q(rY)-Q(Y)\equiv1\pmod {p^aR}
                    \quad(Y\in1+p\mathbf Z_p).
$$
The polynomial $1+Q(Y)-Q(rY)$ has constant coefficient one. Interpolate it at $1,r,\ldots,r^D$ and evaluate at zero. The $i$th Lagrange multiplier has valuation $-D-v_p(i!)-v_p((D-i)!)$ since $v_p(r^j-1)=1+v_p(j)$ for $j\ne0$. Hence $a\le e_p(N)$.

Conversely write
$$
 \prod_{j=0}^{D-1}(1-r^{-j}Y)=1+\sum_{i=1}^D b_iY^i,\qquad
                  Q_D(Y)=-\sum_{i=1}^D\frac{b_i}{r^i-1}Y^i.          \tag{2}
$$
The product on $Y=r^z$ has valuation at least $D+v_p(D!)$, since $\binom zD\in\mathbf Z_p$ for every $z\in\mathbf Z_p$. Thus $Q_D(rY)-Q_D(Y)\equiv1$ at this precision. Telescope at nonnegative integer exponents and use continuity. We have proved
$$
             Q_D(Y)-Q_D(1)\equiv\ell(Y)\pmod {p^{e_p(N)}R}.
$$
Consequently $p^{-e_p(N)}Q_D(t^{p-1})$ represents a generator and the quotient is isomorphic to $R/p^{e_p(N)}$. This includes $D=0$.

## The actual linear form

Use $C=s_{225}$ and the Néron frame on $E_1$. Take a sufficiently large split prime with the indicated ordinary CM embedding, $p=a\pi$ with $\pi$ connected. Use the notation and the [ordinary trace identity (2)–(3)](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). Thus the actual integral measure $\mu_C$ on $\mathbf Z_p$ has moments $\Omega^n h_n(C)$, $\Omega$ a unit, and its restriction $\nu$ to units has moments
$$
 m_n=\left(1-\frac{\eta_C}{a}\left(\frac{\pi}{a}\right)^n\right)
                      \Omega^n h_n(C),\qquad \nu(1)=m_0=0.
$$
The connected trace formula uses the genuine marked eigenvalue, not a square; the last equality uses $C(0)=0$. Define $A_p=\int\ell(t^{p-1})\,d\nu(t)$. With $n_i=(p-1)i$ this gives the sharp window congruence
$$
 -\sum_{i=1}^D\frac{b_i}{r^i-1}
       \left(1-\frac{\eta_C}{a}\left(\frac{\pi}{a}\right)^{n_i}\right)
               \Omega^{n_i}h_{n_i}(C)
          \equiv A_p\pmod {p^{e_p(N)}R}.                            \tag{3}
$$
One can use the integer ring of a larger completion throughout the lattice calculation if necessary. If $e_p(N)\le p-2$, the Euler subtraction in (3) is zero at the stated precision: its $i$th term has valuation at least $(p-1)i-1-v_p(i)$. This shortcut is not needed at any precision.

There is a completely algebraic homogeneous form of (3). Take the original $V=a_{5625}/a_{5625}(0)$, write $E_{S,n}=1-(\eta_S/a)(\pi/a)^n$ for $S=C,V$, and take any integer $M\ge (p-1)D$. In particular $M$ can be the same $N$ for all primes. Then
$$
 \mathcal T_{p,D,M}=
  -\sum_{i=1}^D\frac{b_i E_{C,n_i} E_{V,M-n_i}}{r^i-1}
                         h_{n_i}(C)h_{M-n_i}(V)
   \equiv E_{V,M}h_M(V)A_p\pmod {p^{e_p(N)}R}.                    \tag{4}
$$
Indeed integrate $y^M Q_D((t/y)^{p-1})$ against the two actual unit restrictions in that order. The constant and the term depending only on $\ell(y^{p-1})$ vanish by the first mass. Divide through by the single unit $\Omega^M$. In particular no algebraic periods occur in the left side. If $(p-1)\mid M$ and $1-\eta_V/a$ is a unit, the multiplier on the right is a unit, by the reduction of the unit moment to its mass. This unit condition is not needed for the divisibility implication. More generally the true loss is exactly the valuation of this single multiplier until the precision ceiling is reached.

In the important range $1\le D\le p-2$, $M\ge(p-1)(D+1)$, even the product weights can be chosen independently of the prime. Define once for all $k,D,M$ with $M\ge6k(D+1)$
$$
 W(k,D,M)=\sum_{i=1}^D\frac{(-1)^{i-1}}{i}\binom Di
                     h_{6ki}(C) h_{M-6ki}(V).
$$
For $6k=p-1$ one has exactly
$$
 W(k,D,M)\equiv h_M(V)(\log_p r) A_p
                           \pmod {p^{D+1}R}.                        \tag{5}
$$
Indeed truncate $\log Y$ through degree $D$ in $Y-1$. Its $Y^i$ coefficient for $i>0$ is the indicated number by the hockey stick identity. The tail valuations are at least $D+1$ since $j-v_p(j)\ge D+1$ for $j>D$ in this range. Repeat the product integral. All exponents of the nonconstant terms on both factors are now at least $p-1\ge D+1$, and the coefficients are integral at $p$, so that both Euler subtractions can be omitted, as can the one at $M$. If $M$ is not a multiple of $p-1$, there is no automatic claim that $h_M(V)$ is a unit.

## The simultaneous size

The index in (1) over the good split primes outside any fixed finite set $S$ satisfies
$$
 \sum_{p\equiv1\ (3),\ p\notin S}e_p(N)\log p
                  =\tfrac12 N\log N+O_S(N).                       \tag{6}
$$
Indeed $e_p=N/(p-1)+O(1+N/(p-1)^2)$ for $p\le N+1$, and it is zero thereafter. Use the prime number theorem in the fixed progression modulo three with its usual error term and partial summation. For this main term the subrange $p>\sqrt N+2$ contributes $\tfrac14N\log N+O_S(N)$, and one may lower $D$ by one there at a total cost $O(N)$, so (5) already accounts for that quarter in the common window $M=N$.

The [ordinary split comparison](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) and the mass-zero comparison of R1567 identify a zero of $A_p$ with a vanishing linear term on the original mass-zero branch: change of principal generator is by a unit. In particular when the usual primary group is infinite the right sides of (3)–(5) vanish by the original ordinary comparison. Conversely $A_p\ne0$ is detected by (3) for all sufficiently large windows. The indices in (6) refer to local quotients. The homogeneous weights in (5) are rows depending on $k$; the product in (6) is **not** asserted to divide any one of those different rows.
