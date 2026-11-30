# The original two Miller classes at supersingular CM reduction and the actual weight-four residue of their divisor

**已证明。**

Write $X=(X_0(32),\infty)$, $K=\mathbf Q(\sqrt{137})$ and $I=\mathbf Q(i)$. Use the same auxiliary $q$, translations, function and complete signed divisors as in [the two original Miller classes](R1082-two-actual-two-dimensional-miller-classes-strict-at-the-study-prime.md). The study-prime conditions here are
$$
 p\equiv67\bmod168,\qquad (137/p)=1,\qquad (5/p)=-1 .
$$
These are compatible independent residue conditions at $137,5$ on the original progression. Take $q\equiv115\bmod168$, $q\equiv-1\bmod p^2$, with the two nonpower conditions and torsion-translate exclusions in that result. Its proof of their simultaneous existence and of nonzero finite Frobenius values at $q$ did not use $(5/p)=1$. In particular take the actual $R=(p+1)(q+1)P^*/p$ of that construction. Set $\Delta=-685q$, $\Delta_0=-5q$. Both are fundamental, both are $1\bmod 8$, and both are nonsquares at $p$. In what follows, $D=\mathcal D_{137}$ and $D'=\mathcal D_1$ are the characteristic-zero divisors formed at the auxiliary ramified prime $q$. In particular $\operatorname{div}F=D$ with the original cusp normalization.

## The strict local conditions with coincident CM reductions

The elliptic curve $X/\mathbf Q_p$ has the smooth proper genus-one model $X_0(32)_{\mathbf Z_p}$, with its cusp section and its group law. Its reduction as an elliptic curve is supersingular: it is isogenous to $E_1$ of Gaussian CM and $p$ is inert in $I$. Every point of either CM packet is unramified at $p$. Indeed it has maximal CM order of discriminant prime to $p$. The two horizontal level-$32$ subgroups are the canonical kernels attached to the two ideals above $2$ to the fifth power. They are defined over the Hilbert class field. At the inert $p$ the prime ideal $(p)$ of each CM field is principal, so it splits in that Hilbert class field. In particular the marked points in a fixed $p$-adic embedding lie in $F_0=\mathbf Q_{p^2}$. This also follows from the canonical lift of each oriented inert embedding and the scalar $[-p]$ model of its reduction. Applying $J^\epsilon$ preserves unramifiedness since these maps are defined over $I$.

Normalize $v(p)=1$. For $T\in X[p]\setminus\{0\}$ and an integral formal parameter $t$ of the elliptic group at its origin,
$$
                       v(t(T))=1/(p^2-1).
$$
Indeed height two means $[p](t)\bmod p$ starts with a unit times $t^{p^2}$, whereas its linear coefficient is $p$. All nonzero $p$-torsion specializes to the origin. In the vanishing equation $[p](t(T))/t(T)=0$, the constant coefficient of valuation one and the degree-$p^2-1$ unit term must have equal valuation. The other terms either are positive-degree multiples of $p$ before that term or have strictly higher degree. This uses the good model of $X$ itself, independently of the reduction type of the elliptic curves parametrized by $X$. As $K$ splits at $p$, $P^*$ is locally rational. Since $\#X(\mathbf F_p)=p+1$, the point $(p+1)P^*$ belongs to the first formal group, and $p\mid(q+1)/p$ puts $R$ in the second formal group.

