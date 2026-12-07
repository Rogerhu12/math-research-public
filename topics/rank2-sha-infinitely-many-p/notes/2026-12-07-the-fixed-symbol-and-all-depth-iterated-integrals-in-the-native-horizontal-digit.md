# A fixed elliptic symbol in the original horizontal tame digit

Take the two original curves $E_{37^j}$, $j=1,3$, on the ray and outside the finite exceptions of the [fourth-digit calculation](2026-12-07-the-fourth-tame-place-digit-and-its-two-short-binomial-blocks.md). All elliptic coordinates in this note are on the marked $E_0:y^2=x^3+1$. Put $D=d/dz$, $dz=dx/(2y)$, $s=x^{-1/2}=z+O(z^7)$ on the specified branch at $O$. Let $G=G^-$ be the original opposite row, $e_T=w_j(T)^{-1}$ on the complete primitive tame markings, and $F=\int_O^P G\,dz$, normalized to have zero constant. Put
$$
 B=[z^{p-1}]G=g^-_{p-1},\quad K=\operatorname{res}_O s^{-p}G\,dz
   ={\cal K}_{(p-5)/6}(1),\qquad
 L'=D\log(z/s)=1/z+y/x.
$$
The two poles in the last expression cancel at $O$.

## Complete residue identity

Write $F=\sum_{n\ge1} f_n s^n$ on this disk. All $f_n$ for $n<p$ are integral at the given place: $dF/ds=G(s)(1+s^6)^{-1/2}$ has integral coefficients, and $n$ is a unit in this range. Define the fixed germs $J_0=F$ and
$$
             J_{i+1}(P)=\int_O^P J_i\,d\log s
                         =-\tfrac12\int_O^P J_i\,d\log x.
$$
The integrands are regular at $O$ since each $J_i$ vanishes there. In the $s$ parameter $J_i=\sum_{n\ge1}f_n s^n/n^i$. Then, for any integer $r\ge1$,
$$
 \begin{aligned}
 Q_p(s)&=\sum_{1\le n<p}\frac{n f_n}{n-p}s^n,\\
 B-K&=p\,\operatorname{res}_O z^{-p}Q_p(s)\,d\log(z/s) \qquad
                      \text{in characteristic zero},\\
 B&\equiv K+\sum_{i=0}^{r-1}p^{i+1}[z^{p-1}]J_i L'
                                      \pmod {p^{r+1}} .              \tag{1}
 \end{aligned}
$$
Indeed $dF=dQ_p-pQ_p\,d\log s+O(s^{p-1})ds$. The error has zero residue after multiplication by $z^{-p}-s^{-p}=O(s^{6-p})$. Taking residues and integrating the $dQ_p$ term by parts gives the middle line exactly. The geometric expansion of $n/(n-p)$ through $p^{r-1}$ gives the last line; the coefficient uses only $n<p$, where all denominators are units. Both coordinate changes are integral through the required orders: $z=s\sum_{i\ge0} b_i s^{6i}/(6i+1)$ has integral coefficients through $s^p$ because $p\equiv5\bmod6$, and its linear term is one.

In particular the third digit uses only $F$ and $J_1$ alongside $K$. There is no missing completion of a finite logarithm in (1). The expression also has the exact specialization
$$
 [z^{p-1}]s^n L'=(1-p/n)[z^p]s^n .
$$
Thus summing every depth reproduces the native $p[z^p]F$; an extra comparison would be needed to infer its valuation. The fourth Selmer-place digit additionally retains the separate higher column of the fourth-digit calculation.

The factor $L'$ in every coefficient in (1) has an everywhere algebraic choice of germ on $E_0$. Set $k=(p-5)/6,\ m=(p-1)/2$, and use $H_k,C_k,\gamma$ from the [complete short primitive](2026-12-07-the-complete-short-elliptic-primitive-and-its-dyadic-exceptional-denominator.md). In characteristic zero put
$$
 \Phi=x^mH_k(x^{-3}),\qquad \Sigma=-yx^{m-1}C_k(x^{-3})/\gamma,
 \qquad \nabla=D-py/x .
$$
Then $\nabla\Sigma=1,\ \nabla\Phi=\gamma\Sigma$. This follows by differentiating, using $D x=2y,\ D y=3x^2$, $2(1+u)C_k'+C_k=(2k+1)b_k u^k$, $H_k+6u H_k'=C_k$. Equivalently $W=sH_k(s^6)=x^{-p/2}\Phi$ has $W(0)=0,DW(0)=1,D^2W=\gamma s^p$. Hence $W-z=O(z^{p+2})$, and $D\log(W/s)=D\log H_k(x^{-3})$ differs from $L'$ by $O(z^p)$. This replacement is exact for every coefficient in (1), before reduction. Modulo $p$ it gives the rational function
$$
 D\log H_k(x^{-3})=\frac{2S_p}{S_p^2-C_p^2x^p}+y/x.
