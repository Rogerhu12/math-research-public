# Many simple interior points high in the cusps of every fibre

Use the balanced profiles and the functions of [the strip construction](R2119-a-linear-branch-bound-for-lifts-on-the-full-elliptic-torsion-tower.md), with its notation and equation numbers. Write $\mathcal X$ for the compactified elliptic modular curve carrying the specified nonsplit rotation $u$ at $p$ and the ordered binary labels. Over $\mathbf C$ its defining group has reductions the identity modulo two and the centralizer of $u$ modulo $p$, with no restriction at any other prime. In particular the signs of the rotation are distinguished. It has
$$
              \deg(j:\mathcal X\to\mathbf P^1)=6p(p-1),
$$
since the centralizer in $\mathrm{SL}_2(\mathbf F_p)$ has order $p+1$ and $-I$ is in the group. The scalar graph at $f$ imposes no additional level. All $X_{ij}$ descend here by the compatible-frame independence of [the equivariant root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md). Equivalently take the full elliptic level $8fp$ and quotient by the subgroup preserving these data, using the same frame change on both targets. The curves and functions are defined over $\overline{\mathbf Q}$.

**Theorem (proved).** Fix a nonzero integer triple of sum zero and put $Y_p=\prod_{i\ne j}X_{ij}^{a_i}$, independently of $j$. For each sufficiently large $p$, each balanced profile and **every** $b\in\mathbf P^1(\mathbf C)$, the fibre $Y_p=b$ contains $\gg_a p^{5/4}$ distinct interior points $P$ of $\mathcal X$ with
$$
                         \log|j(P)|\gg_a p^{3/4}.                   \tag{9}
$$
For finite nonzero targets the points are simple. At zero or infinity one may prescribe their exact multiplicity to be $|a_i|$ for any chosen nonzero exponent. In particular for $X_{ij}$ all targets, including zero and infinity, have this many simple interior preimages. The result for $\prod_i R_i^{a_i}$ is obtained by multiplying the exponents by sixteen.

For every algebraic target, including zero and infinity, the sum of the absolute logarithmic heights of the $j$-values over the distinct points of the fibre is $\gg_a p^2$. In particular its average is bounded below by a positive constant, also with multiplicity. These are statements about full fibres. They give no lower bound for an individual chosen preimage.

## 1. The wider rectangle

Relabel a specified nonzero exponent as $a_2$. Take one $a_2$-th root $x_*$ of $b$ in the sphere, using the power map also for negative exponents. In each frame of §2 of the branch-value proof, work with the local root $X$ in §3, so $Y_p=X^{a_2}$ identically. The target for $V$ in §4 is the fixed Möbius transform
$$
                   V_*=(x_*-1)/(\eta-\eta^{-1}x_*) .
$$
For clarity $x_*=0,\infty$ give $V_*=-\eta^{-1},-\eta$, respectively. The cases $V_*=0,\infty$ occur at $x_*=1,\eta^2$.

There is a sufficiently small constant $\kappa>0$ such that the inverse $t(Z)$ and estimates used in (1)–(4) remain valid on
$$
       Z_0-\kappa\sqrt r<\Re Z<Z_1+\kappa\sqrt r,
         \qquad |\Im Z|<\kappa\sqrt r .                             \tag{10}
$$
More precisely $\Re t,\Re T\asymp\sqrt r$, $|t|\ll\sqrt r$, $|(\pi T)'|\le1/4$, and the bounds for $\Re v/\Re T$ in (3) may here use $N-1/2$ and $N+3/2$. This follows by scaling $Z,t$ by $\sqrt r$ in the explicit inverse and using compactness of the real parameter ranges with the strict margins in (3). Choose $\epsilon$ initially with slack in the lower bound for $\Re L/\Re T$ and then choose the residual bound for $d_m$ with slack as well. Thus the Gaussian argument of §3, which only uses $\Re v/\Re T<N+2$ for the upper estimate and $\Re v/\Re T>N/2$ for the normalization, proves (4) throughout (10). The sums in (4) now have size $O(e^{W+O(\kappa\sqrt r)})$, sufficient for the same root construction and its $O_a(e^{-100W})$ errors.

