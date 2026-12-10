# The thirteenth angular differential of the original Heegner map

Let $C:y^2=x^3+225$, write $\psi$ for its arithmetic CM Hecke character and $\delta^2=-3$. Use the full finite torus projector and the horizontal disk coordinate at the maximal-order point on the Shimura curve from [the seventh angular differential](2026-12-10-the-seventh-angular-differential-and-the-primitive-seventh-power-heegner-point-of-the-original-curve.md). Denote the coefficients of the primitive of the resulting holomorphic differential by $J_m$. The two lowest nonzero rotation types are exactly
$$
                          7,\qquad 13.
$$
This identifies the first type that distinguishes points differing by a nontrivial seventh-root rotation on the tame orbit.

## The first central value

The angular period at $m=13$ has central factors $L(\psi^{25},13)$ and $L(\psi^{27},14)$. The absolute central-value formula for the first factor uses the twelfth derivative of the actual unary section $s_{225}(2z)$. By [the six-sigma expression](2026-12-08-actions-certificate-for-the-degree-ninety-sigma-section-and-three-physical-first-digits.md) the six arguments of the sigma product for $s_{225}(z)$ are
$$
   3\delta,\quad 2\delta,\quad 2\delta,\quad 5,\quad
                        2+3\omega,\quad 2+3\bar\omega .
$$
The leading coefficient is $35z^6$. For the equianharmonic lattice the expansion of the sigma function begins
$\sigma(z)=z(1-G_6 z^6/6+O(z^{12}))$ with $G_6\ne0$. Indeed $g_3=140G_6\ne0$ on the nonsingular curve with $g_2=0$. The last two arguments have trace one and norm seven. Their power sums satisfy $S_0=2$, $S_1=1$, $S_j=S_{j-1}-7S_{j-2}$, hence $S_6=-286$. The sum of the sixth powers of all six arguments is
$$
              -27(3^6+2\cdot2^6)+5^6-286=-7800.
$$
The coefficient of $z^{12}$ in $s_{225}(z)$ is consequently $35\cdot1300G_6$, which stays nonzero after the dilation by two. The [absolute primitive central-value identity](2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) proves $L(\psi^{25},13)\ne0$.

## The second central value

As for the exponent fifteen, $\psi^{27}$ has the same finite conductor $(\delta)$ as $\psi^3$. The inducing finite character is quadratic, and raising it to the ninth power preserves it. At the place of $\delta$, the quotient of the unitary normalizations is $h^{12}$ with $h=\psi/\psi^c$; it is trivial on units and on a uniformizer there. The other finite factors give no change of sign. The angular exponents at infinity differ by twenty-four, so the central sign is positive. The induced form has weight $28$ and level $9$. For its holomorphic Fourier coefficients $a_n$ and $F(x)=e^{-x}\sum_{i=0}^{13}x^i/i!$, the symmetric Mellin integral is
$$
                       \tfrac12 L(\psi^{27},14)
                   =\sum_{n\ge1}a_nn^{-14}F(2\pi n/3).
$$
For $n=1$ the term exceeds $99/100$ by $F(x)\ge1-x^{14}/14!$ and $2\pi/3<3$. Below thirteen the only remaining possible indices are four and seven: rational primes two, five and eleven are inert, and three divides the conductor. The ideal $(2)$ contributes at most $1/2$ in absolute value. The two ideals of norm seven contribute together at most $1/\sqrt7$, since $F(2\pi\cdot7/3)<F(14)<1/2$. To see the latter inequality, pair the term of index $13-i$ of $e^{14}$ with that of index $14+i$ for $0\le i\le13$. The ratio of the latter to the former is
$$
                  \prod_{k=1}^i \frac{14^2}{14^2-k^2}\ge1.
$$
The remaining upper tail is strictly positive.

For $n\ge13$ the CM ideal count gives $|a_n|/n^{14}\le d(n)/\sqrt n\le2$. Monotonicity and the ratio between consecutive terms of the truncated exponential give $F(2\pi n/3)\le2 e^{-2n}(2n)^{13}/13!$. The bound from one $n$ to the next has ratio at most $e^{-2}(1+1/13)^{13}<1/2$. The absolute tail is therefore at most $8(26/e^2)^{13}/13!<1/12$. For the last inequality use $e^2>7$, $(26/7)^3<54$, $26/7<4$ and $8\cdot4\cdot54^4<13!/12$. The three possible deductions from the initial term sum to at most $1/2+1/\sqrt7+1/12<99/100$. Thus $L(\psi^{27},14)>0$.

The exponent $m=13$ has the same complete old torus character as $m=1,7$, including the ramified uniformizer action; the full finite projected test factor is unchanged. The holomorphic discrete series contains the thirteenth angular type in the matching orientation, and equivalently its twelfth raising operator computes $13!J_{13}$ up to a nonzero frame factor. The toric period formula therefore gives $J_{13}\ne0$. The original $J_1$ vanishes, $J_7\ne0$ and all allowed types satisfy $m\equiv1\bmod6$, proving the assertion. In particular the first nonzero degree outside $7\mathbf Z$ is exactly thirteen. This uses fixed central values and does not require effective bounds for the first nonzero coefficient in a varying arithmetic progression.

As in the proof for seven, at any sufficiently large good inert $p$ the actual projected Heegner point at the thirteenth tame character has logarithm of valuation $13/(p+1)$ and is primitive in that local line. The old marking is transported by Frobenius. Use the linearized tame parameter at the special fiber with character $\rho$. Terms through degree thirteen on this disk equal those of the characteristic-zero horizontal expansion after the common unramified framing and linear tangent scaling modulo terms of degree greater than thirteen; equivalently use the tame-coordinate comparison on the original curve. Orthogonality kills the degree-seven term and leaves $(p+1)(\sigma J_{13})s^{13}$ times an unramified unit. The comparison is at a fixed finite order, so the algebraic differential, coordinates, and nonzero leading coefficients are integral units outside a fixed finite set. The finite stabilizer when thirteen divides $p+1$ has order prime to $p$. In particular the thirteenth-power period gives a second control character for the actual curve. It does not give the first-power logarithm, whose first differential vanishes.