# R18. Four independent Cartier images and nonzero Gaussian convolutions at the actual $jp$ frequencies

**已证明（中间结果）。主目标尚未证明。**

Use the two integral level-one principal parts $Q_{1,p},Q_{2,p}$ of [R17](R17-full-original-determinant-at-one-cusp-with-common-gaussian-coefficients.md), with $M=p+1$. On the fixed projective source $S$, let $F$ be the **whole** reduced fiber $t=0$, and let $Q$ be the fixed split-Weyl cusp of [R15](R15-original-fourier-sectors-and-the-exact-219-projection.md). First take the original weight-two differentials $\omega_{137},\omega_{219}$. For every sufficiently large good inert prime, in the reduction over an algebraic closure of the perfect residue field the four meromorphic differentials
$$
             \eta_{r,d}=\operatorname{Car}(\overline{Q_{r,p}\omega_d}),
                  \qquad r=1,2,\quad d=137,219,                           \tag{1}
$$
are linearly independent. This remains true using the two modified differentials $\widetilde\omega_d$ of R17, whose relevant marked residues equal those of the originals. In particular, in each version, putting $g=g(S)$ and $J=2g-1+3\deg F$, the matrix
$$
 \left([q^{jp}]\left(\overline{Q}_{r,p}
                  \sum_{n\ge1}\overline{A}_{d,n}q^n\right)
                           \right)_{\substack{1\le j\le J\\ c=(r,d)}}          \tag{2}
$$
has rank four for all sufficiently large such $p$. The $q$ here includes the fixed cusp width and root marking. For the modified rows these are the actual convolutions with the common Gaussian Hecke coefficients in R17(4),(6). Each color has a nonzero two-column minor at indices from its own physical denominator sector. Both $J$ and the finite set of candidate cusp modes are independent of $p$. The particular pivot indices within this set may depend on $p$.

## Two fixed injective maps on the whole Gaussian fiber

Choose a fixed common smooth full level and a number field containing the fiber, cusp and original coefficient data. The marked elliptic family $E_t:y^2=x^3-x+t$ is smooth at $t=0$. Its increasing prime-to-bad full torsion labels form an étale cover there. Hence $t$ is a uniformizer at **each** $x\in F$, with the same base coordinate as at the original mark $O$. In the characteristic-zero argument below every Gaussian level point on the associated connected full modular curve is met: the map from the compact connected fine source to that modular component is finite nonconstant, hence surjective, and $j=1728$ in this family is exactly $t=0$. Equivalently, the two local level-one choices of the sign of $t$ split at these smooth full-level points. Under any simultaneous higher-level replacement the pullback remains étale there. Exclude a fixed finite set of primes so the same marked smooth geometry and divisor degrees persist.

