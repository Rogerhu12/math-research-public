# R15 — A primitive four-character Fay identity on actual Coleman units and its nonzero arithmetic-point remainder

**已证明；中间进展。** 以下给原四标记微分的实际恒等式及原算术点的非零余项，未证明本题的无穷素数结论。

Let $a=137$, $b=219$, $D=ab=30003$, $I=\mathbf Q(i)$ and $\lambda=(1+i)^3$. We work on $E_1:y^2=x^3-x$, identifying $E_1(\mathbf C)$ with $\mathbf C/\beta\mathbf Z[i]$ in the frame $dz=dx/(2y)$, with $\beta>0$. Set $\mathcal C=\beta/\bar\lambda$, $T_0=2\mathcal C=(0,0)$ and $A_2=\beta/2=(1,0)$. We exhibit an identity connecting the two original marked Fourier differentials with the two rank-zero marked differentials. The two products have the same total weight. The nonzero rank-zero contribution is exactly cancelled by an explicit Fay remainder in the **primitive Mellin value at the original weight**, on the progression $p\equiv-1\bmod 4D$. All three terms there are represented by fixed finite scalar combinations of genuine norm-fixed rational units.

## 1. The four exact weight-one rows

For $d\in\{1,a,b,D\}$ use the primary marked points and Jacobi signs
$$
 P_{d,u}=\frac{\beta(1+\bar\lambda u)}{d\bar\lambda},\qquad
 \gamma_{d,u}=\left(\frac{N(1+\bar\lambda u)}d\right),\qquad
 \nu_d=\tfrac12\sum_u\gamma_{d,u}([P_{d,u}]-[-P_{d,u}]).
$$
The sum is over $u\in\mathbf Z[i]/d$ omitting zero Jacobi terms. For $d=1$ use the singleton $\mathcal C$ with sign $1$. Let $E(z)=\zeta(z)-c\bar z$ be the completed first Eisenstein–Kronecker function of the square lattice, $c=\pi/\beta^2$. Write
$$
              \mathcal F_d(z)=\sum_T\nu_d(T)E(z+T).