$$
At a fixed original mark with $a_T^2\ne x_T$ after reduction, its value is $2a_T^p/(C_p(a_T^2-x_T)^p)+y_T/x_T$. Its other poles are retained when using the function globally.

## The unramified elliptic symbol in the first iterated integral

Let $d$ be a common multiple of the orders of the original $T$. Over a fixed number field containing the marks choose $g_T$ with divisor $d[-T]-d[O]$, with leading coefficient one at $O$ in the rational parameter $-x/y$. It exists by Abel's theorem. Use coefficients in the character field, and write $\omega=(-1+\sqrt{-3})/2$. In additive notation for multiplicative tensors let $g=d^{-1}\sum_T e_T[g_T]$. The original unit type is $e_{\nu T}=\nu^{-1}e_T$ for $\nu\in\mu_6$. Thus $\sum e_T=0$; composition with $[\nu]$ acts on $g$ by $\nu^{-1}$. Indeed the individual functions $g_T(\nu P)$ and $g_{\nu^{-1}T}(P)$ have proportional leading terms with a factor independent of $T$, which cancels. The differential $d\log g$ has the same residues as $G\,dz$ at all the original poles $-T$, and both have pullback character $\omega^{-1}$ under $[\omega]$. Their difference is holomorphic, while $dz$ has character $\omega$. It follows that $d\log g=G\,dz$ and the branch of $\log g$ at $O$ with constant zero is exactly $F$.

The explicit rational-coefficient Milnor symbol
$$
              {\cal Z}_j=\frac1d\sum_T e_T\{g_T,x/x_T\}               \tag{2}
$$
is unramified at every point of the elliptic curve over the mark field. This concerns horizontal tame symbols over the number field. At $-T$ the second entry equals one. At $O$ the tame symbols of the individual entries are $x_T^{-d}$; the weighted sum vanishes by replacing $T$ by $-T$, since $e_{-T}=-e_T$ and $x_{-T}=x_T$. The two remaining possibilities are $R=(0,1)$ and $-R$, the simple zeros of $x$. Their symbols are the evaluations of $g$. Both points are fixed by $[\omega]$, whereas $[\omega]^*g=\omega^{-1}g$. Consequently both evaluations vanish in the multiplicative tensor. This proves the assertion by the tame-symbol localization sequence. In particular the local Coleman primitive of the sum of $\log(g_T)\,d\log(x/x_T)$ in (2), with constants combined at $O$, is precisely $-2J_1$. This statement specifies the local primitive and its normalization; evaluating a global syntomic regulator requires the Frobenius comparison as well.

Let $\beta(f,h)=\sum_{P,Q}\operatorname{ord}_P(f)\operatorname{ord}_Q(h)[P-Q]$ be the elliptic divisor pairing. For $D_e=\sum_T e_T[-T]$,
$$
                           \beta({\cal Z}_j)=-3D_e .                 \tag{3}
$$
Indeed $\operatorname{div}(x)=[R]+[-R]-2[O]$, and each original ternary fibre has weights $+c,-c$ on the two translates by $R,-R$. The sum of the two translation operators acts by $-1$ on their difference since $3R=O$. The $[O]$ terms of the $g_T$ disappear on summing, giving (3).

