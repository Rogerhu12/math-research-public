# The exact inert Rubin diagonal of the raw Kronecker array and congruences on its adjacent noncentral entries

**Proved intermediate result.** Fix $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$. Define the raw reference array by the same Kronecker kernel with the corresponding complete primary marked divisor for $b$. At each sufficiently large inert prime $p$, put $M=p+1$ and $m=jM$, $j\ge1$. For the geometric integral signed Rubin scalar of [R33](../../Astra-TwoSha-421b40c0-20261203/results/R33-exact-original-central-square-interpolation-and-residue-parity.md) and its finite nonzero marking constant $C$, the *raw* coefficients satisfy
$$
      C S_{m,m,d}=A^{\rm geom}_{d,p}(\vartheta^m) S_{m,m,b}.         \tag{1}
$$
Use the square root of $\ell$ matching the fixed complex and local markings in R33. Changing its sign can be incorporated into $C$. In particular the left raw coefficient is in $p^{(2+\delta)(1+v_pj)}\mathcal O$ with $\delta=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$. Here the comparison is on the fixed array itself and the reference may be zero.

## Matching the raw diagonal to the signed comparison

Put $\lambda_0=(1+i)^3$, $\alpha_a=a\bar\lambda_0$, $\Lambda=\beta\mathbf Z[i]$ with $\beta>0$, and $A_\Lambda=\beta^2/\pi_{\mathbf R}$. The positive primary divisor coefficients are $2\chi_a(N(1+\bar\lambda_0u))$ at $P_{a,u}=\beta(1+\bar\lambda_0u)/\alpha_a$, with their negatives at $-P_{a,u}$, as in [R17, first divisor formula](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md). For the references $a=1,3$ use precisely this formula, with the trivial character at $1$; the character of $E_3$ on odd primary generators is the pullback of the odd conductor-three character by norm, as in [#17 R16 §§2–4](../../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md). Let $L_a(m)=L(\bar\psi_a^{\,2m+1},m+1)$. Formula (2) in the [R69 integrality supplement](../../Astra-TwoSha-421b40c0-20261203/results/R69-supplement-integrality-of-the-original-raw-kronecker-array-at-all-good-primes.md), applied for $m>0$ on the diagonal, reads
$$
 S_{m,m,a}=-4m! A_\Lambda^{-m}
       \frac{\alpha_a^{m+1}}{\beta\bar\alpha_a^m}L_a(m).            \tag{2}
$$
Indeed the lattice summand at $z=-T+\lambda$ is $\bar z^{\,m}/z^{m+1}$, which is odd under negation. Combining $T=P$ and $T=-P$ therefore gives $-4$ times the original positive primary sum. Writing $z=\beta\gamma/\alpha_a$ gives the scalar in (2); the primary, nonzero Jacobi terms run over exactly the ideals in the primitive Hecke sum, since every odd Gaussian ideal has its unique primary generator and $\bar\gamma^m/\gamma^{m+1}=\bar\gamma^{2m+1}/N(\gamma)^{m+1}$. To justify this manipulation in the central range, first insert $|z|^{-2s}$ in the absolutely convergent half-plane and then continue: the Hecke argument is shifted by $s$ and the scale acquires $|\alpha_a/\beta|^{2s}$, equal to one at $s=0$. The sign $(-1)^{2m}$ of the Kronecker expansion is positive. For $a=1,3$ this construction and good-prime raw integrality use exactly the same torsion specialization and desmoothing as R69, since the reference divisors are integral, antisymmetric and supported on fixed nonzero prime-to-$p$ torsion.

For nonzero reference one gets from (2)
$$
 \frac{S_{m,m,d}}{S_{m,m,b}}
    =\ell\frac{L_d(m)}{L_b(m)}
    =\ell^{1/2-m}(R^\theta_m)^2 .
$$
R33, (1), identifies $C$ times this value with the geometric scalar. If the reference is zero, the R33 cleared equation (5) implies its target $\kappa_{d,m}$ also vanishes, since $\kappa_{b,m}=0$; the full marked central coefficient identity of R23/R33 identifies each $\kappa_{a,m}$ with a nonzero scalar times the corresponding central $L_a(m)$. Thus both raw diagonals vanish by (2), proving (1) in all cases. The signed scalar is an integral power series with order at least $2+\delta$ by #17 R16 §§5–6 and the unit comparison in R33. Since the principal character parameter has valuation $1+v_pj$ and $C$ is a unit outside finitely many fixed places, its divisibility in (1) gives the asserted raw bound. The same sources give that its order is finite; the assertion does not use identically vanishing of the signed scalar.

## A transfer at unbounded precision inside the multiples-of-four matrix

Choose any integer lift $\eta$ of the nonzero scalar $\eta_p$ in (1) of [R5](R5-inert-kronecker-block-and-its-exact-rank.md). On the integral model of the universal vectorial extension put $P=\mathcal D^{4p}$ and $Q=\eta^4\partial_U^4$. These operators preserve integral functions on the open model away from the marked fibers, commute, and $P-Q$ sends such functions into $p$ times the integral functions. Indeed $\mathcal D$ and $\partial_U$ are commuting invariant derivations and $\mathcal D^p=\eta_p\partial_U$ on the special fiber by R5. We use an unramified model at the sufficiently large inert primes (discard the fixed ramification of the marking field), so reduction modulo $p$ is reduction modulo the uniformizer. It follows by induction that $(P-Q)^H$ sends this integral algebra into its multiple by $p^H$ for every $H$. For arbitrary $m,H$ with $m\ge4pH$ and $H\ge1$, apply it to the actual integral $H_m$ in R5 and then apply $\mathcal D^{m-4pH}$ and evaluate at the identity. The binomial expansion is the congruence
$$
 \sum_{s=0}^H (-1)^s{H\choose s}\eta^{4s}(m)_{4s}
                       S_{m-4s,m-4ps,d}\equiv0\pmod {p^H}.           \tag{3}
$$
Here $(m)_e=m(m-1)\cdots(m-e+1)$. The étale index remains positive, so the extra row at zero used in R5 never occurs. The powers $4p,4$ keep both indices multiples of four when $4\mid m$.

In particular, if the usual $p$-primary group for $E_d/\mathbf Q$ is infinite, the signed augmentation order is even and at least $2+\delta\ge3$, hence at least four, by the same R16 comparison. Take $H=4(1+v_pj)$ and $m=j(p+1)$ with $m\ge4pH$. Formula (1) kills the $s=0$ term in (3), giving the forced relation
$$
 \sum_{s=1}^H (-1)^s{H\choose s}\eta^{4s}(m)_{4s}
                  S_{m-4s,m-4ps,d}\equiv0\pmod {p^H}.               \tag{4}
$$
For instance every $16\le j<p$ has $H=4$; all four coefficients in (4) are then $p$-units for sufficiently large $p$, since $m\equiv j\bmod p$. Each entry is off the diagonal and neither index is divisible by $p+1$ in this example when $p+1>16$. In this range the full relative precision survives. Indeed for $a=b=1$ or $3$ the proof of the two recurrences in R5 applies to its matching reference: its signed divisor equals $2(\delta_{\mathcal C}-\delta_{-\mathcal C})*V_b$, and the same finite Gaussian sum in R70, proof of (4), applies since $\chi_{-4}(b)\chi_b(8)=1$ for each reference. (At $b=1$ the odd sum consists of its single trivial term.) The complete reference differential has $f_b(0)\ne0$ by the weight-one reference calculation of #17 R16, so it is a unit at all sufficiently large primes. Substituting digits $a=b=i=j$ in R5, (3), for the reference gives
$
     S_{jM,jM,b}\equiv \eta_p^{2j}(j!)^2 f_b(0)\not\equiv0\pmod p,
                         \qquad 1\le j<p .
$
For weights outside this first digit range, if the reference is nonzero with valuation $w$, (1) allows replacing $H$ in (4) by $w+4(1+v_pj)$ whenever $m\ge4pH$. Without this size assumption, (1) still gives the full relative diagonal bound, whereas the displayed choice in (4) uses its absolute consequence only. The allowed $H$ is unbounded at a single fixed $p$ along $j=p^\nu$ for large $\nu$. In the opposite direction a violation of (4), for either original curve and any admissible weight, gives the usual finiteness disjunction at that $p$ by (1)–(3). The expressions are linear relations among entries. They do not by themselves specify the elementary divisors of any full-rank minor or prove such a violation at infinitely many primes.