$$
These functions are even, elliptic and meromorphic, because $\nu_d$ is antisymmetric, has mass zero and $E$ is odd. Their simple poles have odd part of annihilator exactly $d$; possible cancellations only shrink this support. They are the actual minimal marked rows. Explicitly put $v=y/x$, $t=-1/v$, $Y=\bar\lambda t$, and use the marked $G_d$ and $R_d=F_d(Y)$ of [the two original marked functions](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and [the rational Coleman unit, (2)–(8)](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md), with the identical finite definitions for $d=1,D$. Pairing the full marks by $P\mapsto T_0-P$ preserves signs, and $E(P+z)+E(T_0-P-z)=-v(P+z)$. Therefore $\mathcal F_d(z)=-\tfrac12\sum_u\gamma_{d,u}v(P_{d,u}+z)$. In the addition law for $v(P+z)$ in the marked result, the term involving $v'(P)t(z)$ drops out under this pairing. Thus the sum is $Y'(z)G_d(Y)$, where $Y'=dY/dz$. Since $d\log R_d=2G_d(Y)\,dY$, this proves
$$
             \mathcal F_d=-\tfrac14\,d\log R_d/dz,\qquad
        f_d:=\mathcal F_d/\bar\lambda=-\tfrac14\,d\log R_d/dZ,
                 \quad Z=\bar\lambda z.                         \tag{1}
$$
This also holds if $P=T_0-P$, as happens for $d=1$, when $v'(P)=0$. The second frame $Z$ is the one used on $E_1$ in the genuine primitive Mellin comparison.

At zero $\mathcal F_a(0)=\mathcal F_b(0)=0$ and $\mathcal F_1(0)\mathcal F_D(0)\ne0$. For clarity, for every positive squarefree odd $d$ in the list, the weight-one lattice formula is
$$
  (\beta/\sqrt d)^{-1} L(E_d,1)
      =(\bar\lambda\sqrt d)^{-1}\sum_u\gamma_{d,u}E(P_{d,u}).
$$
The primary generator and Jacobi sum verification in [the weight-one specialization](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md) applies without change to $D$: its odd factors $3,73,137$ are distinct, the fundamental discriminant $-D$ is odd, and the norm pullback has the same dyadic primitive Gaussian character. Splitting the convergent Hecke series with kernel $\bar\alpha|\alpha|^{-2s}$ into residue classes and continuing to $s=1$ gives exactly the displayed completed periodic value, as in that proof. For $a,b$ the central zeros follow from their known positive ranks and the Coates–Wiles implication. For $1,D$ the Tunnell counts $(r_8,r_{32})=(2,2),(480,272)$ give nonzero central values by [the four-curve theorem, final rank-zero calculation](R2-full-torsion-classgroup-quotient-at-every-depth.md). For $1$ one can also use $2E(\mathcal C)=-v(\mathcal C)\ne0$.

## 2. A balanced Fay identity and the actual primitive product character

On the square lattice the completed Kronecker kernel can be written
$$
 K(w,X)=e^{-c w\bar X}\frac{\sigma(w+X)}{\sigma(w)\sigma(X)}
       =w^{-1}+E(X)+B(X)w+O(w^2),\qquad
 B(X)=\tfrac12\{E(X)^2-\wp(X)\}.
$$
Here $\sigma'(0)=1$, and the Gaussian rotation removes the holomorphic quadratic correction. In particular $B$ is even. If $X+Y'=V+W=S\notin\beta\mathbf Z[i]$ and the arguments avoid poles, the degenerate Fay identity is
$$
 K(w,X)K(w,Y')-K(w,V)K(w,W)
        =\{E(X)+E(Y')-E(V)-E(W)\}K(w,S).                       \tag{2}
$$
To see the identity, the two products have identical quasi-periods in $w$, those of $K(w,S)$, and their double pole at $w=0$ cancels. Subtract the displayed multiple of $K(w,S)$ to kill the remaining residue. The remainder is a holomorphic section of the degree-zero line corresponding to $S$, nontrivial since $S$ is not a lattice point, and therefore vanishes. The same proof uses lifts with sums exactly equal; the completed kernel is periodic in the marked variable. The resulting identity continues wherever its meromorphic terms are defined. For the kernel and the general Fay identity see [Bannai–Kobayashi, §1](https://arxiv.org/pdf/math/0610163) and [Matthes, §2.1](https://doi.org/10.1007/s40687-019-0186-0).

Take independent marks $A,B'$ from $\nu_a,\nu_b$, put $C=\mathcal C$ and $D'=A+B'-C$, and substitute
$$
       X=z+A,\quad Y'=z+B',\quad V=z+C,\quad W=z+D',
                           \quad S=2z+A+B'.
$$
Averages below have the exact weights $\nu_a(A)\nu_b(B')$. Under $(A,B')\mapsto D'$ their pushforward is exactly $\nu_D$. To check this, write the signed labels as $A=sP_{a,u},B'=tP_{b,v}$ for $s,t=\pm1$. Their dyadic parts in the basis $\mathcal C$ are $s,-t$ since $a\equiv1$ and $b\equiv-1\bmod4$. The dyadic part of $D'$ is $s-t-1$. For $s=t$ it is $-1$, which is the actual positive primary class $D^{-1}\bmod4$ for $D$. For $s\ne t$ it is $+1$, the negative class. In the odd numerator modulo $a$ the extra factors are $s b$ and modulo $b$ they are $t a$; their norms are rational squares. Thus the Jacobi weights multiply without an extra sign, and the odd invertible residues each occur once for fixed $(s,t)$ by the Chinese remainder theorem. Two terms of weight $+1/4$ and two of weight $-1/4$ give the asserted signed measure, with its $1/2$ multiplicity. In contrast $A+B'$ alone has even dyadic numerator and cannot give the primitive $D$-mark.

Extract $[w^0]$ of (2), average and take the even part in $z$, denoted $\mathrm{Ev}$. Each of $B(X),B(Y'),B(V)$ disappears by the zero total mass of at least one independent factor. The average of $B(W)$ is odd in $z$ because $B$ is even and $\nu_D$ antisymmetric. The even part of $E(z+C)$ is $\mathcal F_1(z)$. This gives the exact identity
$$
 \mathcal F_a(z)\mathcal F_b(z)
    =\mathcal F_1(z)\mathcal F_D(z)+\mathcal T(z),                \tag{3}
$$
where
$$
 \mathcal T(z)=\mathrm{Ev}\sum_{A,B'}\nu_a(A)\nu_b(B')
 \big\{E(z+A)+E(z+B')-E(z+C)-E(z+D')\big\}E(2z+A+B').
                                                                    \tag{4}
$$
The sum is well defined near zero: in particular $A+B'$ has nonzero odd parts at both coprime odd conductors. Formula (3) proves that the displayed remainder is an algebraic elliptic function in the given frame. Its value is
$$
                     \mathcal T(0)=-\mathcal F_1(0)\mathcal F_D(0)\ne0. \tag{5}
$$
This is a balanced weight-two identity. The two finite characters in the first product and those in the second have the same product $\chi_D$. The two weight-one factors on each side are retained. In particular no single weight-one $\psi\chi_D$ is substituted for the weight-two product $\psi^2\chi_D$.

## 3. A progression where all three Fourier inputs are genuine Miller unit rows

Take $p\equiv-1\bmod 4D$ sufficiently large, put $m=-p$ and $q=p^2$. This gives infinitely many inert primes by Dirichlet's theorem. Define the three rational Fourier inputs in the $Z$ frame
$$
     h_{ab}=f_af_b,\qquad h_{1D}=f_1f_D,\qquad
     h_{\rm rem}=\mathcal T/\bar\lambda^2=h_{ab}-h_{1D}.         \tag{6}
$$
The poles of either product are simple because the two odd annihilators in each pair differ, and no untwisted dyadic pole is an odd primitive mark. All poles belong to $E_1[4D]$ and are fixed by $[m]$. The products are even.

The dyadic divisor permutation proves $\tau_{A_2}^* R_d=c_d[i]^*R_d$. The proof is the one in R14: translation by $A_2$ takes the positive dyadic class to $-i$ times the primary class, preserving the odd Jacobi weights. Here $c_d=F_d(\infty)$, equal to $1$ for $a,b,D$ by the nontrivial character sum, and equal to $-1$ for the singleton at $d=1$. Differentiation removes this constant in all four cases. Hence $f_d(P+A_2)=i f_d(iP)$, so each product $h$ in (6) satisfies $h(P+A_2)=-h(iP)$, as does their difference.

Write $\operatorname{Tr}_{[m]}h(P)=\sum_{[m]Q=P}h(Q)$. At a simple pole $T$ of $h\,dZ$, the trace has residue $m\operatorname{res}_T(h\,dZ)$ at $[m]T=T$, using the local invariant coordinate. Distinct poles map to themselves. Thus $\operatorname{Tr}_{[m]}h-mh$ is constant. Since $m$ is odd, $mA_2=A_2$, so the trace has the same identity under $P\mapsto P+A_2$ as $h$. A constant satisfying this sign identity is zero. We have proved for each of (6)
$$
          \operatorname{Tr}_{[m]}h=mh,\qquad
              \sum_{t\in E_1[p]} h(P+t)=-p\,h([-p]P).           \tag{7}
$$

These functions are in the actual logarithmic derivatives of norm-fixed units, beyond the trace identity. Put $B_0=4D$. For each pair of opposite poles choose a normalized Miller function $u_T$ with
$$
 \operatorname{div}(u_T)=B_0([T]-[-T]),\qquad u_T(O)=1.
$$
Existence follows from the degree-zero divisor criterion on an elliptic curve since $B_0(2T)=O$. None of the poles has order at most two, since the untwisted dyadic poles are at primitive $\bar\lambda$-division points and the other poles have nontrivial odd part. Opposite normalization gives $u_T(-P)=u_T(P)^{-1}$. The norm along $[m]$ has the same divisor as $u_T$ since $[m]$ fixes both marks. Evaluate at $O$ by pairing the nonzero points in $E_1[p]$ under negation, obtaining the exact norm identity $\operatorname{Norm}_{[m]}u_T=u_T$. These functions are chosen once in a fixed tame field. At each indicated $p$ all the marks are $\Phi=\mathbf Q_{p^2}$-rational because reduction is injective on this prime-to-$p$ torsion, Frobenius squared equals $[-p]$ on the reduction, and prime-to-$p$ torsion lifts unramified. The normalized Miller functions descend to the same local field by uniqueness. Away from the fixed finite set of bad denominators their restrictions and inverses are integral units on the open good formal disk.

Let $\rho_T=\operatorname{res}_T(h\,dZ)$. Opposite residues have opposite sign since $h$ is even. The fixed linear combination $\sum_{T\bmod\pm}(\rho_T/B_0)d\log u_T/dZ$ has the same simple principal parts as $h$, and its coefficients are integral over $\Phi$ after excluding finitely many further fixed primes. Its difference with $h$ is constant. It satisfies the trace identity (7) by logarithmic differentiation of the norm of each $u_T$ in the invariant frame. A constant difference $c$ would satisfy $p^2c=-pc$ and is zero. Thus each input of (6) is exactly the invariant logarithmic derivative of a fixed finite combination of these genuine local Coleman columns, with scalar coefficients as in the original local unit module. No assertion that an ordinary product of two units has logarithmic derivative equal to a product of derivatives is involved.

## 4. Exact primitive cancellation at the arithmetic point

For a raw invariant Fourier function $h$ from (6), take the unit-scalar tame projection of $h$, Fourier transform in the Schneider–Teitelbaum convention and restrict the resulting distribution to $\mathcal O_\Phi^\times$. Denote its primitive Mellin by $\mathscr M_h(U)$. On arbitrary raw Fourier functions the primitive value at zero is
$$
  h(O)-q^{-1}\sum_{t\in E_1[p]}h(t).
$$
Indeed averaging all the $p$-division translates on the Fourier side imposes the additive indicator of $p\mathcal O_\Phi$ on the distribution side. The tame projection changes neither the value at $O$ nor this translate sum. This is the [primitive Mellin comparison and its Fourier support calculation](../../../rank2-sha-infinitely-many-p/results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md). Equation (7) now gives for each of the three actual unit rows precisely
$$
                     \mathscr M_h(0)=(1+p^{-1})h(O).              \tag{8}
$$
By linearity (3) remains an identity of their three primitive Mellin functions on the weight disk. At the original arithmetic point its exact values are
$$
 \boxed{\quad\mathscr M_{h_{ab}}(0)=0,\qquad
  \mathscr M_{h_{\rm rem}}(0)=-\mathscr M_{h_{1D}}(0)
               =-(1+p^{-1})f_1(0)f_D(0)\ne0.\quad}              \tag{9}
$$
The rational-curve rank-zero constants on the right are thus fully present in the same normalization and exactly paid by the true common-conductor remainder.

Finally the individual $M_{R_d}$ are Mellin transforms of their Fourier differentials. Multiplication of raw Fourier functions corresponds to **additive** convolution of their distributions, by multiplication of the additive character kernels. It also mixes complementary tame components before the scalar projection. The primitive input tests $\log\langle x+y\rangle$ on $x+y\in\mathcal O_\Phi^\times$, rather than a pair of separate logarithmic moments. One can see the angular mixing already on actual local units. In the strict coordinate $[-p]w=-pw+w^q$ take the norm-fixed unit $u=\beta_0-w$, $\beta_0^N=1+p$, $N=q-1$, as in the primitive Mellin source, with $\beta_0\equiv1\bmod p$. For $1\le k<N$ take the weight-$k+1$ and weight-$1-k$ tame projections of this local unit (weights modulo $N$). Each has identically zero projection onto the original weight-one branch. Let $g_k,g_{-k}$ be their raw invariant Fourier functions. Then $g_k(0)=g_{-k}(0)=0$. For $w_0^N=p$, $z'(w_0)=-N$ in the strict invariant frame, and at $\delta w_0$ likewise. The discrete Fourier projection of $1/(N(\beta_0-\delta w_0))$ supplies
$$
 g_k(\delta w_0)=\delta^k\frac{(1+p)w_0^k}{N\beta_0^{k+1}},\qquad
 g_{-k}(\delta w_0)=\delta^{-k}\frac{(1+p)w_0^{N-k}}{N\beta_0^{N-k+1}} .
$$
The index shift by $1$ is the pullback factor of the invariant differential. Their product is in the scalar tame component and its primitive value is
$$
        -q^{-1}\sum_{t\ne O}g_k(t)g_{-k}(t)
                      =-\frac{1+p}{pN\beta_0^2}\ne0 .
$$
This last local example illustrates the Fourier multiplication operation and does not assert that this example's product is norm-fixed. For the global products in (6) the separate Miller argument proves that stronger property. The balanced identity (3) and the true primitive cancellation (9) give no upper bound for either individual original Mellin order at zero.