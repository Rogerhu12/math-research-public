# R3738 — The entire inert signed Fermat period at integral weights is the logarithm of a single two-dimensional CM diagonal summand

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-entire-inert-signed-fermat-period-at-integral-weights-is-the-logarithm-of-a-single-two-dimensional-cm-diagonal-summand.md)。以下保留全部证明正文。

# The entire inert signed Fermat period at integral weights is the logarithm of a single two-dimensional CM diagonal summand

Let $K=\mathbf Q(\sqrt{-3})$, let $f=\eta(3z)^2\eta(9z)^2=\theta(D)$, and take $q=19$ or $37$. Use the original split marking at $q$, with one-sided cubic character $C$, proper ring character $\nu=C/C^c$, and old definite vector $\phi(1)=1$. We use either $C$ or its inverse, writing $\xi$ for the corresponding proper character. Let $p$ be a sufficiently large good inert prime. Fix the same kernel orientation, outward base ray and positive norm-one wild generator $\gamma$ at all depths of the [signed definite period](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md). Write $B_\xi(X)$ for its bounded series. The primitive input at positive weight will be a pair of CM newforms, both of slope growing with the weight.

For every positive multiple $m$ of $6(p+1)$ set $Y_m=\gamma^{2m}$ and put
$$
 P_p(Y)=\prod_{i\ge1}\frac{\Phi_{p^{2i}}(Y)}p.
$$
For $Y\in1+p\mathcal O_{K,p}$ this is a unit and $P_p(1)=1$. There is a norm-one unit $c_*$ fixed by the base-ray convention described below. At one fixed common tame level $N$ use either root $\alpha$ of the $p$-Hecke polynomial of $f$. For the actual étale diagonal class of weights $(2,2m+1,2m+1)$, let $Z^{\rm et}_{\alpha,\xi}(m)$ denote its Bloch–Kato evaluation with the tame tests and dual normalization below. Then
$$
 \frac{Z^{\rm et}_{\alpha,\xi}(m)}{N^{2m-1}(2m-1)!}
       =-\frac{2}{p+1}\,c_*^{\,m}P_p(Y_m)B_\xi(Y_m-1).                 \tag{1}
$$
The two roots give the same answer. Each fixed $p,q$ and either marking has a nonzero evaluation at all but finitely many of these integers $m$. For all sufficiently large $m$ the global diagonal on this eigenpacket has just one possibly nonzero two-dimensional CM summand, of root number minus. Its centrally normalized character, in the elliptic normalization before the common elliptic Tate twist, is
$$
                     D\xi^{-1}(\bar D/D)^{2m}.                          \tag{2}
$$
In particular the inverse marking gives a genuine global Bloch–Kato class for a twist of the original rank-two curve's character $D\nu$. With the original marking it gives the companion $D\nu^{-1}$. A nonzero evaluation in (1) proves this global class nonzero. This proves nonvanishing for unbounded positive weights at every eligible $p$. The order of their normalized logarithms as $m$ tends $p$-adically to zero still matters for the base elliptic curve.

## The fixed-weight period and its primitive shells

