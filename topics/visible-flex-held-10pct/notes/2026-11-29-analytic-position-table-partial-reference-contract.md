# Complete position-table and center posterior from a paid partial reference

## The new responsibility

This entry consumes the already computed 576 inverse-average point enclosures,
their complete 48-panel prefix sums and remainders, the paid 24 continuous
transition ranges, and the new uniform partial interpolation kernel. It makes
new outer-position reference queries and compares the resulting true integral
with every actual stored position-table row and every actual center column.
The input is the initial M40 coefficient vector of the actual `f953` restart.
It is not the subsequently changed final Newton vector or a lambda-one field.

The target is the true integral definition of the material curve. The original
finite position routine and its separately supplied first and second jets are
not declared derivative-consistent. A comparison of its saved constructor
table also does not certify every later finite partial query or sector-rotation
operation. These distinctions are retained in the executable report.

The original material definition is the frozen
`scripts/resume_transfer/material_flattened_support_core.py`, SHA256
`1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20`.
The true normalization identity is [R95](../results/R95-actual-core-normalization-from-positive-inverse-average.md).
The complete parameter mass bound used below is the one proved in
[R97](../results/R97-complete-prefix-c2-in-common-physical-material-angle.md).
The quadrature remainder framework is [R106](../results/R106-material-core-Gauss12-measure-remainder.md).
Their old numerical inputs or ideal kernels are not recomputed.

## 1. The same complete physical input

Let $L=\pi/3$, $T=2L$, and let $a_j$, $1\le j\le40$, be all the actual
independent physical support coefficients, including $a_1=q$. Put

$$
m_j=3j,\qquad d_j=1-m_j^2,\qquad
\rho(\phi)=1+\sum_{j=1}^{40}d_ja_j\cos(m_j\phi).
$$

The complete actual sufficient bound
$\rho_-:=1-\sum_j|d_ja_j|>0$ is retained. The inverse normal angle at
$u=L+z$ is $\phi_0(u)=L+v(z)$, where

$$
v+\sum_{j=1}^{40}\frac{(-1)^jd_ja_j}{m_j}\sin(m_jv)=z.
$$

The true inverse is odd and strictly increasing. Each new nonzero point is
enclosed by an exact rational residual divided by $\rho_-$. The search bracket
is $[\max(0,z-A_{\rm arc}),z+A_{\rm arc}]$, where
$A_{\rm arc}=\sum_j|d_ja_j|/m_j$. The rational iteration is only a proposal
mechanism; convergence of that iteration is not used as a proof. At $z=0$ the
exact inverse is zero. This explicitly handles the protected center, where
the older transition-only positive initial bracket was not applicable.

At fixed material $u$,

$$
v_{a_j}(z)=-\frac{d_j\sin(m_j(L+v(z)))}{m_j\rho(L+v(z))}.
$$

No gauge, logarithmic parameter, or solver `pscale` transformation is applied
to these columns. A later solver-coordinate application must add its own
complete chain rule.

The actual $S$, $b$, $\lambda$ and $k=1/2$ are their captured binary64 values
interpreted as exact rationals. The material window remains the original
degree-nine, $C^4$ transition

$$
W(t)=126t^5-420t^6+540t^7-315t^8+70t^9,
\qquad t=(z-S)/b.
$$

It is extended by zero on $z\le S$ and one on $z\ge S+b$.
The halfperiod and period remain the true irrational $\pi/3$ and $2\pi/3$.
Their narrow rational enclosures come from the already frozen elementary
Machin/Taylor source. They are never replaced by the original literal period
without an explicit collar.

## 2. Arbitrary inner upper limits from the existing 576 points

On each of the 48 exact transition half-panels, put $h=b/48$. The existing
point boxes enclose all 41 integrands

$$
g_0(z)=v(z)W'(z),\qquad
g_j(z)=v_{a_j}(z)W'(z),\quad1\le j\le40,
$$

at the twelve literal normalized nodes $u_i$. Here $W'$ denotes the material
derivative, including the factor $1/b$. These point boxes are read in their
complete original order and verified by compressed and uncompressed hashes;
they are not recomputed.

Let $\ell_i$ be the exact Lagrange polynomials at those twelve nodes and
$W_i(\tau)=\int_0^\tau\ell_i(s)\,ds$. The new paid reference operator has exact
moments through degree 11. Its sixth-order Peano kernel is

$$
K_6(\tau,v)=\frac{(\tau-v)_+^6}{720}
 -\sum_i W_i(\tau)\frac{(u_i-v)_+^5}{120}.