Here are the precise two consequences of the Laurent calculation (5) needed on this larger rectangle.

* Wherever $W-|\Re Z|\ge d\sqrt r$ for fixed $d>0$, the quotient $V/e^Z$ is $1+O_a(e^{-c_d\sqrt r})$. This follows by retaining $l=0,1$ in (4), with the $l=-1,2$ terms bounded relatively by (5) and the remaining geometric tails.
* In either end box $|s|\le\kappa\sqrt r$ of §4, after shrinking $\kappa$ if necessary, $V_j$ is holomorphic and (7) still has error $O_a(e^{-c\sqrt r})$ for some $c>0$. Indeed put $W_j=\pi T(Z_j)\asymp\sqrt r$. On these boxes $W=W_j+O(\kappa\sqrt r)$ and $\Re Z=Z_j+O(\kappa\sqrt r)$. In (4) the omitted $l\le-2$ and $l\ge3$ contribute at most $O(e^{-3W_j+O(\kappa\sqrt r)})$ by the same quadratic tail. At the first end $D=1+O(e^{-W_j+O(\kappa\sqrt r)})$, and $e^{-Z_0}U$ differs from the two terms of (7) by $O(e^{-W_j+O(\kappa\sqrt r)})$. At the second end use $U/e^Z=1+O(e^{-W_j+O(\kappa\sqrt r)})$ and $e^{Z_1-Z}D$ in place of those expressions. The two retained terms are at most $e^{O(\kappa\sqrt r)}$. Choosing $\kappa$ sufficiently small proves the assertion, including the nonvanishing of the relevant denominator.

## 2. Many choices of logarithm

For a small fixed $d>0$ discard the frames for which
$$
                  \left|\log|V_*|-Z_j\right|\le d\sqrt r
                             \qquad (j=0\text{ or }1).
$$
Discard none for $V_*=0,\infty$. Since $|dZ_j/dm|\asymp r^{-1/2}$ with fixed sign and the mesh of $m$ is $1/r$, at most $O(dr^2+1)$ frames are discarded. For sufficiently small $d$ there are still $\gg r^2$ choices. Take $\kappa$ small compared with $d$.

If $\log|V_*|$ lies between the two endpoints in a remaining frame, take
$$
          Z'=\log|V_*|+i\arg V_*+2\pi i l,\qquad
                     |l|\le c_1\sqrt r,
$$
where $|\arg V_*|\le\pi$ and $c_1>0$ is sufficiently small. The disks $|Z-Z'|\le1/4$ are in (10) and satisfy $W-|\Re Z|\ge(d/2)\sqrt r$ by the derivative bound from the respective real endpoints. Consequently $Z+\log(V/e^Z)$ differs from $Z$ by an exponentially small error. Rouché gives one simple solution for each $Z'$ and they are distinct.

Otherwise for one end $j$ the target in its coordinate, denoted $v_*$, has modulus at most $e^{-d\sqrt r}$, including the value zero. On that end set
$$
       g_j(s)=s+\pi\big(T(Z_j+\sigma_j s)-T(Z_j)\big),\qquad
                 F_j(s)=e^s(1-e^{-2g_j(s)}).
$$
Here $g_j(0)=0$, $|g_j'-1|\le1/4$ on the end disk, so $g_j$ is injective there and its image contains $|w|<\kappa\sqrt r/2$ by Rouché. Its inverse has $|s|\le4|w|/3$. For each $|l|\le c_1\sqrt r$ take the inverse of the disk $|w-\pi i l|\le1/8$, decreasing $c_1$ if necessary. On its boundary
$$
                       |F_j(s)|\gg e^{-2\pi c_1\sqrt r}.
