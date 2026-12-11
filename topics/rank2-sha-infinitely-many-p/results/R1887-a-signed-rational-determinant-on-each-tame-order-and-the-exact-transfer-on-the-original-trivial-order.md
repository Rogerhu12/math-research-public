# R1887 — A signed rational determinant on each tame order and the exact transfer on the original trivial order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-signed-rational-determinant-on-each-tame-order-and-the-exact-transfer-on-the-original-trivial-order.md)。以下保留全部证明正文。

# A signed rational determinant on each tame order and the exact transfer on the original trivial order

Keep the primitive marked ray, its Fourier sums $g_n(\chi),h_n(\chi)$ and the two local Mellin degrees of [the primitive determinant](../notes/2026-12-11-the-primitive-character-determinant-of-the-marked-inverse-at-both-study-places-and-every-fixed-external-place.md). Thus $q=\lambda\bar\lambda$, $m=(q-1)/6$, the polar residue at the negative of the old marking $b\Omega/90$ is $\rho(b)/90$, and $b_\lambda=\lambda/\rho(\lambda)$. For a divisor $t$ of $m$, take exactly the primitive characters with tame part of order $t$. Their number is $e_{n,t}=\varphi(t)\varphi(q^{n-1})$ for $n\ge2$. Let $U_{n,t},V_{n,t}$ be their products for $g,h$ respectively. Then
$$
 r_{n,t}=\frac{U_{n,t}}{b_\lambda^{\,n e_{n,t}/2}}\in\mathbf Q,
 \qquad
 U_{n,t}=
  \begin{cases}
      q^3 V_{n,t},&t=1,\\
      V_{n,t},&t>1.
  \end{cases}                                                       \tag{1}
$$
They are nonzero for all sufficiently high $n$ at each fixed $q$. In particular only the trivial tame order pays the three factors $q$ of the genuine inverse.

## Central phase at the old marking

Choose $P_n=\Omega/\lambda^n$, with the fixed purely imaginary complex generator $\Omega$. Write $\Psi((a))=\rho(a)\bar a$ on ideals prime to $90$. This is well-defined because $\rho(\zeta)=\zeta$ on the six rotations. It is the physical conjugate CM Hecke character of the coefficient-$225$ curve and satisfies $\Psi(\bar{\mathfrak a})=\overline{\Psi(\mathfrak a)}$. Extend $\chi$, trivial on those rotations, to ideals prime to $\lambda$ by the residue of a generator. With the normalization above one has
$$
                   g_n(\chi)= \frac{b_\lambda^n}{\Omega}
                        \chi(90)^{-1} L(\Psi\chi,1).                 \tag{2}
$$
Indeed the sum of $\rho(b)Z(z+b\Omega/90)/90$ has the same polar parts as $G$, where $Z$ is the reduced Weierstrass zeta function. Since $\sum_b\rho(b)=0$ this is elliptic, so the difference is constant and drops out of every character used here. In the absolutely convergent deformed Eisenstein sum use the parameter $a=90\lambda^n w+\lambda^n b+90u$ with $w\in\mathcal O_K$. The finite sum over $b,u$ supplies $\rho(\lambda)^{-n}\chi(90)^{-1}\rho(a)\chi(a)$. At the reduced-zeta value the lattice summand is $1/a$ and its scaling is $90\lambda^n/\Omega$. The omitted $1/6$ on replacing the quotient by full primitive residues is exactly offset by the six generators of each ideal. These identities are first obtained with the common norm power in the absolutely convergent region, and then by continuation to the same reduced-zeta value on both sides. Primitivity at the full old modulus and conductor $\lambda^n$ gives the primitive $L$-function. Any other primitive marking multiplies (2) by a root-of-unity character and leaves its inverse-character product unchanged.

Put $\Phi=\Psi/\sqrt{\mathrm N}$. This is unitary and its completed $L$-function has real coefficients under conjugation of ideals. Its root number $w_0$ has $w_0^2=1$. For a primitive $\chi$ as above the product of the two central root numbers is
$$
               w(\Phi\chi)w(\Phi\chi^{-1})=\Phi(\lambda)^{2n},
 \qquad \Phi(\lambda)=\rho(\lambda)\bar\lambda/\sqrt q.             \tag{3}
