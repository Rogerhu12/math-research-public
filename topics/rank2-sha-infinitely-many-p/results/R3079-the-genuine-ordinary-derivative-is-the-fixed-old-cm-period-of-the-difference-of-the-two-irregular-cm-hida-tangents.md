# R3079 — The genuine ordinary derivative is the fixed old CM period of the difference of the two irregular CM Hida tangents

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-genuine-ordinary-derivative-is-the-fixed-old-cm-period-of-the-difference-of-the-two-irregular-cm-hida-tangents.md)。以下保留全部证明正文。

# The genuine ordinary derivative is the fixed old CM period of the difference of the two irregular CM Hida tangents

Let $A,B,C$ be the curves $y^2=x^3+D$ for $D=225,2025,25$, respectively. Write $\psi=\psi_B$, $\mu=\psi/\sqrt{\mathrm N}$ and let $\Omega$ be the finite cubic character of $K=\mathbf Q(\sqrt{-3})$ for which $\mu\Omega=\mu_A$ and $\mu\Omega^{-1}=\mu_C$. Use the original Artin input $g=\theta(\Omega)=\theta(\Omega^{-1})$. We work at the sufficiently large split ordinary primes $p=\pi\bar\pi$ on the strong old ray, with $\pi$ at the connected prime and $\pi,\bar\pi$ acting trivially on the full old markings. The old toric Artin row on the common old modular curve is $F_B=\sum_r c_r A_rg$, where $A_r$ are the original old isogeny pullbacks of degrees $d_r$ with the differential transported by pullback. Write $P$ for the original fixed marked CM source with its ordinary Igusa trivialization. The old toric coefficients $c_r$ include the fixed weight-one normalizations. For any ordinary form $f$ of fixed weight one put $\mathcal P_B(f)=\sum_r c_r(A_rf)(P)$.

Take the ordinary CM Hida families through $g^{\rm ord}$ with finite ideal characters $\Omega$ and $\Omega^{-1}$, working in the same CM type. Their normalized weight parameter is $1+s$ with principal-unit exponent $s$. Set
$$
       h_p=\left.\frac{d}{ds}
                      (g_{+,s}^{\rm ord}-g_{-,s}^{\rm ord})\right|_{s=0}.
$$
Then the native logarithmic moment of the fixed old Artin row, with the full-width Fourier normalization, is
$$
       \int_{\mathbf Z_p^\times}\log_p\langle x\rangle\,d\mu_{F_B}(x)
                  =(1-1/\bar\pi)\,\mathcal P_B(h_p).                    \tag{1}
$$
In particular $\Sha(A/\mathbf Q)[p^\infty]$ is finite exactly when this **undepleted fixed-weight generalized eigenform** has nonzero original old CM period. The logarithmic moment and its equivalence with the usual-primary finiteness criterion are those of [the ordinary fixed old Artin row](../notes/2026-12-13-the-original-ordinary-wild-derivative-is-the-weight-derivative-of-the-same-fixed-old-artin-cm-form-that-reads-the-tame-spectrum.md). The identity below separates the two CM families despite their identical weight-one specialization.

## The two tangents

