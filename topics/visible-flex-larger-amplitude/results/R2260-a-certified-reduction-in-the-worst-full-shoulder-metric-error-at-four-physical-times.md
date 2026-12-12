# R2260. A certified reduction in the worst full-shoulder metric error at four physical times

At each of four fixed times, the fourth R2200 physical position fit reduces the maximum relative spectral Gram error over the entire R2151 shoulder by at least 25 percent. At the two early times the reduction is at least 38 percent. Both surfaces are compared to the same initial R2151 metric at the original material labels. The bounds include both the waist and the cap seam, and every tangent direction.

| Time | Original R2151 maximum error (ppb) | Fourth R2200 maximum error (ppb) |
|---|---:|---:|
| .015225383132953851 | [2.58646, 2.78923] | [1.41839, 1.55128] |
| 5/256 | [2.43816, 2.63287] | [1.36917, 1.49908] |
| 1/2 | [.64810, .71987] | [.36046, .42148] |
| 1 | [.83890, .92045] | [.53746, .61268] |

For the initial metric $g_0$ and either current metric $g$, the error measured here is $\sup_{p,v\ne 0}|(g-g_0)_p(v,v)|/(g_0)_p(v,v)$. The comparisons follow by dividing the new upper endpoint by the original lower endpoint at the same clock. The waist or its adjacent radial interval attains the largest local upper bound on the fourth surface at every tested clock. These positive lower bounds also quantify the remaining discrepancy of these four fixed shapes.

## Continuous enclosure

Use the 625 radial intervals and the finite three-component position controls of R2252. In each interval retain its fixed degree-16 longitude frame $W$. The symmetric matrix $B=W(g-g_0)W$, after the separately enclosed waist tail is removed, has radial degree at most 118 and angular degree at most 288. The original surface uses zero waist correction. On 224 radial Lobatto intervals and 768 uniform quarter-turn longitude intervals, measure the matrix and the absolute allowance for the evaluated jets and Gram products. [R2252 native program](https://github.com/Rogerhu12/math-research-public/blob/8a55ab1bf66227b18c6238426f34c2f05e323e3f/.github/workflows/larger-6b811939-osc-frozen-metric.yml)

At each frozen grid longitude choose a matrix polynomial $P_d$ of degree $d=7,14,28$ from the sampled radial cosine transform. Its frozen binary64 coefficients define the test exactly. Let $u_d$ be the largest certified node norm of $P_d$ and $r_d$ the largest certified node norm of $B-P_d$. For fixed longitude the radial supremum is bounded by
$$
  \sec(d\pi/448)\,u_d+\sec(118\pi/448)\,r_d .
$$
This follows by applying the scalar cosine norming inequality to $v^\top P_dv$ and $v^\top(B-P_d)v$ for every unit vector $v$. Taking the best of the three degree bounds, the degree-288 longitude norming factor $\sec(288\pi/3072)$ covers the full angular circle. Only the true defect $B$ is extended across longitude. The test coefficients may be chosen independently at each frozen longitude.

Apply the original absolute waist-tail allowance and divide by $1-\sup\|Wg_0W-I\|$. The opposite side of each interval follows from the largest certified node norm divided by $1+\sup\|Wg_0W-I\|$, after subtracting evaluation and waist-tail errors. The positive lower bounds for the *original* metric now separate from the upper bounds for the modified metric at every time in the table.

## Reproduction

Use the four immutable R2200 fourth-level control archives in run 48925013981, angular order 128 for the polynomial bulk, the separately bounded untruncated waist Fourier coefficients, and the three radial surrogate degrees above. Each job writes a JSON record covering the original and modified surfaces on every radial subinterval. [Immutable native_fourth.py program](https://github.com/Rogerhu12/math-research-public/blob/8edf0a77a24af6123592e579221d2996f3a8514f/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Public run 48949894898](https://github.com/Rogerhu12/math-research-public/actions/runs/48949894898)

| Clock index | Job | Native JSON SHA-256 |
|---|---:|---|
| 0 | 150554354879 | 824604a92696caa971216b16b0eb8f540fc275aab0b04d989564225aa36891c9 |
| 1 | 150554354893 | 2e229fd956ed707f7ed702fb102587f4a51b746d03a1589c9cc9933b1ded5c50 |
| 2 | 150554354691 | eddd3139d2a15f8efcce18497e3948d7770fb2cbd424372103c4dfd7684cbd42 |
| 3 | 150554354875 | ad00be3ba25f334d3c9e60d93620d243b8dc8300fbc576675df8868ccc07406c |