In particular (2) is a nonzero class after tensoring with the character field. Here are the details at a complex embedding. The two components of the complex regulator of a symbol on a complex elliptic curve are given by the Eisenstein–Kronecker series of its divisor pairing and the conjugate kernel (extend both kernels linearly in the symbol coefficients). See [Brunault, Proposition 6 and its proof](https://doi.org/10.4171/dm/404). Use a homothety to write the complex lattice as $\mathcal O=\mathbf Z[\omega]$. Up to a fixed nonzero factor and a common sign of the additive character, the component with denominator $\alpha\bar\alpha^2$ on $D_e$ is
$$
 \sum_{0\ne\alpha\in\mathcal O}
       \frac{\sum_T e_T\langle -T,\alpha\rangle}{\alpha\bar\alpha^2}.
$$
The original marks are $T=bT_0$ on a primitive $\mathcal O/f$ generator, with $b\in(\mathcal O/f)^\times$ and $f=2\sqrt{-3}\,37$. Up to the common base weight, $e_T=e(b)$. This character is primitive on the four residue fields: the dyadic factor is cubic, the factor at $\sqrt{-3}$ is the sign and the two factors above $37$ are both nontrivial for $j=1,3$. These are the [original conductor characters](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md). The pairing satisfies $\langle bT_0,\alpha\rangle=\langle T_0,\bar b\alpha\rangle$ and its additive character is primitive by the perfect torus pairing and the primitive marking. Factoring the finite Fourier transform on the four residue fields gives zero for nonunits $\alpha\bmod f$ and $C e(\bar\alpha)^{-1}$ for units. Here $C\ne0$ is a product of ordinary nonzero Gauss sums (and the base weight). Since $e(\nu)=\nu^{-1}$, the function
$$
          \Psi((\alpha))=e(\bar\alpha)^{-1}\alpha/|\alpha|
$$
is a well-defined unitary multiplicative function on ideals prime to $f$. The class number is one. Therefore the displayed component is $6C L^{(f)}(\Psi,3/2)$, which is nonzero by the absolutely convergent Euler product. Multiplication by $-3$ gives the assertion for (2). This complex nonvanishing determines a fixed motivic input from the actual iterated integral. Neither its regulator nor its tame evaluations have been equated with the moving coefficient $[z^{p-1}]J_1 L'$ in (1). The valuation condition on the complete native coordinate still has to be proved at infinitely many primes.

## Descent to the same fixed rational rank-two curve

There is a direct descent of (2) to $E_{37^j}$, retaining the original power $j$. The [native conductor definition](2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md) is
$$
 e(b)=\epsilon_0(b)\kappa(b)^j,\quad
 \psi_{37^j}((b))=\epsilon_0(b)\kappa(b)^j b,\quad
 \psi_0((b))=\epsilon_0(b)b .
$$
Here $\kappa$ is trivial on the global units and $\epsilon_0(\nu)=\nu^{-1}$. On the $E_0$ marking let $\sigma$ act as $T_b\mapsto T_{a b}$. At every prime ideal $\mathfrak l=(b)$ away from the finite exceptional set the arithmetic Frobenius has $a=\psi_0(\mathfrak l)\bmod f$, so
$$
 e(a)=\kappa(b)^j=\psi_{37^j}(\mathfrak l)/\psi_0(\mathfrak l).
$$
Put $u=37^{1/6}$ and $\vartheta(\sigma)=\sigma(u)/u$. The map $i_j:E_0\to E_{37^j}$ given by $(x,y)\mapsto(u^{2j}x,u^{3j}y)$ satisfies $i_j^\sigma=i_j\circ[\vartheta(\sigma)^{-j}]$. On the Tate modules this identifies the Frobenius ratio above as $\vartheta(\sigma)^{-j}$. All three finite characters factor through a fixed finite extension of $K=\mathbf Q(\sqrt{-3})$. Equality at the unramified Frobenius elements proves $e(a)=\vartheta(\sigma)^{-j}$ for every $\sigma\in G_K$.

Take the normalized $g_T$ in (2), with constant coefficient field $K$ for the tensor factors. Galois acts on the symbol through
$\sigma{\cal Z}_j=e(a)^{-1}{\cal Z}_j$ by reindexing $T$. Also $[\nu]^*{\cal Z}_j=\nu^{-1}{\cal Z}_j$: the second entry becomes $x/x_{\nu^{-1}T}$, and the extra constant $\nu^{-d}$ in the first entry gives zero in a rational Milnor symbol. Therefore
$$
             \sigma{\cal Z}_j=[\vartheta(\sigma)^{-j}]^*{\cal Z}_j .
$$
It follows that $(i_j^{-1})^*{\cal Z}_j$ is invariant over $K$. Restriction and transfer in any finite Galois mark field show that it is the pullback of a rational-coefficient class on $E_{37^j}/K$. Denote that class by $Z_j$. Its transfer from $K$ to $\mathbf Q$ is nonzero: after restriction the transfer is $Z_j+cZ_j$, where geometric conjugation $c$ acts with the tensor coefficient field held fixed. The two summands have different $[\omega]^*$ eigenvalues, $\omega^{-1}$ and $\omega$, since $c[\omega]c^{-1}=[\bar\omega]$ and $i_j$ respects CM. The first is nonzero by (3) and its complex regulator calculation. Taking the $\omega^{-1}$ projection of the restriction of this rational-curve class returns precisely $Z_j$. This establishes the ownership of the fixed symbol in (1) on each actual rank-two rational curve.

## The actual five-smoothing and a classical dilogarithm reduction

Write $F_n(P)=F([n]P)$ and $J_{1,n}=\int_O^P F_n\,d\log s$ for positive $n$ prime to $6f$. The divisor $D_n=[n]^*D_e$ is supported on the complete inverse image. Construct $Z_n$ as in (2) on its support. At each point $A$ with coefficient $v_A$, use a function with divisor $d_n[A]-d_n[O]$, leading coefficient one, and second entry $x/x(A)$. Take $d_n$ divisible by every order involved and sum with coefficients $v_A/d_n$. The same odd and $\mu_3$ symmetries kill the tame symbols at $O,\pm R$. The first logarithm normalized at $O$ is $F_n$ by its divisor and constant. Its second primitive is $-2J_{1,n}$.

In rational $K_2$ of the elliptic curve,
$$
                               Z_n=\frac1n\mathcal Z_j.                \tag{4}
$$
The translation identity at $\pm R$ still holds for $D_n$, since $nR=\pm R$, giving $\beta(Z_n)=-3D_n$. Directly from its definition on pairs of divisors, $\beta([n]^*\mathcal Z_j)=n^2[n]^*\beta(\mathcal Z_j)$. Each difference in a full fibre occurs for exactly $n^2$ pairs. The class $\mathcal Z_j$ is odd under $[-1]$. The odd Chow projector of an elliptic curve is its $h^1$ projector, on which $[n]^*$ acts by $n$, so $[n]^*\mathcal Z_j=n\mathcal Z_j$. Applying the divisor map to this equality gives $\beta(n^2 Z_n)=\beta(n\mathcal Z_j)$ in the elliptic Bloch group. The map on rational $K_2$ over a number field is injective by Goncharov–Levin, in the divisor formulation of [Theorem 8.5 in the appendix by Brunault to Asakura and Chida](https://eprints.lib.hokudai.ac.jp/dspace/bitstream/2115/91491/1/Perrin-Riou-conj-v1.pdf). Extending coefficients gives (4).

For $n=5$, a theta unit with divisor $25[O]-\sum_{U\in E[5]}[U]$ yields the original five-smoothed first logarithm
$$
 \sum_T e_T\log\frac{\theta_5(P+T)}{\theta_5(T)}=25F(P)+F(5P).
$$
The second divisor is the inverse image of the native row multiplied by $e(5)^{-1}=-1$, and both sides have zero constant. Thus its class paired with the same $x$ and the preceding tame normalizations is $(25+1/5)\mathcal Z_j$. The factor on the coefficient of degree $p$ of the normalized first logarithm is $25+5^p$.

Write $K_n=\operatorname{res}_O s^{-p}dF_n$. Apply (1) separately to $F_5$ and to $F$:
$$
 \begin{split}
 (5^p-1/5)B\equiv{}&K_5-K/5+
 p[z^{p-1}](F_5-F/5)L'\\
 &+p^2[z^{p-1}](J_{1,5}-J_1/5)L'\pmod {p^3}.                     \tag{5}
 \end{split}
$$
The scalar is a unit for every $p>5$ since it reduces to $24/5$. By (4) the signed sum of the two explicit unramified Milnor symbols in its last coefficient is zero in the function field. In the exterior presentation of Milnor $K_2$ with rational coefficients their wedge is therefore a finite sum of Steinberg wedges $r\wedge(1-r)$ of fixed rational functions over a fixed number field. For compatible branches on a common disk the antisymmetric integral for such a wedge is
$$
  \int\bigl(\log r\,d\log(1-r)-\log(1-r)\,d\log r\bigr)
       =2\operatorname{Li}_2(r)+\log r\log(1-r)+\text{constant}.
$$
The symmetric integrals are products of logarithms. Multiplicative constants in second entries contribute only such products when the integrals are antisymmetrized. Linearity expresses $J_{1,5}-J_1/5$ in fixed classical dilogarithms of algebraic functions on $E_0$ and products of logarithms, with the total germ normalized at $O$. One may first integrate off all zero and pole sections and then continue the combined expression to the original disk. This proves existence of a finite list independent of $p$ without providing a list of its arguments. The coefficient in (5) is evaluated at degree $p-1$ and the higher column in the fourth tame-place digit is still present.

The weight-one local analytic comparison also has an exact trace. For $n$ prime to $6f$,
$$
                 \sum_{U\in E[n]}J_{1,n}(P+U)=J_1(nP).
$$
Indeed $\prod_{U\in E[n]} x(P+U)$ is a constant times $x(nP)$ by the divisors and $nR=\pm R$. On differentiating, $F(n(P+U))=F(nP)$ is independent of $U$. These identities give equality of differentials; the integration constant vanishes since the sum over $U$ has the nontrivial $\mu_3$ character of $J_{1,n}$. The equality can be read as an identity of compatible Coleman functions or of their germs at $O$ after fixing that constant by the indicated symmetry.
