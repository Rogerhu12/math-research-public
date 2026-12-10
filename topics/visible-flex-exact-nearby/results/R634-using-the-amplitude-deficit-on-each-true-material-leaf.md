# Using the amplitude deficit on every true material leaf

**R634, proved for the R607 lock.** The complete joint first insertion of the [822 estimate](R634-the-full-first-insertion-on-both-physical-feet.md) has norm less than **752**, with its signed mean removed in the same units. This admits **176** more actual optical magnitudes in the solved exterior. With the [six physical directions](R634-six-physical-waves-inside-the-complete-exterior.md) the remaining Schur dimension is **33120**. The bounds 72.2, 363 and 581 for the solved block are retained in the original weak and two shifted fourth derivative norms.

## A contraction estimate before averaging over the gamma variable

In the notation of the 822 estimate we have, for either foot and any material leaf,
$$
 \|F_\sigma\|_{\ell^2(j\ge24576)\to L^2(du_\sigma/(2\pi))}<1.0073 .
$$
The real columns have both Fourier signs; take complex linear extensions. In particular any sequence of constant complex amplitudes inserted inside the columnwise real parts has operator norm at most its maximum modulus. This follows by orthogonality on the single label circle. Multiplying the output by a common real function costs only its supremum.

Use $x=\Omega s$ and the [exact gamma formula](R634-the-actual-finite-clock-on-both-angular-root-profiles.md), keeping its $A,B,y,M,\kappa$ notation. Here $M>.999995$ by the estimate there and $\kappa\ge3(24576)/4.59$. If both inward times are at least $.015$ everywhere on the leaf, the original derivative-diagonal estimate from the midpoint of the flat clock gives deviation at most
$$
 .000009+\frac{10}{216(.99969)(24576)(.015)}<.00004 .
$$

Otherwise take the nearer end and write $x$ in its inward orientation, conjugating as needed. Write $a,b$ for the infimum and supremum of this angle. The common-action inequalities in the 822 proof give $b/a\le1.21687/.73697$ and $a<4.59(.015)$, hence $a+b<.185$. With $v=\cot x,\ v_0=(\cot a+\cot b)/2$,
$$
 |\delta|=|v/v_0-1|\le\frac{\sin(b-a)}{\sin(b+a)}
 \le\frac{1.21687-.73697}{(1.21687+.73697)(1-.185^2/6)}<1/4.
$$
Consider interior leaves; the endpoint follows by the limiting estimate on finite columns.

For fixed gamma sample and frequency put $p=B y v_0/A,\ t=p/\sqrt{1+p^2}$ and $\nu=1/6$. Apart from the outside normalization $M^{-1}$, the amplitude is
$$
 c\sum_{k\ge0}\frac{(-1)^k(\nu)_k}{k!}
 \left(\frac{ip}{1+ip}\right)^k\delta^k,\qquad
 c=A^{-\nu}(1+ip)^{-\nu}.
$$
Here $(\nu)_k$ is the rising factorial. Since $A\ge1$ and $(1-t^2)^\nu\le1-\nu t^2$,
$|c|^2\le1-\nu t^2$. Use a single gamma sample across all frequencies. On a unit input $f$ write $d=\|(t_j f_j)_j\|_2$. The zeroth term costs at most $\sqrt{1-\nu d^2}$; all higher terms together cost at most $((4/3)^\nu-1)d$, since $t^k\le t$ and the powers of $\delta$ multiply the **output**. Thus the bound is at most
$$
 \sqrt{1+6((4/3)^{1/6}-1)^2}
$$
before gamma averaging. Apply the diagonal $M_j^{-1}$ to the input, then average. The result is below 1.0073. This estimate spends the norm deficit on the same input as the angular variation; the maximum of each term over unrelated frequencies is not used.

## Uniform price and actual removals

Put $b_*=1.0073$. In the noncollar region keep the full opposite-foot product, now bounded by $1.032b_*^2$. On the equal-foot pair subtract the integrated plane term exactly as before. Telescope the two factors using the old $.058$ difference and the new full norm. On the collars keep the full products and subtract the equal-foot plane pair. The two prices in the common factor $1/3$ are therefore
$$
 v=1.032 b_*^2+1.327(.058)(1+b_*),\qquad
 w=(1.032+1.327)b_*^2+1.327.
$$
The total is below $1.000003[40+1664v+54w]/3+4.46<752$, with both Jacobians, the original physical collars and the scalar-mean change. Nothing was removed from the higher histories or either positive map.

Decrease each of the first nine thresholds of the [direct seven-group proof](R634-two-direct-transmissions-and-the-smaller-finite-equation.md) by 11.14, retaining the final two. In the exact comparison only $d_i-822$ in those nine diagonals changes to $d_i^{\rm new}-752$. This is an increase: the derivative of the degree-seven expression for $d_i$ in its threshold is at most $2(3.141592)$ on the stated range, and $2(3.141592)(11.14)<70$. Thus the old six-wave positive-vector inequalities apply unchanged. Each frequency group uses the same lower endpoint, the same two physical arms and the same exceptional set.

For reproduction use the original [rational roster function](../notes/r508_physical_material_integral/r634_three_wave_first_return.py) with the same 37380 input from run 48539611437. In the module, set

```python
cuts=qs('3687.097 2296.7712 1715.70297 1508.43977 869.06133 1017.16903 660.71373 492.12027 208.43794 53.20484 18.37138')
```
and replace its expected retained length by 33123. In order the disjoint removal counts are
$343,214,152,121,196,36,56,624,2201,265,49$.
The retained and removed LF-terminated lists have SHA-256
51e35464f1458df01a3ce29871bb7b6a8ad56ef1a2f1c2474e340932a6905461 and
66c50196a58ac2ba38c7c9e6091da5b5ef78d3265eb38deb7994318448a756fe.
Hence the full remaining dimension with all three controls is $33123+3-6=33120$. Inverting that remainder and controlling the nonlinear equation are separate.