Write $\omega_d=g_{d,x}(t)\,dt$ locally at each $x$. For the original pair, both of the following characteristic-zero maps on their two-dimensional span are injective:
$$
       \omega\longmapsto (g_x(0))_{x\in F},\qquad
       \omega\longmapsto (g'_x(0))_{x\in F}.                            \tag{3}
$$
To prove the first assertion take the holomorphic weight-two section $f$ corresponding to $\omega$ by Kodaira–Spencer. The latter is an isomorphism at every point in question. On a full-level curve the weight-six section $E_6$ has precisely simple zeros over $j=1728$ and no cuspidal zero. For example $E_6^2=\Delta(j-1728)$, $j-1728$ has order two in the smooth level parameter, and $E_6$ has constant coefficient one at the level-one cusp. Were $f$ to vanish at all these points, $f/E_6$ would be holomorphic of weight $-4$ on that component. Its Hodge line has negative degree and has no nonzero section. Hence $f=0$. The original two forms are independent; at the fixed Weyl cusp their nonzero Fourier series have mutually disjoint exact denominator types. They do not vanish at every cusp coefficient, since each is a nonzero form on this component.

For the derivative map in (3), in any Hodge frame $e$ use the characteristic-zero Serre derivative
$$
     {\cal D}_2 f=\frac{d f_e-\tfrac16 f_e\,d\log\Delta_e}
                         {\operatorname{KS}(e^2)}.                       \tag{4}
$$
Its scalar expression transforms by weight four, since a frame change $e\mapsto ue$ multiplies $f_e,\Delta_e$ by $u^{-2},u^{-12}$. It is holomorphic, including the cusps: in a Tate frame the denominator is a nonzero constant times $dq/q$, and the logarithmic derivative of the discriminant then has regular coefficient. In the actual primitive frame at every Gaussian level point, $\Delta_e$ is a nonzero constant times $1-ct^2$, and $\operatorname{KS}(e^2)$ is a nonzero constant times $dt/(1-ct^2)$. This is the marked Picard–Fuchs Wronskian; see [the moving-isogeny calculation, “Source and target”](../../Astra-TwoSha-421b40c0-20261203/results/R26-theta-hecke-equation-on-the-entire-moving-division-fiber.md). In particular both coefficients are even. Since $\omega=f_e\operatorname{KS}(e^2)$, $g'_x(0)$ is a nonzero fixed normalization factor times $({\cal D}_2 f)(x)$. If all these derivatives vanished, $({\cal D}_2 f)/E_6$ would be holomorphic of weight $-2$, hence zero. Equation (4) then says $d(f^6/\Delta)=0$ on the connected characteristic-zero modular curve. For nonzero $f$ its sixth power would be a nonzero constant times $\Delta$. Its first physical frequency at the chosen cusp would accordingly be $1/6$, since the physical frequency of the first Tate term of $\Delta$ is one. Both original forms have zero coefficient at $1/6$: their entire Fourier supports require denominator $137^2$ or $73^2$ at the corresponding prime. This excludes such a nonzero $f$ and proves the second injectivity.

The same proof applies from the beginning to the span of $\widetilde\omega_{137},\widetilde\omega_{219}$. They are still holomorphic weight-two sections. Their true central coefficients from (2) of R17 give nonzero primitives in characteristic zero (each has the original nonzero fourth coefficient), so both are nonzero on the marked component. Their Fourier supports still have the same disjoint split denominators at the same cusp, by R17(6). In particular $1/6$ is absent for every linear combination. This checks the possible kernel of (4) *after* the changes at $2,3$. Since (3) is a pair of fixed finite matrices of algebraic numbers in either version, nonzero minors in characteristic zero remain units outside a fixed finite set of good primes.

## The two different principal parts after Cartier

The Laurent expansions of the multipliers are the same at every $x\in F$: they are polynomials in the base function $t^{-2}$, with leading terms $t^{-p-1}/M$ and $t^{-2p-2}/(2M)$ respectively, and with no odd powers of $t$. This does not assert any equality of the *differential* jets between marks. For the first multiplier the term of $Q_{1,p}\omega$ with exponent $-p-1$ has coefficient $g_x(0)/M$. For the second, the coefficient in exponent $-2p-1$ is $g'_x(0)/(2M)$, since no $t^{-2p-1}$ term exists in $Q_{2,p}$ itself. Both denominators are units. Cartier sends $b\,t^{ph+p-1}dt$ to $b^{1/p}t^hdt$ and kills the other exponents. Consequently $Q_1$ gives at worst a double pole, with that leading coefficient's $p$-th root, and $Q_2$ gives at worst a triple pole, with the indicated derivative coefficient's $p$-th root. There are no other poles: both multipliers are regular away from $F$, and the weight-two cusp differentials are regular on the compact fine curve.

In any proposed linear relation among (1), take the triple-pole coefficients across $F$ and raise to the $p$-th power. The derivative matrix in (3) forces both second-multiplier coefficients to be zero. The double-pole coefficients and the value matrix then force both first-multiplier coefficients to be zero. This proves the rank assertion. At the specified $O$ itself the original fourth contacts make both displayed leading polar coefficients zero; the proof explicitly uses the entire fiber.

## The genuine convolutions

All four outputs lie in $H^0(S_{\bar k},\Omega^1(3F))$. They are regular at $Q$. A nonzero differential in this space cannot vanish at $Q$ to order $J$, by the degree $2g-2+3\deg F$ of its line bundle. Thus the first $J$ positive coefficients in the $dq/q$ frame give an injective test. Their coordinatewise $p$-th powers on (1) are exactly (2), by the local Cartier formula. This proves full rank for the *convolutions themselves*. R15's split denominators remain disjoint after multiplication by a level-one $Q_{r,p}$ and passage from frequency $jp/w_Q$ to $j/w_Q$, since $p\ne73,137$. Thus both columns of each individual color are independent within its own set of rows. Equivalently at least two of the genuine convolutions for that color are nonzero and admit a nonzero two-by-two minor.

These facts are compatible with simultaneous vanishing at $O$ of the two original usual-primary witnesses. The fixed separator in R17 weights the convolutions and takes a particular residue; full column rank of the finite matrix does not force that particular linear combination to be nonzero. No separator is changed here and no horizontal conclusion about the usual groups is inferred.

## Registered source versions

The original Fourier supports are [R15](R15-original-fourier-sectors-and-the-exact-219-projection.md), `55c07fb619da2bd041dae8e7ccb4436f815b7d06`. The exact integral principal parts and common Gaussian inputs are [R17](R17-full-original-determinant-at-one-cusp-with-common-gaussian-coefficients.md), `6b90a6d1ddd5454e617b08febb212751424b93f5`. The fixed-cusp construction is the registered #52 R20 supplement, `a4e4e66999d21d0674e979f0dbad5a11340d0708`. The present independence is across the whole original CM fiber, with the original separator retained; it does not solve its prescribed marked linear functional.
