# The compact norm-one theta integral and the normalized Whittaker scale in the double-inert neighbor sum

**已证明。** 在同时惰于 $\mathbf Q(i)$ 与 $\mathbf Q(\sqrt{-7})$ 的辅助素数 $q$ 上，原 Hilbert 双邻点的两份完整数位和，在酉 theta 提升的局部 Schrödinger 模型中各有一份显式的有限加性 Fourier 变换。模 $p^a$ 时，每份只支于半径 $q^{-1}$ 的单位壳，且在该模型中本原。在归一诱导表示的紧模型中，每份数位和逐值有因子 $(q+1)/\sqrt q$；原球向量的 Jacquet 积分值是 $(q+1)/q$，除去该值后，归一 Whittaker 函数在整个原单位壳上恰恢复同一份本原 Fourier 变换。全局范数一环面的有限类数是一，故其 theta 积分可保留全部局部字符投影并化为紧平均。全局原向量在所选整格上的取值仍需另算。

## The global component and the norm-one quotient

Let $F=\mathbf Q(\sqrt7)$ and $H=F(i)=\mathbf Q(i,\sqrt{-7})$. Write $T=\ker(N_{H/F})$ and $D=(-1,-1)_F$. Use the unitary inducing character $\alpha=(\nu\Lambda)\circ N_{H/K}$ of the actual upper form, where $K=\mathbf Q(\sqrt{-7})$ and $\nu^2=\gamma_{137}$. For each fixed positive classical weight let $B$ be the marked automorphic vector in $\mathrm{JL}_D(\mathrm{AI}_{H/F}\alpha)$ used in the physical neighbor sum. The assertions about this vector are identities of linear functionals in characteristic zero. The lattice comparisons distinguish Schwartz functions, compact induced sections, and Whittaker functions normalized at the identity.

The discriminant of $H$ is $28^2$. The Minkowski bound for its four-dimensional totally imaginary field is less than $4.3$. The prime $3$ is inert in $K$ and there is no prime of $H$ of norm $3$. The two primes over $2$ have norm $2$. With $u=(1+\sqrt{-7})/2$ one has $N_{H/K}(u+i)=u-1$ of norm $2$. Conjugation on $K$ interchanges the two primes, so both are principal. Every ideal of norm $4$ is a product of norm-$2$ primes. This proves $\mathrm{Cl}(H)=1$.

The fractional ideal of a finite norm-one idele is $\mathfrak a/\bar{\mathfrak a}$: its valuations vanish at nonsplit places and are opposite on each split pair. Choose $\mathfrak a=(b)$. Removing $b/\bar b$ gives an integral norm-one unit at every finite place. Thus
$$
 [T]=T(F)\backslash T(\mathbb A_F)
 =\big(T(\widehat{\mathcal O}_F)\times T(F_\infty)\big)/\mu_4.
$$
Indeed an algebraic unit of $H$ with norm one has all complex absolute values one, hence is a root of unity. The quadratic subfields of $H$ are precisely $F,\mathbf Q(i),K$, which gives $\mu(H)=\mu_4$ (in particular $\zeta_8,\zeta_{12}$ and $\zeta_5$ cannot occur). With global probability measure the Haar integral is the product of the normalized compact integrals. With Tamagawa measure retain $\mathrm{vol}([T])$ in front.

For the genuine fixed finite-unramified splitting character $\xi$ of the conductor-$28$ construction, Chan's Theorem 6.1 identifies the similitude theta lift of $\alpha\xi$ with this quaternionic representation. Her exact §6.1 definition on the component of matching norms is the integral of the rational theta distribution
$$
 \theta_\phi(h)=\int_{[T]}(\alpha\xi)(t\,s_h)
 \sum_{x\in L(F)}(\omega(t s_h,h)\phi)(x)\,dt,
 \qquad N(s_h)=\operatorname{nrd} h .
