# The division-algebra packet, the fixed differential, and the first divided CM error

**已证明（2026-11-30）。** 在原 proper 射线上，对同一 $h_1$ 另取真实 $B_{p,\infty}$ 表示、同一 2/137 测试，构造完整的下一位整读者。原判据仍是同一 $u_1$ 的一次可除，并未以不同表示的未知整周期代换。

The ratio and its unconditional $u_1\in p\mathbf Z_p$ come from [the original two squares](R1082-decorated-central-windings-and-two-original-square-roots.md) and [the reciprocal parameters for the same actual form](R1082-reciprocal-fixed-parameters-for-the-two-original-half-integral-maps.md). Source checkpoint: 687847159c7f1d6960e5add9c98bf83ac85e736e4dd649525606f4445ef2762c. The root reading checks the new type in Sirolli–Tornaría, Serre's actual supersingular correspondence, the crystalline weight exclusion, and the two structural ramified liftings. The Gross–Zagier chapter reference for those liftings is corrected below.

Let $h=h_1$ be the physical weight-four newform of level $32p$ with $W_{32}=W_p=-1$. Normalize the good Brandt correspondence by the weight-zero central action on $\mathrm{Sym}^2\det^{-1}$. Its eigenvalue away from $2p$ is $a_j(h)/j$, reducing to $a_j(E_1)$ at the chosen $\mathbf Q_p$-place. Take the large-prime ray of the rational two-square test, $p\equiv67\bmod168$, $(137/p)=1$; omit fixed primes of isogeny, differential normalization, and tame stabilizer denominators. Write $u_1$ for the squared-ratio normalization of the reciprocal-packet proof, so its square is $137^{3/2}L(h\otimes\chi_{137},2)/L(h,2)$ in the fixed algebraic interpretation of that proof. Its denominator is nonzero. The original sufficient criterion on this ray is $v_p(u_1)=1$, and original badness implies $v_p(u_1)\ge2$. We give an integral test on the supersingular points of the fixed curve $X_0(32)$.

### Switching the quaternion algebra