Write $C'$ for the chosen one-sided character, $\xi=C'/(C')^c$. The primitive forms used in this order are
$$
 g_m=\theta(D^{2m}C'),\qquad
 h_m=\theta(\bar D^{2m}\bar C')=\theta(D^{2m}(\bar C')^c).
$$
Their nebentypen are inverse. Since $6\mid m$, the finite unit factor of $D^{2m}$ disappears, including the old conductor at three. Thus their level is $3q$ and their actual Fourier sums have summands $C'(b_1)b^{2m}/6$ and $\bar C'(a_1)\bar a^{2m}/6$, respectively, for nonzero Eisenstein integers $a,b$. All $\mu_6$ rotations have the prescribed invariance. The subscripts refer to the specified first component at $q$ and the characters are extended by zero there.

Use the tame operations
$$
 M(x,y)=-xy+3\big((\mathcal D_9 x)y+x(\mathcal D_9 y)\big),\qquad
 \mathcal L(H)=\big(\Pi_1(U_q+1)H\big)^{[3q]}.
$$
Here $\mathcal D_9$ retains the multiples of nine, $\Pi_1$ retains indices $1\bmod3$, and $[3q]$ deletes the multiples of $3$ or $q$. At a fixed level containing the finite correspondences choose the tame functional with value one on $f_\alpha^{[3q]}$, after the noncritical projection to the $\alpha$-refinement of the $f$ packet. Denote the composite by $\lambda_\alpha$. It has value $1/2$ on $f^{[3q]}$. These tests are realized by the old correspondences and normalized dual vectors of the [pointwise diagonal formula](../notes/2026-12-14-a-limit-of-two-trace-free-diagonal-abel-jacobi-values-at-balanced-weights-gives-the-original-inert-fermat-regulator.md). Apply them to the fixed-weight nearly overconvergent form
$$
              \Xi_m=\mathcal L M(h_m,d^{-2m}g_m^{[p]}).
$$
In this expression $d=Q\,d/dQ$ on Fourier expansions. The negative power is the actual inverse Bol exponent for the first differentiated input. Its product has weight two. Membership in the nearly overconvergent space at this point follows directly from [Bertolini, Seveso and Venerucci, §4.7, equation (46)](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf). All finite translates defining the input extractions commute on Fourier expansions with multiplication by the function of the index defining $d^{-2m}$. The old vector can equivalently be translated first and the negative power then applied. The period $\lambda_\alpha\Xi_m$ is a linear combination of the periods of their Theorem A.

For an output shell of index divisible by $p^k$, every retained pair has $A=Na$, $B=Nb$ prime to $p$ since $A+B$ is divisible by $p^k$ and the $g$ input is depleted. Replacing the unsymmetric multiplier $B^{-2m}$ by $(AB)^{-m}$ changes each coefficient by $0\bmod p^k$, since $A\equiv-B$ and $m$ is even. This holds for both indices before $U_q+1$. The complete remaining power on the shell becomes
$$
              b^{2m}\bar a^{2m}(AB)^{-m}=
                         v(\beta)^m,\qquad v(\beta)=b\bar a/(\bar b a),
              \qquad \beta=a+bJ.
$$
Take $(n,3pq)=1$, $k=2t$, $n\equiv1\bmod3$. It follows that modulo $p^{2t}$ the coefficient of $Q^{np^{2t}}$ is $1/18$ times the sum of $\phi(\beta_3^{-1})\xi_q(y)v(\beta)^m$ over all raw norm-$qnp^{2t}$ quaternions primitive at $p$ with off-axis $q$-kernel of slope $y$. Indeed the two theta sums give $1/36$, and $M$ gives $2\phi$ on these indices. In the upper-unit patch $y=-b_1/a_1$, with $C'(-1)=1$. When the upper row vanishes (necessarily the other row is nonzero), left $J$ takes this to the upper-unit patch with lower row zero and preserves $v$. Divide both coordinates by the generator of the common split prime of norm $q$. In this patch all eligible norm-$np^{2t}$ quaternions are exactly the corresponding nonzero upper-coordinate terms in the second, unshifted product. The ratio $b/a$, its power and the upper cubic quotient are unchanged by division. The generator is a unit modulo $3$ and $p$, so preserving divisibility by $3$ and $p$ also preserves the old test. This verifies both patches for the exponentiated kernel as in the [fixed norm-one comparison](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md).

Represent $J$ at $p$ by $x\mapsto j\bar x$, $Nj=-1$. For the true kernel generator put $T=x/\bar x$. The same comparison gives $v(\beta)\equiv-T^2/j^2\bmod p^k$. If $T_*$ is the norm-one coordinate of the chosen ray, the pro-$p$ part of $T/T_*$ equals $\gamma^d$ modulo $p^k$ with $d$ the actual wild label mod $p^{k-1}$. Choose the group generator consistently with this orientation. Take $c_*=-T_*^2/j^2$. The tame Teichmüller part disappears under the power $2m$, so $v(\beta)^m\equiv c_*^mY_m^d\bmod p^k$. Left units give twelve copies. After quotienting by them there are three copies per proper ring class, from the simultaneous right $\mu_6/\{\pm1\}$. Its action on $T$ introduces only a tame factor killed by $2m$, and the cubic character of the old slopes is invariant. These counts give $12\cdot3/18=2$. For the extra Hecke index $n$, factor off the complete norm-$n$ left ideal, including noncyclic correspondences. It preserves both kernels and multiplies the sum of $\phi$ by $a_n(f)$ as in the fixed norm-one comparison. Hence
$$
 a_{np^{2t}}(\Xi_m)\equiv
          2 c_*^m a_n(f)\,T_{\xi,2t-1}(Y_m)\pmod {p^{2t}},             \tag{3}
$$
where $T_{\xi,d}$ is the unnormalized actual toric period polynomial, with exponents lifted to integers. Changing a lift by $p^{2t-1}$ makes no difference to (3). The same formula for an odd primitive depth, up to its complete toric sum at that depth, suffices when the remaining Hecke multiplier is $0$. It only uses the kernel and good-Hecke argument, with the same modulus $p^k$, independent of parity.

## The compact spectral comparison at a single weight

Let $Q_{2t-1}(Y)=\prod_{i=1}^{t-1}\Phi_{p^{2i}}(Y)$. The signed integral construction gives
$$
 T_{\xi,2t-1}(Y)=(-1)^{t-1}Q_{2t-1}(Y)B_\xi(Y-1)
                    \pmod {Y^{p^{2t-1}}-1}
$$
in the completed group algebra. Evaluation at $Y_m$ therefore produces an error in $p^{2t}\mathcal O_{K,p}$. To control the tail of $P_p$, put $u=Y_m^{p^{2i-1}}-1$. It belongs to $p^{2i}\mathcal O_{K,p}$ and
$$
 \Phi_{p^{2i}}(Y_m)/p = ((1+u)^p-1)/(pu)\equiv1\bmod p^{2i}.
$$
This also defines the value at $u=0$. Consequently $P_p(Y_m)-Q_{2t-1}(Y_m)/p^{t-1}\in p^{2t}\mathcal O_{K,p}$. Define $A_m=-(2/p)c_*^m P_p(Y_m)B_\xi(Y_m-1)$. Equation (3) implies for every Fourier index $n\ge1$
$$
        a_n\big(U_p^{2t}(\Xi_m-A_m f^{[3q]})\big)\in p^{2t}\mathcal O_{K,p}.
                                                                            \tag{4}
$$
Indeed if $n=p^{2b}n_0$, apply (3) at $t+b$ and $a_{p^{2b}}(f)=(-p)^b$. For odd $v_p(n)$ and $n\equiv1\bmod3$, the $p$-prime part is $2\bmod3$, hence its good Hecke multiplier $a_{n_0}(f)=0$; the assertion follows from the last observation after (3). The output projection kills indices $2\bmod3$ and multiples of $3q$, as does the indicated old form. The identities $U_p^2f=-pf$ and $B_\xi(0)=0$ are consistent with (4).

For fixed $m$ apply the compact finite-slope decomposition at weight two, as in the [noncritical projection theorem](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md). For $h<h'<1$ away from the spectrum, the high part of the $2t$th iterate is $o(p^{-2th'})$ in a compact Banach model. On the finite-dimensional part through $h'$, finitely many Fourier coefficients jointly give an injection, by finite filtration and the $q$-expansion principle. By (4) the norm of this finite-dimensional part of the iterate is $O(p^{-2th'})$. The inverse $2t$th iterate on slopes $\le h$ costs at most $O(p^{2th})$ by Jordan form. Thus the difference in (4) has no slope below one. In particular $\lambda_\alpha\Xi_m=A_m/2$. This argument fixes $m$ before taking $t$ to infinity. Every later passage in $m$ uses only the resulting scalar expression.

