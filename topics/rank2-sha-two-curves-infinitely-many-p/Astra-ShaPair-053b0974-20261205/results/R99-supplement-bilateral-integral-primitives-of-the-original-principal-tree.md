# Bilateral integral augmentations for the original crossed Gaussian tree

Use R99, commit fe2ce224b4e78d2f1cf90e110655632867533d07, and the same sufficiently large good split prime $p=\pi\bar\pi$, with $\pi$ the chosen ordinary place. Write $q=p^j,\ U_q=(\mathbf Z/q)^\times,\ G_j=U_q/\Delta$, where $\Delta$ is the Teichmüller group of order $p-1$. Set
$$
 w_j=\sum_{c\in U_q}W_j(c)[c\bmod\Delta]\in\mathbf Z[i][G_j].
$$
This is the sum over each fibre of the quotient, without dividing by $p-1$. Let $g_j$ be the image of $1+p$, $\delta_j=[g_j]-1$, $I_j=(\delta_j)$. Thus $G_1$ is trivial. Write $w_0=0$, and set $\rho=-219/137\in\mathbf Z_{(p)}^\times$.

**Reflection of the exact full cells.** For the chosen consistent frames and generators of R87 there is a scalar $\eta_{p,j}\in K^\times$ in a fixed finite set of absolute-value-one numbers, with $\eta_{p,j+1}=\epsilon\eta_{p,j}$, such that
$$
 \overline{W_j(c)}=\eta_{p,j} W_j(\rho/c),\qquad
 \overline{w_j}=\eta_{p,j}[\rho]\,w_j^\#, \tag{1}
$$
where $\#$ sends each group element to its inverse and conjugation on a group ring acts on its coefficients. These scalars are units at both places above $p$ after excluding the fixed finite support; no assertion that every such scalar belongs to $\mathbf Z[i]^\times$ is needed.

For the proof, take the complex embedding used in R87. Its (5) identifies $B_{d,a,j}=c_{d,p,j}P^{\rm op}_{d,\rm ar}(aS_{d,j})$. Conjugating the arithmetic value gives $P_{d,\rm ar}(a\bar S_{d,j})$. One can check the phase without choosing a branch: R87's restoring-the-phase paragraph represents $aS_{d,j}$ by a point $w$ with integral squared norm and its exact value is $e^{-\pi D_d|w|^2/2}F_d(w)$, $D_d=4d$. The same proof at the conjugate place applies to $\bar w$. The real Taylor coefficients of the original signed $P_d$ and its real period give $F_d(\bar w)=\overline{F_d(w)}$.

Write the common connected generator as $Q_j=k_j/\pi^j$ on the doubled lattice and $\zeta_j=e_{q}(t_j)$ as in R87. The numerator of $S_{d,j}$ over $\bar\pi^j$ is $2i t_j/(D_d k_j)\bmod\bar\pi^j$. Therefore $\bar S_{d,j}=a_{d,j}Q_j$ with $a_{d,j}= -2i t_j/(D_d k_j^2)$ on the $\pi$-line mod $q$. In particular $a_{137,j}/a_{219,j}=219/137\bmod q$, although the two generators themselves differ. The complete finite Amice formula for the original section is $P_{d,\rm ar}(kQ_j)=\sum_x\zeta_j^{kx}m_{d,x,j}$, including $k=0$ and the zero class. Hence
$$
 \bar B_{d,a,j}=\bar c_{d,p,j}\bar\pi^{-j}
                      \sum_{x\bmod q}\zeta_j^{a\,a_{d,j}x}B_{d,x,j}.
$$
Multiply this identity for $(d,a)=(137,a),(219,ca)$ and sum over *all* $a\bmod q$, exactly as in R99's full $U_j(c)$. Orthogonality forces the second Fourier variable to be $\rho x/c$ and supplies $q$. Dividing the result by $\pi^j$ and using $q=\pi^j\bar\pi^j$ proves (1), with $\eta_{p,j}=\overline{c_{137,p,j}c_{219,p,j}}$. R87 (6) gives its recursion. Finite order of the scalar is not assumed.

**Global contents of the principal projection.** Put
$M_\times(T)=M_{137}((1+T)^{-1}-1)M_{219}(T)$ in the signed normalization of R99. For every fixed integer $r\ge1$,
$$
 M_\times(T)\in T^r\mathcal W[[T]]
 \quad\Longleftrightarrow\quad
 w_j\in I_j^r\mathbf Z[i][G_j]\quad\text{for every }j\ge1. \tag{2}
$$
Here $\mathcal W$ is the ordinary integral unramified coefficient ring in R43, and the usual $p$-adic completion can be used. The implication from simultaneous infinite original usual $p$-primary groups gives $r=4$ by the original principal derivative criterion; unconditional zero unit masses already give $r=2$. Membership at $r=4$ describes the *sum* of the orders. It does not individually determine the two orders.

Indeed let $n_j=\sum_{c\in U_q}V_{j,c}[c\bmod\Delta]$, the true finite cell table of the principal quotient of the multiplicative pushforward $y/x$. The bounded measure/Amice identification sends $T$ to $\delta_j$, so the left side of (2) implies $n_j\in I_j^r\mathcal W[G_j]$. For $j\ge2$, use the additive transfer
$$
 \operatorname{Inf}_{j-1}^j[x]=\sum_{x'\mapsto x}[x'] .