Let $y\in J^\epsilon_*\operatorname{supp}(D')$. Over $W=\mathcal O_{F_0}$ center a smooth parameter $z$ at $y$. On this disc the germ of $F$ is a vertical scalar times a unit times $\prod_x(z-z(x))^{n_x}$, over all $x\in D$ in the disc with signed multiplicity $n_x$. This follows in the regular completed local ring from the divisors of the horizontal sections and its irreducible special fiber. Sections meeting another disc contribute to the invertible factor. If $x$ is on this disc, $v(z(x))\ge1$. At $y+T$ the parameter has valuation $1/(p^2-1)$ by translation and an integral unit change of parameter. Translating further by either $R$ or $-R$ changes its value by an element of valuation at least two. Hence for every such $x$ the ratio of its two linear factors at $y+T\pm R$ lies in $1+\{v\ge 2-1/(p^2-1)\}$. The two values of the unit factor differ by a ratio in $1+\{v\ge2\}$ and the vertical scalar cancels. This calculation keeps negative multiplicities, repeated sections and the leading units of $F$. The same lower bound survives all evaluations and their signed products in $B_T$. It holds in the field of definition of the product by restriction of valuations. Since $2-1/(p^2-1)>1+1/(p-1)$, dividing its logarithm by $p$ and taking its exponential gives a $p$th root in that completion. The zero torsion label has coefficient zero in both moments. Thus the same two global classes still give the complete nonzero unramified evaluations at $q$ and both restrict to zero at the study prime on this supersingular CM subray.

## Recovering the primitive weight-four coefficient from the same $F$

Use the original $B_{p,\infty}$ section $\Phi$ of the physical weight-four form $h_1$ and its primitive integral normalization from [the division packet](R1082-the-original-division-packet-and-the-ramified-cm-second-error.md). Fix $s\in W^\times$ with $s^2=\Delta$, $\bar s=-s$, where the bar is the nontrivial unramified automorphism. At each marked supersingular vertex $a$ take the original crystalline basis, with
$$
 M_\Phi=\begin{pmatrix}p A_0&pB\\\bar B&-p A_0\end{pmatrix},
 \qquad M_Y=\begin{pmatrix}C&pE\\\bar E&-C\end{pmatrix},
 \qquad \bar C=-C,\quad C^2+pE\bar E=\Delta .
$$
Here $\bar A_0=-A_0$ and the coefficients $A_0,B$ depend on the vertex. Work first with the half of the embeddings for which $C\equiv s\bmod p$. Its canonical CM point is the lift on whose Hodge line $Y^*$ has eigenvalue $-s$. Conversely a marked characteristic-zero CM point of this discriminant gives exactly one such embedding by specifying the structural action of the generator on its cotangent. This is the unramified maximal-order lifting with specified structural embedding of [Gross, *On canonical and quasi-canonical liftings*, Invent. Math. 84 (1986), 321–326, Prop. 2.1 and the canonical-lifting definition](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf), and [Gross–Zagier, III §5](https://wiki.epfl.ch/waldspurger/documents/gross-zagier.pdf). The level-$32$ subgroup lifts uniquely with the marked deformation. No extra mass appears: the central $\{\pm1\}$ are the entire stabilizer, as in the original packet.

Here the characteristic-zero points, with their signed multiplicities from $\operatorname{div}F$, are precisely this oriented half, including both horizontal $2$ branches, up to a common sign and the factor two from the opposite embeddings. To check the weights, at $q$ the summation defining $D$ pairs $Y,-Y$, interchanges the two structural lifts and negates the type-II weight; thus each marked point's coefficient is twice its weight for the chosen structural cotangent action. At $p$, $Y\mapsto-Y$ interchanges the two halves, negates the type-II weight, preserves the $137$ type-I value and negates the trace harmonic. Hence the whole $g'_{137}(-5q)$ is twice its sum in the chosen half. For a fixed horizontal orientation the characteristic-zero points form one proper ideal-class orbit. Computing the class action with ideals prime to $2\cdot137pq$, both weight systems transform by the same genus character $\chi_{137}(\mathrm N\mathfrak a)$: their retained type-I value at the primitive nilpotent and $\chi^{137}(\mathrm{nrd}x)$ give exactly this law, and their $2$ type is fixed on this orbit. Both take values of absolute value one there. The actual $w_{32}$ exchanges the two horizontal orientations by the dual isogeny and flips their type-II signs in both constructions, with $\chi_{137}(32)=1$. This gives the same comparison sign on the second orbit. This argument compares signed label sets and keeps the same $h_1$ section on $B_{p,\infty}$ throughout.

Consider the universal order-two crystalline deformation chart with Hodge line spanned by $(w,1)$, on the divided-power thickening $W[w]/(p,w)^3$. The divided powers needed through order two have unit denominators. The abelian deformation with its lifted level subgroup is the one in [the crystalline calculation](R1082-the-original-crystalline-cubic-cm-coefficient.md), using Messing, Chap. V, (1.6),(1.10). Lift its $w=0$ point modulo $p^3$ to any $P_{a,0}\in X(W)$ by smoothness. In an integral parameter $t$ centered at this lift by translation on $X$, the chart has
$$
          t=F_{1,a}w+F_{2,a}w^2\bmod(p,w)^3 .
$$
The linear coefficient is a unit, since the Hodge-line deformation is the actual tangent parameter of the marked modular curve, with trivial stabilizer modulo its ineffective center. Put $\alpha_a=F_{1,a}^{-1}$ and $\beta_a=-F_{2,a}/F_{1,a}^3$, at precisions $p^2$ and $p$, respectively. On the chosen CM point the first row of its Hodge eigenline gives
$$
       w=-pE/(C+s)\pmod {p^3},\qquad u=-E/(C+s)\in W .
$$
The first formula applies also for $E=0$, since $C+s$ is a unit. From $C^2+pE\bar E=s^2$ and $\bar E=(C+s)\bar u$ one obtains in $W$
$$
       C=s\frac{1+p u\bar u}{1-pu\bar u},\qquad
       \bar E=\frac{2s\bar u}{1-pu\bar u}.
$$
For $v=t/p$ on this actual point one has $u=\alpha_a v+p\beta_a v^2\bmod p^2$. Direct multiplication gives $\operatorname{Trd}(\Phi Y)/p=\operatorname{Tr}_{F_0/\mathbf Q_p}(A_0 C+B\bar E)$.

Define the signed disc moments of $F$ by
$$
 M_{j,a}=\sum_{\substack{x\in\operatorname{supp}D\\x\bmod p=a}}
                 n_x\,\big(t(x)/p\big)^j\quad (j\ge0).
$$
The zero-th moment is the sum of all signed multiplicities on the disc, with $0^0=1$. On the annulus $|p|<|t|<1$, the coefficient of $t^{-j-1}dt$ in $dF/F$ is exactly $p^jM_{j,a}$. Indeed each factor $t-t(x)$ contributes its complete geometric series; the logarithmic differential of the unit is regular, and a vertical scalar has zero logarithmic differential. The moments use the same global $F$ in the auxiliary finite test, with its full divisor, independent of any scalar normalization.

Expanding the trace and using $\bar v=v^p\bmod p$ in $W$ gives the following identity up to the one common orientation sign $\epsilon$:
$$
\begin{aligned}
 \epsilon\,g'_{137}(-5q)/p \equiv \sum_a \operatorname{Tr}_{F_0/\mathbf Q_p}
 \bigg(&sA_0M_{0,a}+2s B\bar\alpha_a\,\overline{M_{1,a}}\\
       &+2psB\bar\beta_a\,\overline{M_{2,a}}
        +2ps A_0\alpha_a^{p+1} M_{p+1,a}
        +2ps B\alpha_a^{2p+1} M_{2p+1,a}\bigg)
                      \pmod {p^2}.
\end{aligned}
$$
For the last two terms it suffices to replace $u\bar u$ and $u\bar u^2$ by the indicated powers modulo $p$. The first two retain their full two digits. Coefficients multiply in the same crystalline frame. The complete sum is intrinsic by its equality to the trace harmonic of the original integral section.

Finally $D_0=-5q$ is admitted in the same Sirolli–Tornaría identity since $(D_0/p)=-1$ and it has the fixed dyadic type. In particular $p\mid g'_1(D_0)$ in the identical normalization. The original bad hypothesis therefore forces the displayed signed trace to vanish modulo $p^2$. An occurrence with valuation exactly one in this two-digit trace would force $v_p(u_1)=1$. The auxiliary nonpower measures values at $q$; an implication from that nonpower to this specified supersingular trace of the Laurent coefficients has yet to be proved.