## The four crystalline factors and the two surviving labels

At $p$ both inputs have zero trace and weights $2m+1$. The products of their four Hecke roots are $p^{2m},p^{2m},-p^{2m},-p^{2m}$ since the two nebentypen are inverse. Write $\beta=-\alpha$ for the other root of $f$, so $\beta^2=-p$. With $c=(2+(2m+1)+(2m+1)-2)/2=2m+1$, the four-factor denominator in [Bertolini–Seveso–Venerucci, Theorem A](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf) is $(1-\beta^2/p^2)^2=(1+1/p)^2$. The numerator is $2(1+1/p)N^{2m-1}(2m-1)!$. Here $p\nmid N$, all three Hecke polynomials are separable and the required target slope is $1/2<1$. Apply that theorem to the same tame correspondences and dual tests as in the definition of $\lambda_\alpha$. The resulting evaluation of the genuine global étale class is $2N^{2m-1}(2m-1)!(\lambda_\alpha\Xi_m)/(1+1/p)$, which gives (1).

The tensor of the two CM inductive representations decomposes as the two scalar norm-power lines $\mathrm N^{2m}\otimes(1\oplus\epsilon_K)$ and the induction of $D^{4m}\xi$. This follows on restriction to $G_K$ by multiplying the two conjugate pairs, followed by pairing the resulting characters under the nontrivial automorphism. Tensor with $\operatorname{AI}(D)$ and apply the common central twist. The two scalar labels give two copies of the centered $f$ representation, since $f\otimes\epsilon_K\simeq f$. Both have zero characteristic-zero Bloch–Kato Selmer by $L(f,1)\ne0$ and [Kato, Theorem 14.2(2)](https://www.numdam.org/item/AST_2004__295__117_0/). The other two are the central motives of the weight $4m+2$ and $4m$ forms attached respectively to $D^{4m+1}\xi$ and $D^{4m-1}\xi$; a norm in the latter before centering accounts for the difference of weights.

For the upper character the root number is that of $D\xi$, hence $+1$ for either original marking. Here are the local checks. Unitarize and change the exponent on $D$ by $4m$. The twist $(D/\bar D)^{2m}$ is unramified at all finite places since $6\mid m$. At the ramified prime of $K$ above $3$ its uniformizer value is $1$, since $\delta/\bar\delta=-1$ and the unit factors have been killed. At $q$ the two local changes in the root numbers cancel: their unramified twisting characters on rational uniformizers are reciprocal and their conductor exponents are equal. All other good finite places have conductor and different exponents zero. At infinity the root-number change is $i^{4m}=1$. For the lower character make the same comparison beginning at the unitary avatar of $\bar D\xi$; its $L$-function is that of $D\xi^{-1}$, of sign $+1$. The finite check is unchanged. The archimedean exponent changes from $-1$ to $4m-1>0$; its epsilon factor changes by $i^{|4m-1|-|-1|}=-1$. The two base signs can equivalently be obtained from the fixed original analytic rank two and analytic rank zero. All conductor norms here are bounded independently of $m$.

[Greenberg's Theorem 1](https://doi.org/10.1007/BF01388657) on Hecke characters with bounded conductor gives $L(D^{4m+1}\xi,2m+1)\ne0$ for all sufficiently large $m$, since the upper sign does not force a zero. Kato's same theorem then eliminates the upper global rational Selmer summand. The lower summand may be written as the induction of $D^{4m-1}\xi\,\mathrm N^{1-2m}$ in elliptic normalization. Conjugating the inducing character gives precisely (2). These are assertions about the global eigenpacket of the class, before localization, with the tame multiplicity spaces retained.

Finally [Burungale, He, Kobayashi and Ota, Theorem 1.5](https://arxiv.org/abs/2408.13932) gives nonzero positive-sign Rubin functions for the two original CM twists. The signed definite norm identity (4) of the cited first-moment theorem, with its nonzero passive factors, therefore gives $B_\xi\ne0$ for both markings. By Weierstrass preparation a nonzero bounded series over this discretely valued coefficient ring has only finitely many zeros in the open unit disk. The points $Y_m$ are distinct. This proves the stated nonvanishing of the evaluations and, after the global elimination above, of the lower classes. Write $e_\xi=\operatorname{ord}_{X=0}B_\xi$ and $b_\xi=[X^{e_\xi}]B_\xi$. The two markings have the same $e_\xi$ by the signed norm identity, since inversion preserves order. At each fixed $p$, for every admissible $m$ with $v_p(m)$ sufficiently large the exact logarithmic valuation is
$$
 v_p\!\left(\frac{Z^{\rm et}_{\alpha,\xi}(m)}
                 {N^{2m-1}(2m-1)!}\right)
      =v_p(b_\xi)+e_\xi(1+v_p(m)).
$$
The equality uses $v_p(\log_p\gamma)=1$. In particular $e_\xi=1$ suffices for the original usual primary group to be finite by signed Selmer control. Positive-weight nonzero classes are compatible with every $e_\xi\ge1$. The two-dimensional sign-minus motives in (2) change their archimedean type at the endpoint, and no compatibility of their undeformed Bloch–Kato lattices across $m=0$ has been used.
