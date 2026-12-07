# The two fixed orders of vanishing and the transverse unit in each original weight-$p$ coefficient

Take the [reciprocal pair of complete units](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Use the common $X(X^2+aX+b)$ family, with $b=112\cdot506^2$ fixed and $a_0=21\cdot506$. In this note $\phi_{\pm,a}$ denotes the entire normalized function with its original signed points continued as tame torsion sections. Define
$$
 M_\pm(a)=\partial_t\log\phi_{\pm,a}(0),\quad
 f_{\pm,p}(a)=[t^{p-1}]\,(\partial_t\log\phi_{\pm,a})(I(t)/t)^{-p},
 \qquad I(t)=\int_0^t(1+at^2+bt^4)^{-1/2}\,dt .
$$
Then the exact characteristic-zero orders of $M_+,M_-$ at $a_0$ are $2,3$, respectively. In particular both linear coefficients $g_1$ of the [quartic high correction](2026-12-07-the-whole-high-correction-on-the-quadratic-CM-source.md) vanish. For all sufficiently large inert $p$, the reduction of the *original* $f_{+,p}$ has order exactly $3$ and that of $f_{-,p}$ has order exactly $4$ in $a-a_0$. These are units in derivatives of orders three and four of precisely the low coefficients appearing in the [complete first-derivative formula](2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md).

## Relating the first nonzero normal derivative to a central Hecke value

Use a local period frame $\Omega(a)(\mathbb Z+\mathbb Z\tau(a))$ on the original elliptic curve. The complete logarithmic differential of $\phi$ is the sum of the translated completed zeta functions with the signed multiplicities. Indeed the difference is holomorphic and all its periods have zero real part, as in the proof for the twist by $11$. At the origin this identifies $M(a)$, up to a nowhere-zero frame, with the weight-one Eisenstein series summed over the original shifted lattice cosets. Concretely the completed zeta at the flat torsion mark $\Omega(r\tau+s)$ is the regularized sum of $1/u$ for $u=(n+r)\tau+(m+s)$, up to the common lattice scaling. This is the usual weight-one Eisenstein–Kronecker value; see [Bannai–Kobayashi–Tsuji, Definition 2.7 and Theorem 2.9](https://www.numdam.org/item/10.24033/asens.2119.pdf). Each completed torsion value in this frame is holomorphic in $\tau$: the period-linear correction to $\zeta$ at this mark is $r\eta_2+s\eta_1$ in terms of its holomorphic quasi-periods.

For a direct normal-derivative calculation, insert $(\operatorname{Im}\tau)^v|u|^{-2v}$ and continue in $v$ after differentiating in the domain of absolute convergence. With $R_k=\partial_\tau+k/(\tau-\bar\tau)$, the repeated raising of a summand gives
$$
 R_{2j-1}\cdots R_1
 \frac{(\operatorname{Im}\tau)^v}{u|u|^{2v}}
 =\frac{(1+v)\cdots(j+v)}{(\tau-\bar\tau)^j}
   \left(\frac{\bar u}{u}\right)^j
   \frac{(\operatorname{Im}\tau)^v}{u|u|^{2v}}.
$$
This follows using $n+r=(u-\bar u)/(\tau-\bar\tau)$; the formula for $j=0$ has empty products. At the CM fiber, after summing all primitive cosets with $\chi_\pm$, the right side at $v=0$ is a nonzero scalar times
$$
 L(\bar\psi_\pm^{\,2j+1},j+1).
$$
Indeed the sum is proportional to that over $v'\in\mathcal O_K\setminus\{0\}$ of $\chi_\pm(v')\bar v'^{\,2j+1}/|v'|^{2j+2}$, with the character zero on nonunits of the conductor. The unit quotient by $\pm1$ changes the normalization alone. At the chosen point $\tau'(a_0)\ne0$: the $j$-invariant $256(a^2-3b)^3/(b^2(a^2-4b))$ has nonzero derivative there. Thus changing from the raising operators to successive $\partial_a$ derivatives in the chosen frame is triangular with nonzero diagonal. The first nonzero central value in this order determines the exact order of $M_\pm$.

Both $j=0$ entries vanish, as established arithmetically for the complete units by the Selmer baseline. For the higher signs one has $W(\psi_\pm^{2j+1})=(-1)^j W(\psi_\pm)$: the primitive quadratic finite character stays the same, the generator of the conductor times the different is real ($2024\delta^2$), and the archimedean Gauss phase changes by $(-i)^{2j}=(-1)^j$. Hence the positive $j=1$ and negative $j=2$ entries vanish by the functional equation. The other required entries are established below without using a nonvanishing conjecture.

## The remaining zero by an exact modular-symbol identity

Let $f$ be the weight-four CM newform of level $49$ attached to the cube of the untwisted Hecke character. At $2$ its eigenvalue is $-5$, since $\alpha=(1+\delta)/2$ has norm two, its finite character at $\delta$ is $+1$, and $\alpha^3+\bar\alpha^3=-5$. Write $D=2024$ and $\chi=\chi_{-2024}$. Integration of the Fourier expansion and the primitive Gauss sum identify
$$
 \sum_{a\bmod D}\chi(a)\int_{a/D}^{i\infty} f(z)(Dz-a)\,dz
  =-\frac{D\tau(\chi)}{4\pi^2}L(f\otimes\chi,2).
$$
The equality follows initially by Mellin integration in a right half-plane and continued to the critical value. We verify an exact finite relation making the left side zero. Use the $56$ cosets of $\Gamma_0(49)$ represented by the matrices with rows $(1,0),(j,1)$ for $0\le j<49$ and by those with rows $(0,-1),(1,7j)$ for $0\le j<7$. For $P=X^2,XY,Y^2$ the $168$ coordinates represent the symbols $m(g,P)=(g\cdot P)\{g0,g\infty\}$, with $g\cdot P=P\circ\operatorname{adj}(g)$. The rows used are the inversion and triangle relations for $S=(0,-1;1,0)$, $U=(0,-1;1,-1)$, and $(T_2+5)m(g,P)$. In particular the row for $U$ sums $m(g,P)$, $m(gU,P\circ U)$ and $m(gU^2,P\circ U^2)$. For $T_2$, transform each absolute symbol by the three matrices $(2,0;0,1),(1,0;0,2),(1,1;0,2)$, transporting the homogeneous polynomial by the adjugate. This is the weight-four Hecke action by direct change of variables in the integral. Split every path into consecutive convergents of its two endpoints starting from infinity, an exact unimodular decomposition.

The [integer certificate](../scripts/check_minus_seven_fixed_contact_orders.js) builds all these rows and the full twisted input $(DXY-aY^2)\{a/D,\infty\}$. Fraction-free elimination over $\mathbf Q$ gives rank $166$. The input vector has largest absolute coordinate $88851$ and reduces to zero. Each row integrates to zero against $f$, proving $L(\bar\psi_-^3,2)=0$. As a check the same level-$49$ row space does not kill the distinct twist by the primitive character $\chi_{-8}$.

## The two nonzero central values

For the positive character take $r=3$, for the negative one $r=4$. In both cases the primitive weight-$2r$ CM cusp form of conductor $49\cdot2024^2$ has sign $+1$. If $a_n$ are its Hecke coefficients and $x=2\pi/14168$, splitting the Mellin integral at the Fricke fixed height gives the absolutely convergent equality
$$
 L(\bar\psi^{2r-1},r)=2\sum_{n\ge1}\frac{a_n}{n^r} e^{-nx}
                  \sum_{s=0}^{r-1}\frac{(nx)^s}{s!}.
$$
The [same certificate](../scripts/check_minus_seven_fixed_contact_orders.js) enumerates one representative modulo $\pm1$ for each principal ideal using $n=A^2+AB+2B^2$. For $\alpha=A+B(1+\delta)/2$, the integers $\alpha^j+\bar\alpha^j$ obey the recurrence with trace $2A+B$ and norm $n$. Half the signed sum of these traces is $a_n$. The $\delta$-factor is the quadratic character of $2A+B$ modulo $7$ since $2$ is a square there. The remaining factors are $\chi_{\pm8}(n)(n/11)(n/23)$. Zero on the nonprimitive entries is included throughout.

Directed integer intervals are used for $n\le100000$. The elementary enclosure $3.141592653589793238<\pi<3.141592653589793239$ can for instance be verified by the alternating series in Machin's formula. The alternating cubic and quartic Taylor bounds for $e^{-x}$ and successive multiplication give outward bounds for $e^{-nx}$. For $n>100000$, $|a_n|\le\tau(n)n^{r-1/2}\le2n^r$. Since $nx>43$, $(1+nx)^3e^{-nx/2}<1$. The neglected sum is bounded by $4e^{-100000/4600}/(1-e^{-1/4600})<10^{-4}$. With the outward enclosures this proves
$$
 1.02<L(\bar\psi_+^5,3)<1.03,\qquad
 0.90<L(\bar\psi_-^7,4)<0.92 .
$$
This finishes the characteristic-zero orders. The algebraic equality $M_\pm'(a_0)=0$ also implies $g_{1,\pm}=0$ by (3), (4), and (6) of [the complete normal-derivative comparison](2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md).

## The same original coefficients in characteristic $p$

In the integral tame local family, put $H=[t^{p-1}](1+at^2+bt^4)^{(p-1)/2}$. Coefficient extraction gives
$$
 f_{\pm,p}(a)\equiv M_\pm(a)^p-H(a)M_\pm(a)\pmod p .
$$
Indeed $\partial_t\log\phi_{\pm,a}=-\sum_\beta m_\beta\beta/(1-\beta t)$ so its coefficient of $t^{p-1}$ reduces to its constant to the $p$-th power. In $(I/t)^{-p}$ every positive coefficient of degree below $p-1$ is zero modulo $p$, and the coefficient at $p-1$ is $-[t^{p-1}]h=-H$. To see the latter, remove $([t^{p-1}]h)t^{p-1}/p$ from $I/t$ before raising to $-p$, leaving an integral truncation; only the term linear in the removed coefficient contributes. This also proves integrality in the family.

At the fixed CM fiber $H$ has a simple zero by (4) of the normal-derivative comparison, and the leading coefficients of $M_\pm$ remain nonzero after excluding finitely many rational primes. The two summands in the last congruence have different orders ($pr$ and $r+1$, $r=2,3$). Consequently the asserted orders $3$ and $4$ follow. In particular $\partial_a^3 f_{+,p}(a_0)$ and $\partial_a^4 f_{-,p}(a_0)$ are units for all sufficiently large inert $p$. The original third digit in the usual Selmer bound uses $f_{\pm,p}(a_0)$ and its **first** derivative. A deduction from the full bad-Selmer conditions to the vanishing of these respective higher derivatives is still missing.