Use $B'=B_{p,\infty}$, the Eichler order of level 32 in it, maximal at $p$, and the Sirolli–Tornaría type $(\delta_\infty,\delta_2,\delta_p)=(-,+,-)$. The sign condition (9.1) holds. The two parameters $l=1,137$ satisfy $\mathrm H_l$ since the Eichler invariants at $2,p$ are $+1,-1$, and 137 is a square in both local fields. For $\mathrm H_\chi$ use the genuine odd character at 2 of conductor 4, $\chi_{-4}$, with no $p$ type-II weight. At 137 the second map has the full type-I test and the factor $\chi^{137}(\operatorname{nrd}x)$ of (4.13) on its ideal representative. These weights enter the very same Jacquet–Langlands newvector $\Phi$ on both sides. Let $g_l'(D)$ denote their degree-one harmonic coefficients at an allowed negative fundamental $D$. Fix the degree-one harmonic normalization to be evaluation by $Y\mapsto\operatorname{Trd}(\Phi Y)$ on the traceless element $Y=2y-\operatorname{tr}(y)$ in the ternary sum, so $Y^2=lD$. This is one common rational identification of the adjoint coefficient with its harmonic dual. Changing its constant rescales both maps. Theorem B in [Sirolli–Tornaría, §§4–6 and 9](https://arxiv.org/pdf/2107.04483) gives
$$
                  g_{137}'(D)^2=u_1^2\,g_1'(D)^2.
$$
The equality uses the real coefficient conventions of the two-square construction. It also holds when a common varying central factor vanishes. Both $2^{\omega(D,N)}$ and the quaternionic norm are the same. No comparison of integral periods between $B'$ and $B_{2,\infty}$ has been made. Here $v_p(D)=1$ is allowed since $\delta_p=\epsilon_h(p)=-1$. A family of examples is $D=-5p$, which is fundamental and $1\bmod8$.

### The first coefficient of the actual quaternionic section

Via the definite double coset description, write a vertex as a supersingular elliptic curve $A$ with the given cyclic subgroup of order 32. Use the canonical model over $k=\mathbf F_{p^2}$ with $p^2$-Frobenius $[-p]$. The scalar Frobenius preserves the tame subgroup and all endomorphisms. All the degree-$j$ isogenies can be taken over $k$ between canonical models. The prime-to-$p$ isogeny description and change of differential in this model are those of [Serre, letter to Tate, §§1–3](https://aghitza.github.io/publications/translation-serre-letter-tate.pdf). At each vertex choose the integral lattice $L_A=\mathrm{End}(A)_p^{\operatorname{tr}=0}$. All identifications along prime-to-$p$ isogenies are by conjugation. The rational adjoint realizes the coefficient of $\Phi$ and is defined over the physical place. Multiply by a scalar there so $\Phi(A)$ lies in $L_A$ at every vertex, and at least one value is primitive. Stabilizer masses are retained in the theta coefficients.

The linear coefficient of $\Phi(A)$ on the tangent of $A$ is its image in the residue field of the maximal division order. It is invariant under differential scaling. Its vertex array therefore belongs to the scalar quaternionic Hecke module over $k$, with the eigenvalues $a_j(E_1)$. This scalar eigensystem does not occur there. Indeed the finite characteristic-zero scalar Brandt module lifts its mod-$p$ system (take the finite integral Hecke algebra and a characteristic-zero point over a localized maximal ideal, using the torsion-free finite module of vertex functions). A non-Eisenstein lift would be a weight-two eigenform with Steinberg unramified twist at $p$. Such a form is ordinary at $p$ and has reducible residual local semisimplification, while $E_1[p]$ has irreducible niveau-two inertia at these primes. Norm characters are Eisenstein. Hence each $\Phi(A)$ lies in the radical of the local maximal order. In a presentation $\mathcal O_D=\mathcal O_{\mathbf Q_{p^2}}\oplus\mathcal O_{\mathbf Q_{p^2}}\Pi$, $\Pi^2=p$, it has shape $pA_0+B\Pi$. The residue of $B$ is nonzero somewhere, by the primitive normalization. In particular every $\operatorname{Trd}(\Phi Y)$ for integral $Y$ is divisible by $p$.

For a radical element $Z$ and a $k$-rational parameter $T$ with $dT=\omega$ at the origin, put $b_\omega(Z)=[T^p]Z(T)$. The definition also applies to completed endomorphisms by continuity in the formal group. A change of parameter with the same derivative has no effect. A change $\omega\mapsto u\omega$, $u\in k^\times$, multiplies $b_\omega$ by $u^{1-p}$. It vanishes exactly on the square of the radical. On isogenies with $\phi^*\omega'=\omega$ it transports unchanged. Write $b=b_\omega(\Phi(A))$. Its $p$-th power, considered on the canonical frames, is a section of weight $1-p$ since $u^{p^2}=u$. It is nonzero somewhere.

Let $\mathcal H$ be the ordinary weight $p-1$ Hasse invariant, fixed by the Verschiebung pullback convention. Along its simple supersingular divisor let $\mathcal H'=\mathrm{KS}^{-1}(d\mathcal H)$, a nonvanishing section of weight $p+1$. Its differential on its zero locus is independent of any lift of the weight frame. For a degree-$j$ prime-to-$p$ isogeny as above, one has
$$
 \mathcal H'(A',\omega')=j\,\mathcal H'(A,\omega).
$$
Indeed Hasse itself transports identically. On the cyclic correspondence the target Kodaira–Spencer differential for the matched $\omega'$ pulls back to $1/j$ times the source one, by the polarization pairing (also seen on the Tate curve under $z\mapsto z^j$, with target differential divided by $j$). The normalized operator on sections of a modular weight is $T_j=j^{-1}\sum_{\phi}$ with matched frames. Consequently $\mathcal H' b^p$ is a supersingular weight-two eigenfunction for the *usual* eigenvalues $a_j(E_1)$. Here the factor $j$ in $\mathcal H'$ and the factor $1/j$ in $T_j$ cancel exactly.

This supersingular eigenspace comes from $M_2(\Gamma_0(32))$. Indeed the Hasse-divisor sequence on the fixed modular curve is
$$
 0\longrightarrow\omega^{3-p}\xrightarrow{\ \mathcal H\ }\omega^2
 \longrightarrow\omega^2|_{\rm ss}\longrightarrow0.
$$
The dual of its obstruction space $H^1(\omega^{3-p})$ is $S_{p-1}$ by $\Omega_X^1=\omega^2(-\mathrm{cusps})$. On $H^1(\omega^k)$ the adjoint of the normalized $T_j$ in this Serre pairing is $j^{k-1}T_j$ on weight $2-k$ with the dual diamond (trivial on $\Gamma_0(32)$). This follows by swapping each isogeny with its dual, using their composite $[j]$ on weight $2-k$ and the same Kodaira–Spencer factor on the product of weight 2. Here $k=3-p$. The relevant dual eigensystem, if present, would therefore have the projective inertia of $E_1[p]$. The weight $p-1$ cuspidal module lifts at this prime-to-$p$ tame level by Serre duality and base change; equivalently descend from a fixed fine tame level of index prime to large $p$. For such a crystalline form, reducible local semisimplification is impossible for this inertia. In the irreducible case the two niveau-two exponents have projective parameter $\pm(p-2)\bmod(p+1)$, whereas that of $E_1[p]$ is $\pm1$. They differ for $p>5$. This is the $e=f=1$ specialization of [Gee–Liu–Savitt, Defs. 4.1.3–4.1.4 and Thm. 4.1.6](https://arxiv.org/pdf/1309.0527); cyclotomic and dual twists do not affect the exclusion. The fixed $M_2$ is Eisenstein plus its unique cusp line $f_1$ after removing finitely many primes; the physical system is absolutely irreducible. We conclude, for one $c\in k^\times$ on the whole tame module, that
$$
                   \mathcal H'(A,\omega)b_\omega(\Phi(A))^p
                      = c f_1(A,\omega).
$$
In particular this first local coordinate is nonzero at every marked supersingular vertex, since $f_1$ gives a nonzero regular differential on the genus-one $X_0(32)$. Only the full theta sum gives the global test.

### Trace and the two CM lifts

Take $D=-5p$ and $l=137$ for the signed test. The following local calculation applies unchanged at $l=1$ with its own $\Delta=lD$ and $d=\Delta/p$. The quadratics $\Delta=-685p$ and $-5p$ are fundamental, split at 2, and ramified at $p$. Every occurrence of $Y$ is optimal. Since $Y^2=dp$ the element $Y$ lies in the radical but not its square. Both $\Phi Y$ and $[p]$ lie in the radical squared, which equals $p\mathcal O_D$. The canonical model has $[p](T)=-T^{p^2}+\cdots$. By composition the tangent coefficient of $\Phi Y/p$ in $k$ is $-b_\omega(\Phi)b_\omega(Y)^p$. Reduced trace modulo $p$ is the field trace of this coefficient, giving the exact residue
$$
 \frac{\operatorname{Trd}(\Phi Y)}p\bmod p
    =-\operatorname{Tr}_{k/\mathbf F_p}
      \left(c\,\frac{f_1(A,\omega)}{\mathcal H'(A,\omega)}\,b_\omega(Y)\right).
 \tag{1}
$$
No choice of a uniformizer in the quaternion algebra occurs in (1).

For each such pair take the two CM liftings through the same marked special point, with the fixed embedded $Y$ acting on the tangent by $s$ and $-s$, where $s^2=dp$. Denote the points of $X_0(32)$ by $P_+,P_-$. These are the maximal-order lifts of Deuring and Gross. More precisely one fixes the structural embedding of the ramified quadratic order in the base, takes its canonical height-one formal-module lift, and then uses Serre–Tate; the other structural embedding gives the conjugate lift. Prime-to-$p$ cyclic markings lift uniquely. This construction matches the full ordinary ideal-class CM orbit with its oriented reductions as in [Gross–Zagier, *Heegner points and derivatives of L-series*, III §5, pp. 258–259, and III §6, Proposition (6.1)](https://wiki.epfl.ch/waldspurger/documents/gross-zagier.pdf). For the existence and uniqueness with the specified structural embedding, use Gross, *On canonical and quasi-canonical liftings*, Invent. Math. 84 (1986), 321–326, Proposition 2.1 and the definition immediately following it; [the author preprint in the same MPI scan](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf) has the formal-module statement in §2. In the ramified case the two embeddings have the same residue action and supply the two indicated liftings. This does not invoke an inert-only reduction theorem. One may work in $F(s)$ where $F=W(k)[1/p]$: the local Hilbert class field over the ramified quadratic field has unramified degree at most two since the ramified prime ideal squares to $(p)$. Enlarging the unramified part to degree two is harmless. The nontrivial inertia element interchanges the two liftings. Use the fixed rational modular parametrization $\phi:X_0(32)\to E_1$, taking $\infty$ to the origin. Write $\phi^*\omega_{E_1}=m f_1$ under Kodaira–Spencer, where $m$ is its fixed nonzero rational differential constant.

Here is a direct computation with first-order deformations. Over $\mathcal O_{F(s)}/(s^2)=k[s]/(s^2)$, lift the parameter and differential. The linear term of $Y_\pm$ is $\pm s$. Terms of degrees $2,\ldots,p-1$ have coefficients in $(s)$, since the reduced endomorphism starts in degree $p$. Therefore
$$
 [T^p]Y_\pm(Y_\pm(T))=\pm s\, b_\omega(Y).
$$
The terms of degrees $2,\ldots,p-1$ give no contribution because the $j$th power of the reduction starts in degree $pj$. The degree-$p$ term acting on the linear input has factor $s^p=0$. On the other hand $Y_\pm^2=[d]\circ[p]$ and the degree-$p$ coefficient of $[p]$ is precisely the Hasse value on the matched differential, by Frobenius–Verschiebung. Hence $\mathcal H(P_\pm)=\pm s b_\omega(Y)/d$. The difference of the two sections is a tangent vector, and division of $d\mathcal H$ by $\mathcal H'$ gives its Kodaira–Spencer coordinate. Applying $\phi^*\omega_{E_1}$ computes the first logarithmic term. In particular
$$
 \mathscr L(A,Y)=\frac d{2ms}\log_{E_1}\!\left(\phi(P_+)-\phi(P_-)\right)
 \ \in\ \mathcal O_F,\qquad
 \mathscr L(A,Y)\bmod p=
           \frac{f_1(A,\omega)b_\omega(Y)}{\mathcal H'(A,\omega)}.
 \tag{2}
$$
The point difference lies in the formal group. The logarithm is integral on its maximal ideal since the absolute ramification index is $2<p-1$. The numerator changes sign under $s\mapsto-s$, so division by $s$ lands in the unramified field. Reduction modulo $s$ there is reduction modulo $p$.

### The exact old cancellation in the integral second test

Use (4.11)–(4.15) and (5.2) of Sirolli–Tornaría, retaining the automorphism masses, the $137$ type-I values, the factor $\chi^{137}(\mathrm N x)$, and the $2$ type-II values. Write $\sum^*$ for this entire signed sum of marked embeddings. The inertia difference in (2) is compatible with these signs. At 137 the nonzero type-I values for this fundamental discriminant on the primitive nilpotents are even under $Y\mapsto-Y$, since $(-1/137)=1$. On every fixed 2-orientation their combination with $\chi^{137}(\mathrm N x)$ transforms by the unramified genus character $\chi_{137}\circ\mathrm N$ of $\mathbf Q(\sqrt{-685p})$. Indeed under the ideal-class action one can use ideles prime to $2\cdot137p$, when this is just the norm factor; the general representative gives the same weight by (4.4), (4.13). At 2 the two horizontal cyclic subgroups come from the two split primes over 2. The type-II function is constant on each orientation, changes sign on their interchange and on $Y\mapsto-Y$ by (4.6), (4.9), and is unchanged along prime-to-2 proper classes. The true modular involution $w_{32}$ exchanges those orientations by a dual isogeny, and acts by $-1$ on $f_1$ and hence on $E_1$ up to the constant cusp image. That constant has zero genus trace. Alternatively keep both complete genus projections separate.

For either horizontal orientation the genus sum of $\phi(P_+)$ is torsion. The Gross–Zagier height formula, [Gross–Zagier, I, (6.3)](https://wiki.epfl.ch/waldspurger/documents/gross-zagier.pdf), has the derivative of
$$
                 L(E_{137},s)L(E_{5p},s)
$$
at $s=1$: the two factors are the genus factorization for $137$ and $-5p$, and the Gaussian curve has the same quadratic twist by either sign of $5p$. The first factor has order at least two, by the fixed rank-two input and the analytic rank-zero/one theorems. Thus the height is zero. The usual automorphism mass is the same along each full orbit, since this fundamental quadratic order has only $\{\pm1\}$ as units. The same holds for the conjugate lift, either by inertia on the whole sum or by $P_-(Y)=P_+(-Y)$. Consequently the full signed sum of the formal point differences has logarithm zero. In the notation of (2) this gives $\sum^*\mathscr L(A,Y)=0$ exactly.

Take any common lift $\widetilde c\in\mathcal O_F$ of $c$. Equations (1) and (2) prove that the physical number
$$
  \mathscr E_\Phi(A,Y)=\frac1p\left\{
      \frac{\operatorname{Trd}(\Phi Y)}p+
      \operatorname{Tr}_{F/\mathbf Q_p}\bigl(\widetilde c\,\mathscr L(A,Y)\bigr)
                                  \right\}
 \tag{3}
$$
is integral at each marking. The actual coefficient, in the trace harmonic normalization, satisfies
$$
            \sum\nolimits^* \mathscr E_\Phi(A,Y)
                       =g'_{137}(-5p)/p^2.
 \tag{4}
$$
No choice of lift of $c$ changes the complete sum. Since every $g'_1(D)$ is divisible by $p$ in this same normalization, the bad condition implies that (4) vanishes modulo $p$. A nonzero complete residue in (4) gives $v_p(g_{137}'(-5p))=2$. Its baseline coefficient cannot be zero by the squared identity. Since $v_p(g_1'(-5p))\ge1$ and the original construction already gives $v_p(u_1)\ge1$ on this entire ray, that squared identity forces both valuations to be one. Thus this residue would give the original sufficient criterion $v_p(u_1)=1$. Neither the pointwise nonzero $b_\omega(\Phi)$ nor the vanishing of the old genus point evaluates this second residual sum.