$$
Here $L$ is a rational Lagrangian of dimension two over $F$. In particular the global character does not require a sum over moving ideal classes in this expression. The integral still includes every compact unit and both real compact circles. For example the two places above $137$ take their actual character projections for $\alpha\xi$. The prescribed output flags remain part of the Schwartz vector or of the right translates. The theta series and compact integrations converge absolutely for Schwartz tests. [Chan, *Period identities of CM forms on quaternion algebras*, §6.1, pp. 23–24, Theorem 6.1](https://websites.umich.edu/charchan/CM.pdf)

More precisely, in the automorphic realization Chan takes the span of right translates of these lifts, with extension by zero on the other global component. A fixed smooth, archimedean $K$-finite vector $B$ is a finite linear combination of such translates: use its automorphic isotypic realization (multiplicity one for the Jacquet–Langlands transfer) and the algebraic smooth, $K$-finite theta lift. All subsequent formulas apply term by term, including any fixed archimedean Lie operators on the Schwartz function. Fixed translations can be included in the product of local tests. For a fixed $B$ and fixed weight there is only a finite exceptional set of finite places where the chosen translates or local tests are not spherical integral. At unramified places the standard lattice vector has nonzero spherical image, normalized by value one in the local induced model. In choosing auxiliary primes one may exclude this finite set *after* the weight and vector have been fixed.

The simultaneous determinant-$q$ branches are transported by the same rational $X\in D^\times(F)$ with $\operatorname{nrd}X=q$ obtained from four squares. As in the conductor-$28$ construction, this is left automorphy on the full argument, with the same $X$ at all places. In a fixed right translate, either all the arguments belong to its supporting global component or none do. On the support, any fixed remaining correction of the norm component is made once for all branch labels. At the two original $q$ places take the original spherical frame. A fixed integral right translate there acts trivially on its spherical vector. Determinants at each of the two places after division by $\operatorname{nrd}X$ are units, and the corresponding norm lifts for units act the same way on both sides; representatives can be taken with exactly equal determinant. A change of local polarization is an intertwiner of the Weil representation; the following computation uses the local split skew-Hermitian polarization, without identifying it with a fixed global rational polarization at infinity.

## The transform on the two local fields

At either place over $q$, put $k=\mathbf Q_q$, $E=H_w$, $O=\mathcal O_E$. The extension $E/k$ is unramified quadratic. Both the additive character of $k$ and the norm form $z\mapsto\beta N(z)$ may be chosen with conductor $\mathbf Z_q$ and $\beta\in\mathbf Z_q^\times$ in the standard unramified model. The local theta input $\alpha$ is trivial on $E^1$, and the spherical Schwartz vector is $\phi_0=1_O$. For the upper unipotent $n(b)$ and diagonal $m(c)=\operatorname{diag}(c,c^{-1})$ the binary Weil operators are
$$
 \omega(n(b))\phi(z)=\psi(b\beta N z)\phi(z),\qquad
 \omega(m(c))\phi(z)=\epsilon_{E/k}(c)|c|\,\phi(cz).
$$
The second sign follows from the discriminant character of the binary norm form; in particular $\epsilon_{E/k}(q)=-1$. The unipotents in $\mathrm{SL}_2(\mathbf Z_q)$ and the self-dual Fourier transform fix $1_O$ in the unramified splitting. The companion norm-one action on this radial vector is trivial. These are operators of the local theta correspondence, not a finite permutation model substituted for it. [Chan, §§5.6, 6.4, Definition 6.9 and §7.1.2](https://websites.umich.edu/charchan/CM.pdf)

Index the $q+1$ actual outgoing neighbors by the projective line and put
$$
 g_\infty=\operatorname{diag}(1,q),\qquad
 g_u=\begin{pmatrix}q&u\\0&1\end{pmatrix}\quad(u\bmod q).
$$
Choose the centered integer representatives $D(a)$ of the original depth-$m$ angular digits, $m=p^a\mid q+1$. This convention makes $\sum_a D(a)=0$ exactly since every digit occurs $(q+1)/m$ times. If a centered absolute digit includes a fixed translation of its origin, the same assertion holds. In the normalized Smith frame $X_q=g_\infty$, one has $X_q^{-1}g_u=n(qu)m(q)$ and $X_q^{-1}g_\infty=1$. Consequently the actual local weighted test is
$$
 \Phi_D(z)=D(\infty)1_O(z)-
 q^{-1}1_{q^{-1}O}(z)\sum_{u\bmod q}D(u)\psi(q\beta uNz).
 \tag{1}
$$
It equals $(1+q^{-1})D(\infty)$ on $O$. On $q^{-1}O^\times$ write $z=z_0/q$ and $\bar\psi(v)=\psi(\widetilde v/q)$ for $v\in\mathbf F_q$. Its value is
$$
 -q^{-1}\sum_{u\bmod q}D(u)\bar\psi\big(u\,\bar\beta\,N_{\mathbf F_{q^2}/\mathbf F_q}(\bar z_0)\big).
 \tag{2}
$$
For an arbitrary original $X_q$, take determinant-preserving Smith factors $k_L,k_R\in\mathrm{SL}_2(\mathbf Z_q)$ with $X_q=k_L g_\infty k_R$. Existence follows by diagonal scalar-unit adjustments of the two factors in the ordinary Smith form. In (1) relabel the original digits by the permutation induced by $k_L$ on the projective line and apply $\omega(k_R^{-1})$ to the entire resulting Schwartz function. Right integral determinant-one factors attached to separate neighbors fix $\phi_0$. Retain these transformations independently at both $q$ places and the one simultaneous rational transport away from $q$. The shell support assertion refers to (1) *before* the last common $\omega(k_R^{-1})$.

Choosing an embedding of the finite additive roots in $\overline{\mathbf Q}_p$, (2) is primitive. Indeed if its values at all nonzero norm parameters were zero modulo the maximal ideal, surjectivity of the finite-field norm and Fourier inversion would make $D(u)$ constant modulo $p$ on the affine line. Removing one direction from the full torus orbit leaves at least two different residues when $p>3$. Fourier inversion is integral at $p$ since its denominator is $q$. The common integral Smith factor preserves primitivity: the upper unipotent acts by roots of unity, a unit diagonal by permutation and character, and the Fourier transform on the stable lattice of tests supported on $q^{-1}O$ and constant modulo $qO$ has denominators that are powers of $q$. The inverse has the same property. Thus the double Schwartz vector has primitive reduction. It can be used inside the preceding compact global theta formula with the remaining factors exactly as transported.

## A different integral scale in the actual unramified representation

At either $q$ place $\mathrm{AI}_{E/k}(\alpha_w)$ has normalized Satake pair $(1,-1)$, hence is the unramified principal series $I(1,\epsilon_{E/k})$. In its normalized induced compact picture, write $v_0(k)=1$ for $k\in\mathrm{GL}_2(\mathbf Z_q)$. For each such $k$ exactly one label $a_*(k)$ gives
$$
 v_0(k g_{a_*})=-q^{1/2};
$$
all others give $q^{-1/2}$. To see this, $\mathrm{GL}_2(\mathbf Z_q)$ permutes the determinant-$q$ index-$q$ lattices; the bottom row of $kg_a$ reduces to zero exactly when the image of $\bar g_a$ is its kernel line for that bottom row of $k$. In that case the lower diagonal in the Iwasawa decomposition has valuation one. Otherwise its valuation is zero. Evaluating the normalized inducing characters gives the displayed two values. With the reversed ordering $I(\epsilon_{E/k},1)$ the overall sign is reversed and the divisor is unchanged.

Hence the entire actual angular section has the pointwise characteristic-zero identity
$$
 \left.\sum_a D(a)\pi(g_a)v_0\right|_{\mathrm{GL}_2(\mathbf Z_q)}(k)
   =-\frac{q+1}{\sqrt q}D(a_*(k)).
 \tag{3}
$$
Every label occurs as $a_*(k)$. With $p^a\parallel q+1$ the divisibility in this compact-function lattice is *exactly* $p^a$. The tensor of the sections at the two places has exact divisibility $p^{2a}$ there. Formula (3) describes the given full induced representation. The simultaneous $X^{-1}$ used to evaluate a lift is an additional common translate; no claim of integral invariance of this compact-function lattice under an arbitrary noncompact translation is needed. Equations (1) and (3) are compatible because taking a theta quotient and evaluating its normalized induced section is not a saturated map on these integral models.

## The normalized Whittaker function recovers precisely the same transform

Take $a(t)=\operatorname{diag}(t,1)$, the Whittaker character $\psi$, and the normalized unramified function $W_0(1)=1$. To calibrate the Jacquet map on the same $v_0$, use the Haar measure with volume one on $\mathbf Z_q$. For $x\in\mathbf Z_q$ the value $v_0(wn(x))$ is one. On $v_q(x)=-j<0$ it equals $(-1)^j q^{-j}$ by the Iwasawa decomposition. The $\psi(-x)$ integral of the annulus is $-1$ for $j=1$ and zero thereafter. Hence
$$
 J(v_0)(1)=1+q^{-1}.
$$
The map carrying this fixed spherical section to $W_0$ is $qJ/(q+1)$. The factor is necessary independently at both places of $F$ over $q$.

The spherical Whittaker recurrence for normalized Satake parameters $(1,-1)$ gives
$$
 W_0(a(q^j))=
 \begin{cases}q^{-j/2}&j\ge0\text{ even},\\0&\text{otherwise}.\end{cases}
$$
Indeed the negative indices vanish by right integral-unipotent invariance and the positive-index generating series after multiplying the $j$th coefficient by $q^{j/2}$ is $1/(1-T^2)$. Diagonal local units preserve these values. The central character takes $q$ to $-1$. Thus in the original sphere normalization, for any lifts of the $u$'s,
$$
 W_D(a(t)):=\sum_{a}D(a)W_0(a(t)g_a)
 =W_0(a(qt))\sum_{u\bmod q}D(u)\psi(tu)
   -D(\infty)W_0(a(t/q)).
 \tag{4}
$$
Here $a(t)g_u=n(tu)a(qt)$ and $a(t)g_\infty=q\,a(t/q)$, so the same full labels are used in (2) and (4). The lifts cause no ambiguity when $v_q(t)<-1$, since the first coefficient is then zero. In valuation $-1$, for $r\in\mathbf Z_q^\times$, (4) says exactly
$$
 W_D(a(r/q))=\sum_{u\bmod q}D(u)\bar\psi(\bar r u).
 \tag{5}
$$
It vanishes for valuations $<-1$ and nonnegative even valuations. At $v_q(t)=2n+1\ge1$ its value is $-(q+1)q^{-n-1}D(\infty)$. For any right integral matrix the neighbor labels are merely permuted and the spherical vector is fixed by the right factors. Together with Iwasawa decomposition and unitary unramified central character this also shows the Whittaker values are $p$-integral everywhere. Fourier inversion in (5) shows their reductions are primitive.

There is an exact identity relating the entire radial Schwartz formula to (4), with $|q|_q=q^{-1}$. In the normalized Smith frame it is
$$
 \boxed{\quad W_D\!\left(a(q\beta Nz)\right)=-|Nz|_q^{1/2}\Phi_D(z)
      \qquad(z\in E^\times).\quad}
 \tag{6}
$$
If $v_E(z)=-1$, this is exactly (2) and (5). If $v_E(z)=n\ge0$, both sides equal $-(q+1)q^{-n-1}D(\infty)$, since $\beta$ is a unit. At valuations below $-1$ both are zero. Changes of the common Smith frame must be applied through the corresponding representation on both sides. For the two actual $q$ places, multiply (4)–(6) with their respective digit permutations and keep the common rational transport at all other places. This accounts fully for the two factors $q+1$ of the compact realization: their Jacquet normalizations leave a primitive tensor of the two full transforms.

The arithmetic application evaluates a global marked automorphic functional, with its specified periods, on this tensor. The norm-one compact reduction and the local Whittaker comparison do not determine that evaluation. No localization to a single Fourier frequency or single $137$-flag is justified by (6).