$$

The complete rational calculation gives

$$
\sup_{0\le\tau\le1}\int_0^1|K_6(\tau,v)|\,dv
\le C_*:=\frac{53144623}{125000000000000000}.
$$

This upper-limit parameter $\tau$ is not the family time. The kernel proof
covers all endpoints, node boundaries and both sides of the diagonal; it does
not assume a sign for the kernel.

For a partial integral in the panel $[a,a+h]$,

$$
\left|\int_a^{a+h\tau}g_j(z)\,dz
 -h\sum_iW_i(\tau)g_j(a+hu_i)\right|
\le h^7C_* M_{6,j},
$$

where $M_{6,j}$ is the already paid bound from its containing original
24-panel interval. All these panels lie in a single closed polynomial
transition branch, with one-sided endpoint derivatives. No global
$D^6(vW')$ measure is asserted for the merely $C^3$ extended product.

The complete preceding 48-panel prefix and its previously paid remainder are
added to this new partial expression. Their finite-weight moment defects
remain in the inherited prefix errors. The new partial operator itself has
exact moments and therefore needs no additional low-moment defect term.
Negative interpolation weights are handled by full interval multiplication;
they are not treated as positive quadrature weights.

## 3. The complete true phase at a new outer node

Write $\chi=1-W$ and $C(z)=\int_0^z\chi(s)\,ds$. The R95 identity is

$$
\Omega_0(z)=kC(z)-v(z)\chi(z)-\int_S^zv(s)W'(s)\,ds,
$$

$$
\Omega_j(z)=-v_{a_j}(z)\chi(z)-\int_S^zv_{a_j}(s)W'(s)\,ds.
$$

The integral terms vanish in the protected region. The complete true beta
intervals are inherited from the actual 48-panel result at the same input:

$$
\beta_j=-\frac{\Omega_j(S+b)}{L-S-b/2}.
$$

The true positive-half-sector phase offset and all its independent physical
derivatives are

$$
\Phi_0=v+\lambda[\Omega_0+(z-C)\beta_0],\qquad
\Phi_j=v_{a_j}+\lambda[\Omega_j+(z-C)\beta_j].
$$

The true angle is $L+\Phi_0$. Two exact simplifications are used. In the
protected interval,

$$
\Phi_0=(1-\lambda)v+\lambda kz,
\qquad \Phi_j=(1-\lambda)v_{a_j}.
$$

In the complement, normalization gives

$$
\Phi_0=v+\lambda\beta_0(z-L),
\qquad \Phi_j=v_{a_j}+\lambda\beta_j(z-L).
$$

Thus no unnecessary subtraction of an independent enclosure for
$\Omega(S+b)$ is introduced. The absolute $L$ in the phase and in the
normalization is the true halfperiod, not its binary surrogate.

Set $\nu=e^{i(L+\Phi_0)}$. The complete true position-integrand columns are

$$
t_0=i\nu,\qquad t_j=-\nu\Phi_j\quad(1\le j\le40).
$$

They are enclosed by the frozen degree-200 rational sine/cosine Taylor
routine with its explicit remainder. No accuracy property of NumPy or a
library complex exponential is assumed for this reference.

## 4. Complete local sixth derivatives for the outer integral

The new reference half-grid consists of 32 equally spaced intervals ending at
a rational midpoint $\overline L$ of the true halfperiod interval, with both
$S$ and $S+b$ inserted. It therefore has 34 panels and retains the complete
counterpart of the original 64-cell grid. It does not discard any of the
actual 69 literal outer-grid targets; these will be queried by the partial
operator.

On each panel, the exact signed differential polynomials for
$\kappa_0=1/\rho$ are evaluated on its full inverse-normal-angle interval.
Their derivation uses

$$
D_u=-\rho_\phi x^3\partial_x
 +x\sum_{r\ge1}\rho_{\phi^{r+1}}\partial_{\rho_{\phi^r}},
\qquad x=1/\rho.
$$

All 40 Fourier modes and all required normal derivatives are retained.
Partial Bell polynomials and Leibniz then give all base physical phase
derivatives through order six. This is a new local evaluation for this
complete M40 input, not a copied R102 numeric bound from a different field.

Let $A_r=D_u^r\kappa_0$, $W_r=D_u^rW$, and $\chi_r=D_u^r\chi$.
For $0\le r\le5$, the true material curvature derivatives are enclosed from
the exact identity

$$
D_u^r\kappa_\lambda
 =(1-\lambda+\lambda W)A_r
 +\lambda\sum_{\ell=1}^r\binom r\ell W_\ell A_{r-\ell}
 +\lambda k\chi_r+\lambda\beta_0W_r.
$$

For physical column $j$, put $B_{j,r}=D_u^{r+1}v_{a_j}$. The analogous
complete derivative is

$$
D_u^r\kappa_{\lambda,a_j}
 =(1-\lambda+\lambda W)B_{j,r}
 +\lambda\sum_{\ell=1}^r\binom r\ell W_\ell B_{j,r-\ell}
 +\lambda\beta_jW_r.
$$

Every interval is confined to a single original window branch. Exact
power-to-Bernstein bounds supply its polynomial window derivatives. Since
$W$ has four matching derivatives, $\kappa_\lambda$ and its physical
parameter columns are $C^4$ at the true window joins. The position integrands
are therefore $C^5$ and piecewise $C^6$; their sixth derivative measures have
no join atoms. The actual outer panels are split at those joins in any case.

If $K_r\ge|D_u^r\kappa_\lambda|$, set $T_0=1$ and recursively

$$
T_{r+1}=\sum_{\ell=0}^r\binom r\ell K_\ell T_{r-\ell}.
$$

Then $|D_u^r\nu|\le T_r$. With
$Q_{j,r}\ge|D_u^r\Phi_j|$ for $0\le r\le6$, the complete sixth derivative
bounds are

$$
M_{6,0}=T_6,\qquad
M_{6,j}=\sum_{\ell=0}^6\binom6\ell T_\ell Q_{j,6-\ell}.
$$

For $r\ge1$, $Q_{j,r}$ comes from the complete preceding curvature formula.
In the protected piece $Q_{j,0}$ uses $(1-\lambda)|v_{a_j}|$ on the local
range. Elsewhere the proved full phase mass bound is used:

$$
|\Phi_j|\le(1+\lambda)P_j,\qquad
P_j=\frac{|d_j|}{m_j\rho_-}.
$$

If $\overline L$ lies slightly above the true $L$, the explicit complement
formula additionally gives $P_j+\lambda|\beta_j|\delta_L$, where
$\delta_L$ is the halfwidth of the true halfperiod enclosure. The code uses
the maximum of these two rigorous bounds, so the tiny midpoint collar never
relies on a theorem outside its declared exact sector.

The partial interpolation operator is applied again to the complete complex
position integrands. Its remainder is $h^7C_*M_{6,j}$ in complex Euclidean
norm. The implementation encloses that disk in a Cartesian interval box,
which is conservative. Summing full preceding panels and the one partial
panel yields an enclosure $H_j(z)$ for every required upper limit, where

$$
H_j(z)=\int_0^z t_j(L+s)\,ds.
$$

## 5. Reflection, the actual complete outer grid, and true centering

Every cosine support mode has frequency $3j$ and the window is symmetric
about the same true $L$. Consequently

$$
\phi_\lambda(L-z)=L-\Phi_0(z),\qquad
\phi_{\lambda,a_j}(L-z)=-\Phi_j(z).
$$

For all 41 columns, including the geometric one, this gives the same identity

$$
t_j(L-z)=-R\,\overline{t_j(L+z)},\qquad
R=e^{2iL}=-\frac12+i\frac{\sqrt3}{2}.
$$

Let $P_j(u)=\int_0^u t_j(v)\,dv$. Direct substitution, retaining the
orientation of the left integral, gives

$$
P_j(L)=-R\overline{H_j(L)},\qquad
P_j(2L)=H_j(L)-R\overline{H_j(L)},
$$

$$
P_j(u)=
\begin{cases}
R[\overline{H_j(L-u)}-\overline{H_j(L)}],&0\le u\le L,\\
H_j(u-L)-R\overline{H_j(L)},&L\le u\le2L.
\end{cases}
$$

An outward integer square root encloses the exact $R$. It is not computed by
the original floating sector rotation. With $\Lambda_0=1$ and the complete
physical phase bound $\Lambda_j$ above,

$$
|H_j(z_1)-H_j(z_2)|\le\Lambda_j|z_1-z_2|.
$$

This pays both $H_j(L)-H_j(\overline L)$ and the change from the exact offset
$|u-L|$ to its rational reference query. Every actual nonterminal literal
grid point is verified to lie strictly inside the true period. At an
unresolved halfperiod sign, both valid reflection formulas are enclosed.
At $u=0$ the integral is exactly zero. The final stored row, at the literal
binary period, is compared **directly with $P_j(2\pi/3)$**. This comparison
includes its endpoint mismatch; it does not invoke an unproved continuation
outside the true material period.

Let $\widehat P_{i,j}$ be each original binary complex table value and let
$E_{i,j}$ bound its full complex distance from this true target. Let
$E_{T,j}$ be the final-row bound. The previously paid actual center equation
residual supplies $\delta_j$ such that

$$
|\widehat c_j-c_j|\le C_j:=\delta_j+E_{T,j}/\sqrt3,
\qquad c_j=\frac{P_j(2\pi/3)}{e^{2\pi i/3}-1}.
$$

The centered table then satisfies

$$
|\widehat c_j+\widehat P_{i,j}-c_j-P_j(u_i)|\le C_j+E_{i,j}.
$$

The actual output comparison includes original binary affine-node placement,
inner approximation, elementary functions, products, outer sums, cumulative
sums and real center projection. It does not assume separate error estimates
for those original operations. The final-row target is the true endpoint as
specified above, not the original `evaluate()` sector rollover.

For a collection of per-column maximum errors $E_j=\max_iE_{i,j}$, the
reported complete norm is $\sqrt{\sum_{j=0}^{40}E_j^2}$. It bounds the
41-column error at every table row. It is not the Frobenius norm of the entire
69-by-41 table; those two quantities are not conflated.

## 6. Execution and evidence boundary

The independent executable is
`scripts/resume_20261128/analytic/actual_material_position_table_posterior.py`,
SHA256 `7b57f49ce1a5b3b785ac4b1db38da62106efe428d74f8bb917c85d37b96496a8`.
Its final source-only compilation returned exit 0 (`d7a340`). An earlier
unfrozen draft had one missing closing parenthesis and failed syntax
compilation (`576268`); no input or point computation occurred in that check.

The original input, all inherited reports and full scientific archives are
hash-bound. New points, complete local ranges, cumulative error columns and
all actual table comparisons are written to ordinary ext4, with per-panel
gzip flush/fsync and final full decompression hash checks. Only source,
proof, provenance and a small scalar execution receipt belong in Git.

No success is inferred from compilation or a partial panel record. No original
core, field, RHS, Jacobian, BVP, old rule kernel, old R102 input, or old 576/288
point computation is run by this entry.

## 7. Actual complete return

The single actual invocation was TTY `62442`, initially returned by tool chunk
`504f59`. It completed with tool chunk `1e4c63`, exit 0. Its elapsed time was
346.2945528269993 seconds and maximum RSS was 62816 KiB. All 34 outer panels,
408 new outer rule points, 35 new outer endpoints, all 69 actual position rows,
and all 41 columns were included. The complete gzip outputs were closed and
their full decompressed byte hashes verified before the final report.

The outward scalar results are:

| Actual-versus-true quantity | Geometry | Physical $q$ | Highest physical column | Largest physical column | Complete 41-column norm |
|---|---:|---:|---:|---:|---:|
| Endpoint at true $2\pi/3$ | 8.61761672969e-9 | 7.40068372062e-6 | 0.0531434435319 | 0.0531434435319 | 0.110051956159 |
| Center, including normalization residual | 4.97538355192e-9 | 4.27278673838e-6 | 0.030682381429 | 0.030682381429 | 0.0635385265137 |
| Maximum over the complete stored position grid | 9.95076602526e-9 | 8.54557344525e-6 | 0.0613647625481 | 0.0613647625481 | 0.127077052384 |
| Maximum over the complete centered position grid | 1.49261495772e-8 | 1.28183601837e-5 | 0.092047143977 | 0.092047143977 | 0.190615578898 |

These are rigorous upper bounds, not measured errors. The complete physical
columns have much wider sixth-derivative remainder bounds than the geometric
column; none is omitted, silently scaled by solver coordinates, or called an
accuracy certificate stronger than the displayed bound. The geometric result
is an actual table-and-center posterior at this one initial coefficient vector.
It is not a BVP acceptance, a final Newton coefficient result, or a certificate
for arbitrary original floating partial-position calls.

The complete report is
`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/analytic-M40-position-grid-center-posterior-20261129-a/report.json`,
SHA256 `5c85de6d6c386cb6232271eb4dc0bf6bf3cea950241f9e4abdb1a1a7ec2531a8`.
The accompanying small JSON receipt gives all six complete external artifact
paths, lengths, and SHA256 values. Complete scientific point, derivative,
prefix, and per-column arrays remain outside Git.