$$
At all places outside $\lambda$ the two twists are unramified, or trivial at infinity. Their unramified character factors at the old conductor and the different have opposite exponents and cancel, leaving the square of the original factor. At $\lambda$ the original character is unramified and the additive different exponent is zero. The conductor-$n$ root number of its twist is the normalized finite Gauss sum times the $n$th power of the original unitary uniformizer value, with a possible reciprocal-pair choice of additive root. The two inverse unit characters have normalized Gauss product $\chi(-1)=1$. Any values of the finite character and its inverse on the chosen uniformizer likewise cancel. These local equalities give $w_0^2\Phi(\lambda)^{2n}$ and prove (3). For the explicit one-dimensional factor and its unramified twist see Daigle and Flach, *On the local Tamagawa number conjecture for Tate motives over tamely ramified fields*, §2.2(a),(c), in geometric reciprocity normalization. [Published local formula](https://msp.org/ant/2016/10-6/ant-v10-n6-p04-p.pdf#page=12)

At the centre the two archimedean gamma factors are real and identical. The functional equation therefore relates each complex central value to its ordinary complex conjugate by its root number. In (2) the finite factors $\chi(90)^{-1}$ cancel pairwise and $\Omega^2$ is real. Since $\Phi(\lambda)=\bar b_\lambda/\sqrt q$, (3) yields
$$
  \frac{g_n(\chi)g_n(\chi^{-1})}{b_\lambda^n}\in\mathbf R .        \tag{4}
$$
In fact this number belongs to the maximal real subfield of the field of the character values. Over $K(\chi)$ a Galois automorphism translates the primitive marking; the two character factors cancel. An automorphism of $K(\chi)$ fixing $K$ and inverting all character values also fixes the product. Such inversion exists because the sifted conductor has $3\nmid M_n$ and $K$ is the quadratic field of conductor $3$. The intersection of the fixed field $K\mathbf Q(\chi)^+$ with $\mathbf R$ is $\mathbf Q(\chi)^+$. Thus (4) is real independently of possible moving prime factors.

The collection of characters of exact order $tq^{n-1}$ is Galois-stable. It pairs by inversion without fixed points. Multiplying (4) proves the first assertion of (1), since its numerator already descends to $K$. Multiplication of the three factors $\chi(a)^{-1}-1$ over this same collection gives $\Phi_{tq^{n-1}}(1)^3$, with positive sign since the cardinality is even. The cyclotomic polynomial value is $q$ for $t=1$ and $1$ for $t>1$.

## The rational integer with its exact fixed factors removed

For each fixed $t$ and fixed sufficiently large $q$, when $n$ is large the two nonnegative sums coincide:
$$
 \kappa_t=\sum_{\operatorname{ord}(\theta)=t} k_\theta^+
          =\sum_{\operatorname{ord}(\theta)=t} k_\theta^-
          =v_q(r_{n,t}).                                             \tag{5}
$$
Indeed $\lambda$ contributes $n e_{n,t}/2$ from the paired connected Gauss sums, while the opposite place contributes no such power. Division by $b_\lambda^{n e_{n,t}/2}$ removes that contribution, and the rational number has equal valuations at the resulting two places. Formula (4) gives the same equality for each inverse pair of tame characters, identifying the two local embeddings by complex conjugation. In particular $k_1^+=k_1^-$ for the specified trivial character.

Let $S_0$ be the fixed finite set of rational old vertical primes. At its places normalize $v_\ell(\ell)=1$ and let $\gamma_\ell=v_\ell(c_v)$ be the vertical normalization of the marked rational function there. If two places over $\ell$ occur, the values coincide by the rational descent and the fixed-place unit formula for each primitive resolvent on both sides. For all sufficiently high $n$,
$$
      A_{n,t}=q^{-\kappa_t}\,r_{n,t}
                     \prod_{\ell\in S_0}\ell^{\,e_{n,t}\gamma_\ell}
                        \quad\in\mathbf Z\setminus\{0\}.             \tag{6}
$$
Indeed $v_\ell(r_{n,t})=-e_{n,t}\gamma_\ell$ at those places, including integrality of the exponent even when the potential-good model uses a ramified extension. Every fixed other prime $\ell\ne q$ eventually has valuation zero in (6). At all good exterior places the Fourier sums are integral, so no additional denominator is introduced. The integer in (6) has the same moving ideal as the corresponding product for the actual inverse in (1). In particular this applies to the one original order $t=1$ without contributions from the other tame orders.

One precise test across consecutive levels follows. If $A_{n,t}=\pm1$ for all sufficiently high $n$, then for all such $n$
$$
       r_{n+1,t}^{\,2}=q^{\,2(1-q)\kappa_t}\,r_{n,t}^{\,2q}.         \tag{7}
$$
The fixed old powers cancel since $e_{n+1,t}=q e_{n,t}$. Conversely (7) at all sufficiently high levels implies $|A_{n+1,t}|=|A_{n,t}|^q$. Any prime of one such $A_{n,t}$ would then recur forever, contrary to the eventual exclusion at each fixed place. Thus (7) is equivalent to the eventual absence of moving factors. The real phase in (4) holds on both sides of this alternative. The absolute value condition in (6), and a bound on the single degree $\kappa_1$ as the study prime varies, remain genuine arithmetic questions.