$$
Choose $2\pi c_1<\min(c,d)$ with $c$ the error constant of §1. Thus $V_j-v_*$ has exactly one zero with multiplicity inside each inverse disk, by (7) and Rouché against $F_j$. This also treats the exact targets $V_*=0,\infty$ by using the corresponding end. These solutions are simple and distinct. Both cases give $\gg\sqrt r$ solutions per remaining frame. The Möbius coordinate is unramified on the whole sphere, and the power map $x\mapsto x^{a_2}$ has local degree one off zero and infinity and $|a_2|$ there. This proves the stated multiplicities in the analytic parameter.

## 3. Counting points on the marked curve

The elliptic period in these charts is $\tau_Q=ifpt(Z)/r$, with
$$
            \Im\tau_Q\asymp p/\sqrt r\asymp p^{3/4},
                 \qquad |\Re\tau_Q|\ll p^{3/4}.
$$
It is a local parameter up to locally invertible change of variable, since $Z=b'/t-at$ has the displayed holomorphic inverse of §2 of the branch-value proof. At these heights there is no elliptic stabilizer besides $\pm I$. If two of the constructed points are equal on the marked curve, their unmarked periods are related by a modular transformation. A matrix with nonzero lower left entry would map one to imaginary part at most $1/\Im\tau_Q$. Thus the equivalence is an integer translation, up to the central sign.

In the Tate basis $(1/p,\tau_Q/p)$ the change for translation by $k$ is upper unipotent with upper entry $\pm k$. It conjugates the matrices of the marked rotation. Such conjugation preserves the lower left entry $\gamma$, so the two frames have the same $mr\bmod p$ and hence the same $m$ by $0<mr<p$. Since the diagonal is zero in both frames and $\gamma\ne0$, it also forces $k=0\bmod p$. The bound on the real parts forces $k=0$. The inverse formula for $t$ on the strip is injective since $Z$ is a function of $t$, so the constructed solutions were identical. This counts $\gg r^2\sqrt r\asymp p^{5/4}$ distinct points in the interior. The Fourier expansion $j(\tau_Q)=e^{-2\pi i\tau_Q}+744+O(e^{-2\pi\Im\tau_Q})$ proves (9).

## 4. Total degree and heights

The degree of $Y_p$ on $\mathcal X$ is $O_a(p^2)$. Indeed each individual even form of [the individual evaluation theorem](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md) before dividing by the elliptic discriminant squared pulls back, via the determinant differential, to a holomorphic modular form of weight $24$ on the marked curve. At the cusps this uses the nonnegative exponents in the theta series, with the frame comparison constants of [the individual evaluation theorem](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md). One may do the calculation on the full level $8fp$ and divide the resulting degree bound by the degree of the extra level. In $Y_p^{16}=\prod R_i^{a_i}$ numerator and denominator are each products of $\sum_i|a_i|$ such forms, since the discriminant cancels. Their zero divisors have degree at most $2(\sum_i|a_i|)\deg j$, by comparison with the corresponding power of the elliptic discriminant, whose divisor has degree the sum of cusp widths. Thus the same upper bound applies to the degree of the quotient and suffices for the claim. The forms are nonzero by the expansions at the cusps. The compatible signed theta quotients have leading value one there, so no cusp is needed for any of the counted points, even when the target is one.

For $b\in\mathbf P^1(\overline{\mathbf Q})$ the full finite fibre consists of algebraic points on the compactified curve. Take a number field containing the data and all their coordinates. At every archimedean embedding the same estimates hold for the conjugate marked source and target, by compatibility of [the equivariant root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md) as in §8 of the branch-value proof. Thus the sum of $\log^+|j(P)|$ over the distinct noncuspidal points at **each** such embedding is $\gg_a p^{5/4}p^{3/4}=p^2$ up to a fixed positive factor. Averaging and using nonnegativity of finite-place contributions proves the asserted sum of heights. A cusp, if present, has $j=\infty$ of projective height zero and can just be omitted. Since the total degree is $O_a(p^2)$ the average bounds follow as well.