$$
It commutes with the specified $\delta$ because multiplication by compatible generators permutes the lifts. Thus it sends $I_{j-1}^r$ into $I_j^r$ integrally even though it is not a ring homomorphism. R99 (1) without tame averaging gives
$$
 C_0\bar\pi^{j+1}n_j=\bar\pi\,w_j-\epsilon\operatorname{Inf}_{j-1}^j w_{j-1}.
 \tag{3}
$$
At $j=1$, $w_1=0$ because each original unit measure has exact mass zero. Induction in (3), with $\bar\pi$ a unit at $\pi$, yields $w_j\in I_j^r\mathbf Z_p[G_j]$ there. Faithfully flat extension of the DVR $\mathbf Z_p$ to $\mathcal W$ justifies descent via the quotient by $I_j^r$. Conjugating and then applying (1), whose translation, scalar and inversion preserve the ideal at the other place, gives membership at $\bar\pi$ as well. The augmentation of $w_j$ is identically zero by (3) and the zero mass of the product measures. At a finite place outside $p$, $|G_j|=p^{j-1}$ is a unit. There the ideal $I_j$ is the summand of the group algebra complementary to the normalized full-group idempotent, so $I_j=I_j^r$. Faithful local testing on the finitely generated quotient $\mathbf Z[i][G_j]/I_j^r$ now proves the integral membership in (2).

Conversely, (3) gives local $n_j\in I_j^r$ at $\pi$ for all $j$, since $C_0\bar\pi$ is a unit after the fixed exclusions. For completeness this detects order $r$ of the genuine measure: its class modulo $T^r$ belongs for each $j$ to the ideal generated by $(1+T)^{p^{j-1}}-1$ in $\mathcal W[T]/T^r$, by the group-ring quotient description. Each of the finitely many nonconstant surviving binomial coefficients tends to zero $p$-adically with $j$. The intersection of these ideals is zero, giving the reverse implication.

**Canonical integral primitives.** Under (2), for every $0\le h<r$ there is a unique augmentation-zero $Q_{j,h}\in\mathbf Z[i][G_j]$ with $\delta_j^h Q_{j,h}=w_j$. Existence follows by factoring $\delta_j^r$ and keeping one factor of $\delta_j$ in the result. The kernel of $\delta_j^h$ over characteristic zero for $h>0$ consists of multiples of the full group norm; its intersection with the augmentation-zero part is zero. For $h=0$ the assertion is immediate. For $j\ge2$, let $\operatorname{pr}$ denote projection to the parent, which sums the $p$ lifts. Then
$$
 \operatorname{pr}Q_{j+1,h}
   =(\bar\pi+\epsilon\pi)Q_{j,h}
      -\epsilon\operatorname{Inf}_{j-1}^j Q_{j-1,h}. \tag{4}
$$
At $j=1$ the missing parent term is zero. Apply $\delta_j^h$ to both sides and use R99's tree identity. Both sides have zero augmentation, giving (4) by uniqueness. In particular the third primitive under the simultaneous infinity condition is a genuine, globally integral, coherent zero-mean solution of (4). R99 bounds the alphabet of the unintegrated $W_j$. The discrete primitive need not satisfy that same archimedean bound; (2) and (4) alone supply no such bound and no cross-prime nonvanishing conclusion.

## An exact finite test by the first three moments

Suppose $p>3$, $N=p^{j-1}$, and identify $G_j=\langle g\rangle$ with the cyclic group of order $N$. With $T=g-1$,
$$
 \mathbf Z[i][G_j]/I_j^4
  =\mathbf Z[i][T]/(T^4,(1+T)^N-1).
$$
Modulo $T^4$ the second relation is
$$
 NT\left(1+\frac{N-1}{2}T+
               \frac{(N-1)(N-2)}6T^2\right).
$$
The two displayed fractions are integers, since $N$ is prime to $6$. The parenthesis is a unit in the integral truncated polynomial ring, with integral inverse. The relation ideal is therefore exactly $(NT)$. Consequently a vector $\sum_{t\bmod N}a_t[g^t]$ belongs to $I_j^4$ if and only if
$$
 \sum_t a_t=0,\qquad
 \sum_t t^k a_t\equiv0\pmod{N\mathbf Z[i]}\quad(k=1,2,3).
 \tag{5}
$$
Expansion in the integral binomial polynomials first proves the assertion in that basis; the change to ordinary moments is invertible modulo $N$, since $2$ and $6$ are units there. Negative integer representatives are permitted in the Laurent expansion. Replacing a representative by a multiple of $N$ changes none of these congruences.

The group $G_j$ has odd order. Let $u$ be its unique element with $u^2=[\rho]$, and use the centered representatives $-(N-1)/2\le t\le(N-1)/2$. Define the actual centered moments
$$
 A_{j,k}=\sum_t t^k w_j(ug^t).
$$
Translation by $u$ is a unit of the group ring, so (5) applies to these coefficients as well. Reflection (1) gives the exact identities
$$
 \overline{A_{j,k}}=(-1)^k\eta_{p,j} A_{j,k}.
 \tag{6}
$$
Indeed the centered representatives are closed under $t\mapsto-t$. Thus each moment lies on the Gaussian rank-one line defined by (6), with the line selected from a fixed finite collection by the parity of $k$ and the already specified phase. Equations (5) and (6) test the original high-order condition; they do not prove that one of these moments violates its congruence for infinitely many $p$.
