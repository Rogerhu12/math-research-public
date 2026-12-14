# R3686 — Both original pure Fermat values from one level-three Hesse polynomial and the four ordinary Gaussian residue orders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-both-original-pure-fermat-values-from-one-level-three-hesse-polynomial-and-the-four-ordinary-gaussian-residue-orders.md)。以下保留全部证明正文。

# Both original pure Fermat values from one level-three Hesse polynomial and the four ordinary Gaussian residue orders

For $q=19,37$ let $F_q$ be the original rank-two Fermat cubic, $K=\mathbf Q(\omega)$, $O=\mathbf Z[\omega]$, and $\psi_q=D\nu_q$ its Hecke character. Fix a period lattice $\Omega_0O$ for an algebraic differential on the conductor-$27$ base curve. Set
$$
 S_{q,p}=6\Omega_0^{-p}L_{3q}(\bar\psi_q^{\,p},p).
$$
At every sufficiently large $p$ this has the valuation of the original pure coefficient. Its ratio to $(3q/\Omega_{F_q})^pL_{3q}(\bar\psi_q^p,p)$ is $6(\Omega_{F_q}/(3q\Omega_0))^p$, with a fixed algebraic period ratio by the cubic twist isomorphism. For inert $p$ the [crossed Coates–Wiles bound](../notes/2026-12-14-a-crossed-coates-wiles-derivative-bounds-the-entire-original-residual-selmer-group-by-the-pure-weight-p-value-at-every-large-inert-prime.md) bounds the dimension of the entire original residual Selmer group by this valuation. At split $p$ see [Coates–Liang–Sujatha, Theorem 2.2](https://arxiv.org/abs/0901.3832).

Choose one symplectic component of $X(3)$, one marked Gaussian CM point $I$ on it, and the cusp $C$ specified below. There is a fixed coordinate $s$ with $s(I)=0$, $s(C)=\infty$. For each $p>3$ one polynomial $P_p(s)$ of degree at most $p-1$ computes both original values. It has integral coefficients at places of residue characteristic $p$ for every sufficiently large $p$. There are fixed distinct algebraic numbers $a_{q,L}\ne0$, fixed nonzero algebraic numbers $b_{q,L}$, and weights $w_{q,p}(L)$ depending only on $p\bmod3$, such that
$$
 S_{q,p}=[s^{p-1}]P_p(s)\sum_L\frac{w_{q,p}(L)b_{q,L}^{\,p}}{a_{q,L}-s}.
 \tag{1}
$$
There are exactly $q-1$ marked terms in each row. A fixed map on this line sends their two supports to two distinct points; the corresponding trace differential admits a global integral primitive modulo $p^b$ exactly when $p^b\mid S_{q,p}$. For $p\equiv1\bmod4$ both values modulo $p^4$ can instead be computed by four low-order residues on the same ordinary Gaussian disc, including $p\equiv5\bmod12$ where the original CM curve is supersingular.

## Removing both old auxiliary levels

Write $D((x))=\epsilon(x)x$ at ideals prime to $3$, in the primary-generator convention. Here $\epsilon$ on $(O/3O)^\times$ takes values in $\mu_6$. Powers on finite characters below are taken on the units and extended by zero. The character $\nu_q$ has conductor supported at $q$ and is trivial on rational scalars modulo $q$: for these $q\equiv1\bmod9$ the twist is a cube at $3$, and the two split cubic characters at $q$ are inverse on the rational residue field, by cubic reciprocity and conjugation. The non-axis lines $L$ in $O/qO$ are permuted simply transitively by $(O/qO)^\times/\mathbf F_q^\times$. Give them weights $w_{q,p}(L)=\nu_q(x)^{-p}$ for a nonzero spanning vector $x$; set both axis weights to zero. The weights sum to zero, by nontriviality of the cubic character. Thus even at $x=0$ one has
$$
             \nu_q(x)^{-p}=\sum_L w_{q,p}(L)1_{\{x\in L\}}.       \tag{2}
$$
Put $\Lambda_L=\{x\in O:x\bmod q\in L\}$. Give $\mathbf C/(\Omega_0\Lambda_L)$ its differential $dz$ and the marking from $\Lambda_L/3\Lambda_L\simeq O/3O$. These are algebraic, by transporting along the degree-$q$ isogeny to $\mathbf C/\Omega_0O$. Its determinant on the level structure has $q\equiv1\bmod3$, so both families lie in the chosen component.

For a differential lattice $\Gamma$ with this marking set
$$
 \mathcal E_p(\Gamma)=\sum_{\gamma\in\Gamma\setminus0}
           \epsilon(\gamma\bmod3\Gamma)^{-p}\gamma^{-p}.
 \tag{3}
$$
The marking identifies $\Gamma/3\Gamma$ with $O/3O$. By absolute convergence, (2), and the six generators of each ideal prime to $3q$,
$$
              S_{q,p}=\sum_L w_{q,p}(L)\mathcal E_p(\Omega_0\Lambda_L).
 \tag{4}
$$
This uses the individual differentials throughout. Each non-axis lattice has $O$-saturation $O$, and its endomorphism ring is $\mathbf Z+qO$: the stabilizer of the transverse line in the split algebra modulo $q$ consists of the scalars. A homothety between two such lattices of the same conductor preserves the common $O$-saturation, hence is a CM unit. If the marked curves agree it is $1$ modulo $3O$; reduction of $\mu_6$ modulo $3O$ is injective. Thus the labeled points are distinct. The two different conductors give disjoint supports.

## An integral polynomial with its last coefficient zero

The Hesse pencil realizes $X(3)$ as a projective line with four cusps. The Kodaira–Spencer isomorphism gives $\boldsymbol\omega^2=\Omega^1_{X(3)}(\text{cusps})$, so the Hodge bundle $\boldsymbol\omega$ has degree one. Alternatively its degree follows from the linear pencil of ternary cubics by adjunction. See [Artebani–Dolgachev, §2, (5)–(6)](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/hesse09.pdf). Over a fixed field of definition of the marks choose sections $H,e$ of that bundle with their respective simple zeros at $I,C$.

The cusp $C$ is the projective line of nonunits in the ramified algebra $O/3O$. At a cusp the constant term of (3) is the contribution of the multiples of one primitive period on the corresponding line modulo three. Every such term vanishes at $C$, for either old $3$-character. For the general marked Eisenstein series and cusp expansions see [Katz, §§2.2–2.4](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf). For integrality the contribution of a nonzero residue represented by $v\in\Gamma$ is
$$
 \frac{(-1)^{p-2}}{3^p(p-1)!}\wp_\Gamma^{(p-2)}(v/3),
$$
with the invariant derivative for the given differential. A nonzero three-division section is disjoint from the origin and $(p-1)!$ is a $p$-unit. This proves vertical integrality at the generic point of the smooth special fiber. In characteristic zero the series is holomorphic at all cusps. Normality of the smooth projective model gives an integral section everywhere. Outside finitely many primes the sections, differential evaluations and distinct marked points all have good reduction.

Now $s=H/e$ is a coordinate and $P_p=\mathcal E_p/e^p$ is a polynomial with integral coefficients there; the exact cusp zero gives $\deg P_p\le p-1$. At the marked point $P_{q,L}$ put $a_{q,L}=s(P_{q,L})$ and $b_{q,L}=H(P_{q,L},dz)$. Neither $I$ nor $C$ occurs in (4), so $a_{q,L},b_{q,L}$ are units outside finitely many primes. Form
$$
 D_{q,p}=\frac{P_p(s)}{s^p}\Xi_{q,p},\qquad
 \Xi_{q,p}=\sum_L w_{q,p}(L)b_{q,L}^{\,p}\frac{ds}{s-a_{q,L}}.
 \tag{5}
$$
The residue at $a_{q,L}$ is the term of (4). The possible simple pole of $\Xi_{q,p}$ at infinity is canceled by the zero of $P_p/s^p$. The only other pole is at $I$, of order at most $p$, with residue $-S_{q,p}$ by the residue theorem. This proves (1).

## Collapsing both supports on one fixed target

Choose a fixed polynomial $B(s)$ with $B(0)=2$, $B(a_{19,L})=0$, $B(a_{37,L})=1$ and derivative one at each of these finitely many points. Hermite interpolation gives it over the fixed field. The finite map $t=B(s)$ extends as a finite flat separable map of projective lines after excluding finitely many residue characteristics. The trace on meromorphic differentials preserves regularity at any point where the source differential is regular, including branch points (the dualizing trace). At an unramified pole it simply transports the principal part by the inverse coordinate. Integrality can also be checked by the complementary module for a monic polynomial after inverting its fixed leading coefficient. Write $t_q=0,1$ for the two colors respectively. It follows that
$$
 B_*D_{q,p}
 =S_{q,p}\left(\frac{dt}{t-t_q}-\frac{dt}{t-2}\right)+dJ_{q,p},
 \qquad J_{q,p}=\sum_{i=1}^{p-1}\frac{c_{q,p,i}}{(t-2)^i},
 \tag{6}
$$
with every $c_{q,p,i}$ integral at the study prime. Indeed after removing the two indicated simple parts only a principal part of order at most $p$ and residue zero at $2$ remains. Integrating its term of order $i+1$ divides by $-i$, a unit for $1\le i\le p-1$. The difference is holomorphic on the projective line and vanishes. Reduction of (6) now gives the claimed equivalence at every precision, since an exact differential has zero residue at $t_q$ and the displayed $J_{q,p}$ is integral. This conclusion uses the sum of all actual old residues and has no implication of individual vanishing at their preimages.

## Four true ordinary residue orders

Let $p\equiv1\bmod4$ be large and complete at a place of the fixed field of markings over $p$. The chosen Gaussian CM point is the canonical lift of its ordinary reduction. The canonical $p$-isogeny on its residue disc maps to the disc of the transported point $I'$. Its image of $I$ still has full Gaussian endomorphism ring and is the canonical lift of the Frobenius image, with the transported prime-to-$p$ marking. Let $s'$ be the Frobenius-conjugate coordinate at $I'$ in the unramified completion. Write $u=\phi^*s'$. Then $u\equiv s^p\bmod p$. In multiplicative Serre–Tate coordinates the canonical isogeny sends $1+v$ to $(1+v)^p$, up to choices of unit generators: this is pushout of the ordinary extension by the connected $p$-isogeny. See also [Katz, §1.3](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf). Thus the $p$ zeros of $u$ in the residue disc are simple; they are the canonical point and its $p-1$ noncanonical lifts of conductor $p$. Indeed a primitive $p$th root as Serre–Tate parameter admits precisely the Gaussian endomorphisms whose two $p$-components agree modulo $p$.

In the $p$-adically completed boundary Laurent ring $u$ and $x=s^p$ are units agreeing modulo $p$. Expanding the exact identity with remainder $(1-x/u)^4/x$ gives
$$
 \frac1{s^p}\equiv\frac4u-\frac{6s^p}{u^2}
              +\frac{4s^{2p}}{u^3}-\frac{s^{3p}}{u^4}\pmod {p^4}. \tag{7}
$$
Multiply by $P_p\Xi_{q,p}$ and take the boundary residue. At each order the residue on the right is the sum, with field traces, of the residues at all $p$ zeros of $u$. To see this, take an outer annulus with inner radius larger than the absolute values of the primitive Serre–Tate roots. Weierstrass division and partial fractions on each slightly larger closed subdisc identify the outer Laurent residue with the sum of the simple-part coefficients of its poles. Their Laurent coefficient agrees with that in the integral completed ring: factor $u$ as the distinguished zero polynomial times an invertible series, and expand the inverse polynomial at the outer boundary. Since the zeros lie in the open disc, each fixed coefficient of this expansion converges $p$-adically. By (5) the negative of the four-term combination is $S_{q,p}$ modulo $p^4$. At each zero this uses derivatives only through orders $0,1,2,3$, respectively, in the local coordinate $u$, with its isogeny Jacobian. The sum at each order is integral by the boundary calculation; individual terms can have $p$-denominators.

The [common weight-one Fermat table](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md) and its products concern the classical central interpolation. The common polynomial here gives the original pure Selmer upper bounds. Its weight and the trace differentials vary with $p$. Formula (6) is an integral equivalence; showing that either projected residue fails to vanish modulo $p^4$ for infinitely many primes would require a further estimate or comparison.
