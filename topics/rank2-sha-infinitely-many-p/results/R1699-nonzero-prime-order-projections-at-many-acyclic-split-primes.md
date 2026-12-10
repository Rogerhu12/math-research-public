# R1699 — Nonzero prime-order projections at many acyclic split primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md)。以下保留全部证明正文。

# Many split acyclic conductors with nonzero prime-order traces and a middle derivative

Let $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$ and use the fixed marked CM center $x$, curve $X$ and map $f:X\to E$ for $E:y^2=x^3+225$ of [the class number one construction](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Fix a reduced class $b\bmod d$ forcing splitting in $F$ and inertia in $K$, for example $b=23,d=33$. For all large $Y$ there are $\gg_d Y/\log Y$ pairs of primes
$$
            q\le Y,\qquad q\equiv b\bmod d,\qquad
            q-1=gp,\qquad Y^{.67}<p\le Y^{1-\epsilon_d}
$$
with the following properties. Each retained $p$ occurs with at least $Y^{\epsilon_d/2}$ different $q$, and $\gg_d Y^{.67}/\log Y$ distinct study primes occur. Every $q$ is acyclic for $E[p]$ over both places above $q$. Let $D_q/F$ be its degree-$p$ ring class field quotient and $R_q$ the full trace to $D_q$ of the image of a downward neighbor of $x$. Put $P_q=\ker N$ on $E(D_q)\otimes\mathbf Z_p$, $z=\sigma-1$ for a generator over $F$. Then
$$
         R_q\text{ is nontorsion},\qquad
         b_q=\max\{h:R_q\in z^hP_q\}<\frac{p-1}{2},\qquad
       \sum_{j=0}^{p-1}{j\choose (p-1)/2}\sigma^j R_q\ne0
                       \quad\text{in }E(D_q)/p.                      \tag{1}
$$
By [simultaneous square divisibility](../notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md), if $\gamma_p\equiv0\bmod p$ these nonzero traces all satisfy $b_q\ge2$. We will not assume primitivity of any split obstruction in the proof of (1).

## Coprime residue classes

Apply the argument with [the published bounds for general moduli](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md) to the prime factorization of $q-1$. We detail the residue issue. For a prime factor $r\nmid d$ one uses the class $b_r\bmod dr$ with reductions $b$ modulo $d$ and $1$ modulo $r$. The average upper bounds used there hold for all reduced residues on each nonexceptional integer modulus, see [Konyagin, Pomerance and Shparlinski, (3.7) and the proof of Lemma 3.3](https://doi.org/10.4153/CJM-2010-020-4). Thus the changing residue makes no difference. The total sum of $\log(q-1)$ over the progression is $(1+o(1))Y/\varphi(d)$. The contribution of higher powers of primes is $o(Y)$ by Brun–Titchmarsh for powers up to $\sqrt Y$ and the integer count above it, using $\sum_{r^j>\sqrt Y,\,j\ge2}(\log r)/r^j=o(1)$ for primes $r$. The fixed factors of $d$ cost $o(Y)$ as well. Bombieri–Vinogradov for the moduli $dr$ gives at most $(1/2+o(1))Y/\varphi(d)$ from primes up to $\sqrt Y/\log^B Y$ for a sufficiently large fixed $B$, with the strip up to $\sqrt Y$ negligible by Brun–Titchmarsh. Above this and through $Y^{.67}$ the same upper integral as in the cited proof costs strictly less than $.5Y/\varphi(d)$. This leaves a positive proportion with the unique indicated large factor. At the far end the same dimension-two sieve applies to $n(gn+1)$, with exactly the same local counts. Deleting small fibers as there proves both multiplicity assertions, also after any further $o(Y/\log Y)$ deletions. Since $a_q=0$ one has $\#E(\mathbf F_q)=q+1\equiv2\bmod p$. The split local cohomology is therefore zero by local duality and the Euler characteristic.

## The projected logarithm in the ordinary source disk

Use [the fixed horizontal sequence](../notes/2026-12-10-the-exact-order-p-heegner-trace-of-a-fixed-class-number-one-cm-point-on-the-shifted-prime-pairs.md) at the *same* marked center. In a projective de Rham coordinate $Z$ on the two CM lines write $G=\sum_{i\ge1}H_i Z^i$, $dG=f^*\omega_E$, $G(x)=0$. There exists a fixed $c_0\ge1$ with $H_{c_0g}\ne0$ for every $g\ge1$ and these coefficients have absolute logarithmic height $O(g\log(2g))$ in a fixed field. The proof there uses the half-turn exclusion at $11$ followed by ordinary interpolation. This assertion is independent of the auxiliary prime. Remove $O(Y^{.66}\log(2Y))$ primes to ensure $H_{c_0g}$ is a unit at every embedding above the relevant $q$, by summing the numerator and denominator bounds over $g\le Y^{.33}$.

At $q$ the marked source has ordinary reduction and is its canonical lift. Use its multiplicative Serre–Tate parameter $1+T$ with chosen bases over the unramified completion. The two horizontal isogenies return to the same center since $F$ has class number one and its ideal generators preserve the odd and Cartan markings. In the vertical family of isogenies with étale special kernel the target parameter has $q$th power equal to the source parameter, up to a unit power on the source. Indeed the maps on the two relevant étale Tate modules of the isogeny and its dual are $q$ times a unit and a unit respectively, and Serre–Tate functoriality equates the two corresponding pairings. At the canonical source the parameters are the $q$th roots of unity, the identity giving the horizontal étale return. This is also the ordinary branch computation in the fixed horizontal sequence. Thus the downward orbit consists exactly of $T_t=\zeta_q^{[t]}-1$ for $t\in\mathbf F_q^\times$, using Teichmüller lifts. These parameters are conjugate under the entire tame inertia quotient of order $e=q-1$. They give the ring class action up to a choice of generator, since the $q-1$ downward neighbors form its free orbit. This uses the two split CM axes, with the diagonal scalars removed. There is no further stabilizer since the units of $\mathcal O_F$ are scalar.

For $t$ a Teichmüller unit set $[t]_*T=(1+T)^{[t]}-1$ and take the integral coordinate
$$
                     u(T)=e^{-1}\sum_t[t]^{-1}[t]_*T .
$$
Its linear coefficient is one, and $u(T_t)=[t]u(T_1)$. Write $u_0=u(T_1)$, so $u_0^e=q\eta$ for an unramified unit $\eta$. As a characteristic zero germ $Z=c_q\log(1+T)$, by the horizontal endomorphism argument in the fixed horizontal sequence. The scalar $c_q$ is a unit. Indeed the fixed CM basis is integral with independent reductions outside a fixed set and Kodaira–Spencer gives the nonvanishing tangent for the smooth marked disk, on which $T$ is an integral parameter. Hence
$$
              Z=c_q u+O(u^{e+1})
$$
formally, by comparing the Teichmüller actions. We only use low coefficients of this identity. Substitution of torsion parameters into a composite through the formal logarithm is not required.

Write $G=\sum d_i u^i$ in the integral parameter. One has $i d_i$ integral by the differential, and this series actually evaluates the elliptic logarithm on the neighborhood of the zero image of the center. Take $m=c_0 g$, so $2\le m<e/2$ for large pairs. One obtains
$$
  \frac{1}{e u_0^m}\sum_t[t]^{-m}\log_E f(x_{q,t})
          = \sum_{j\ge0} d_{m+je}(q\eta)^j
          \equiv c_q^m H_m\pmod q.
$$
For $j=1$ the denominator $m+q-1$ is a unit since $m\ge2$ and $m<e/2$. For $j\ge2$ one has $m+je<q^j$ and the omitted terms vanish modulo $q$. The right hand side is a unit. The Fourier character has order exactly $p$ since $m=c_0g$ and $p>c_0$. Its sum factors through the trace to $D_q$, proving nontorsion there.

## Uniformizer content

The norm is zero by the Hecke relation and the two horizontal returns to $x$ with $f(x)=0$. The bound $\widehat h(R_q)\ll g^2\log(2q)$ follows from the fixed maps and isogeny height comparison in [the middle-derivative proof](../notes/2026-12-10-a-nonzero-middle-cyclic-derivative-and-the-simultaneous-lattice-of-the-prime-order-heegner-traces.md). Its quadratic Gauss sum acts with uniformizer order $(p-1)/2$ and scales the squared norm for the height pairing by $p$. Consequently $b_q\ge(p-1)/2$ would give a nontorsion point in $E(D_q)$ of height $\ll g^2\log(2q)/p=o(1)$, by multiplying by the adjoint Gauss sum and dividing by $p$. The same lower bound over $F^{\rm ab}$ used there rules this out. Finally on the free cyclotomic lattice the binomial cyclic operator of index $h$, $1\le h<p$, has order $p-1-h$, and $P_q$ is $p$-saturated by the norm equation. This proves (1). The estimate distinguishes nonvanishing of a high derivative from a nonzero original first derivative.