Fix the embedding of $K$ at $\pi$. For ideals prime to $p$ the analytic character used for the weight exponent is $\langle\alpha\rangle$ for a generator $\alpha$ of the ideal. This is independent of its generator since the units of $K$ are roots of unity. Away from the conductor of $\psi$ it is also $\langle\psi(\mathfrak a)\rangle$. At positive integers $s$ divisible by $p-1$ and the fixed finite-character exponents it gives the usual power $\psi^s$, extended primitively across any disappeared tame conductor. The two ordinary families omit ideals divisible by the connected prime above $p$. Their $U_p$ eigenvalues are the same analytic function $\langle\bar\pi\rangle^s$, since both cubic characters are trivial above $p$. At zero their forms agree even at the powers of $p$. These are the two CM families at the split irregular weight-one point in [Betina and Dimitrov, sections 3 and 4](https://www.numdam.org/articles/10.5802/jtnb.1176/).

The difference of their first derivatives has weight one since the two weight transformation terms on the common specialization cancel. It is an ordinary generalized Hecke eigenform and $U_ph_p=h_p$. On indices $n$ prime to $p$, renaming an ideal by its conjugate in the second sum gives its explicit coefficient
$$
        \sum_{\mathrm N\mathfrak a=n}\Omega(\mathfrak a)
                         \log_p(\alpha_{\mathfrak a}/
                                            \bar\alpha_{\mathfrak a}),    \tag{2}
$$
with the usual omission of ideals not prime to the cubic conductor. The **sum** of the same two derivatives on these indices instead has coefficient $a_n(g)\log_p n$, since $\alpha_{\mathfrak a}\bar\alpha_{\mathfrak a}=n$. A bracket $[p]$ below denotes deletion of every Fourier index divisible by $p$. In particular the sum of the two depleted tangents agrees, as an ordinary Igusa function, with the rational-index logarithmic twist of the original $g$. This follows from its expansion on the corresponding multiplicative component.

## Transporting the weight through the original finite test

For an old isogeny pullback with degree $d$ one has
$$
                 \theta^n A f=d^{-n}A\theta^n f.                        \tag{3}
$$
Here $\theta$ has the width-one intrinsic normalization and both sides use the transported differential in the output weight. Indeed the geometric pullback is $d^{k/2}$ times the determinant-normalized slash at weight $k$. The Maass–Shimura operator commutes with that slash. Its output weight after $n$ applications is $k+2n$, giving the stated power of $d$. At ordinary CM evaluations the ordinary operator uses the same algebraic CM splitting of de Rham cohomology, so the formula applies there in the Igusa differential. The CM comparison is [Bertolini, Darmon and Prasanna, Proposition 1.12](https://dept.math.lsa.umich.edu/~kartikp/research/BDP1.pdf). Depletion commutes with these prime-to-$p$ pullbacks, either on ordinary components by the canonical isogeny or by passage to the limit in (3).

For the full old width $m$ the rational-index operator on $F_B$ is $m\theta$. Interpolating (3) along positive exponents divisible by $p-1$ gives the factor $\langle m/d_r\rangle^s$ when transferring this rational-index family from $A_rg$ to the width-one form $g$. The interpolation follows from the bounded ordinary differential moments in the cited old-row construction. In particular the term from $\log_p m$ after summing is $\log_p(m)F_B^{[p]}(P)=0$. Introduce the two analytic functions
$$
       H_\pm(s)=\sum_r c_r\langle d_r\rangle^{-s/2}
                         (A_rg_{\pm,s}^{[p]})(P).
$$
Both have zero constant term by the old Artin augmentation. By (2), its plus-sign counterpart for the sum of the two tangents, and (3), the logarithmic moment on the left of (1) is $H_+'(0)+H_-'(0)$. Indeed differentiating the two half-degree factors gives the one whole correction $-\sum_r c_r\log_p(d_r)(A_rg^{[p]})(P)$.

## One complete branch has zero period

Use positive integers $s$ divisible by $2(p-1)$ and by twice the exponents of all the old finite characters. The weight on the split compact real torus is now $1+s$. At the finite places the original character sum, after multiplying the geometric pullback by $d_r^{-s/2}$, is the same fixed determinant-normalized toric test against $\mu^{1+s}$. We give the comparison explicitly. Represent the original test by its finite toric average, including any fixed old translates used for the vector. Since $K$ has class number one, the finite idele representatives for the torus modulo the archimedean group and rational points can be taken in $\widehat{\mathcal O}_K^\times$. The restriction of $\mu$ to these units is a finite ray character, so raising its exponent from one to $1+s$ keeps each of its finite coefficients unchanged. The holomorphic type at infinity changes from one to $1+s$ on both sides of the pairing. For each representing finite matrix the conversion from determinant-normalized action to geometric pullback contributes $d_r^{(1+s)/2}$ in place of $d_r^{1/2}$, precisely the change undone by $d_r^{-s/2}$. This calculation also applies to a fixed linear combination of old translated tests. The choice of complex or Igusa frame at the one common source contributes only a common period factor to the classical comparison. At $p$ the depleted classical form is a combination of the old vector and its canonical degeneracies of degrees $p,p^2$. Each of the marked canonical subgroups is preserved by the local compact split torus. Thus its units introduce no additional class representatives. In particular this finite sum is an actual toric period of a vector in the classical automorphic representation at each indicated weight.

For the minus branch the two unitary base-change characters before the toric twist are $\Omega^{-1}\mu^s$ and $\Omega\mu^{-s}$. After the twist they are $\mu_C\mu^{2s}$ and $\mu_A$. The second has central value $L(\psi_A,1)=0$. The toric period formula therefore makes the entire period zero at each of these positive weights, for the depleted vector as well. This is the vanishing direction of the same Waldspurger formula used for [the original one-sided Artin period](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md). The chosen weights accumulate at zero $p$-adically, so $H_-$ vanishes identically near zero.

It follows that the logarithmic moment is $H_+'(0)-H_-'(0)$. The degree corrections cancel term by term in this difference since the two zero-weight specializations agree. Thus the result is $\mathcal P_B(h_p^{[p]})$. For $U_ph_p=h_p$ the exact deletion is $h_p^{[p]}=(1-V_p)h_p$. In the canonical quotient the normalized degeneracy at the marked CM source scales the weight-one Igusa differential evaluation by $\pi/p=1/\bar\pi$. This follows from identification of the quotient isogeny with $[\pi]$, the factor $p^{-1}$ in the normalized transported pullback, and triviality on the old marking. Equivalently the resulting Igusa frames differ by the corresponding $p$-adic unit, and the fixed-weight transformation law applies to any ordinary weight-one form. This identification commutes with each prime-to-$p$ old isogeny in the toric sum. It proves (1). The factor is a unit on the strong ray after the old exclusion, as verified in the ordinary fixed-old-row note.

For a good split rational prime $\ell\ne p$, differentiation of the Hecke eigenrelations gives
$$
 (T_\ell-a_\ell(g))h_p=
 (\Omega(\mathfrak l)-\Omega(\bar{\mathfrak l}))
        \log_p(\alpha_{\mathfrak l}/\bar\alpha_{\mathfrak l})\,g^{\rm ord}.
$$
This scalar is nonzero for every such $\ell$ with nontrivial cubic class. The quotient of the two generators is a $p$-adic unit of infinite order, since its valuations at the two primes above $\ell$ are opposite and nonzero. Thus the generalized form itself is nonzero at every study prime in the family. The remaining question for the original curve is nonvanishing of its specified old CM period at infinitely many of these primes.
