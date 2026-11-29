# A continuous true-position provider from complete paid data

## Outcome and scope

The independent `PaidTrueMaterialPosition` provider now consumes the actually
returned complete M40 position reference, including all 408 outer point boxes,
34 continuous derivative/remainder records, complete prefixes, true halfperiod
and complete physical input identity. It provides strict true-position boxes
at exact material coordinates and over entire closed coordinate intervals.
It does not call an original core, perform another inverse or phase evaluation,
regenerate a reference point, or recompute a kernel.

This provider concerns the true integral field at the actual **initial** M40
coefficients. It does not evaluate the original floating partial routine, give
an error bound for an unobserved call to that routine, or transfer this input's
numeric bounds to the later final Newton vector or lambda-one field.

The complete construction and true-field identities are in
[the position-table posterior proof](2026-11-29-analytic-position-table-partial-reference-contract.md).
That proof and its actual source remain unchanged. The present work makes its
arbitrary-upper-limit formula a reusable continuous consumer and records one
genuine new closed-interval query.

## API and exact material coordinates

The source is
`scripts/resume_20261128/analytic/paid_true_material_position_oracle.py`,
SHA256 `d1b395d4ffe6b3d6a0d7b3e4df6eedd4d468c4c8092497999abdc4f672b98b13`.
The main class accepts the actually completed report whose SHA256 is
`5c85de6d6c386cb6232271eb4dc0bf6bf3cea950241f9e4abdb1a1a7ec2531a8`.

| Method | Exact input | Guaranteed target |
|---|---|---|
| `at_fraction(r, sector=0)` | Rational $r\in[0,1]$ | True centered position and all independent physical columns at $u=(2\pi/3)r$ |
| `at_material_angle(u, sector=0)` | Rational $u$ inside the proved true sector | The same complete target at the given material angle |
| `enclose_fraction_interval(left, right, sector=0)` | Entire closed rational interval in $[0,1]$ | Every true centered position and physical column throughout that interval |
| `enclose_material_angle_interval(left, right, sector=0)` | Entire rational interval inside the proved sector | The same complete continuous enclosure at fixed material-angle coordinates |

`sector` is exactly one of 0, 1, 2. Its rotation uses the exact algebraic
$e^{2\pi i/3}$ and an outward integer-square-root enclosure. Floating and
boolean query values are rejected; callers must state the intended rational
value. The true endpoint is available through `at_fraction(1)` rather than
passing a binary approximation to $2\pi/3$.

The coordinate $u$ is the physical material coordinate of this core. Neither
the normalized fraction nor the partial-integration upper limit is family
time or the computational chart angle $\psi$.

All outputs contain 41 complex interval columns: geometry followed by all
40 independent physical support derivatives, including $q=a_1$ and the highest
mode. No logarithmic or solver scaling is applied. The physical columns are
the true derivatives enclosed by the paid point data, not derivatives of the
interpolation polynomial used to represent those data.

## Why the queries cover the whole continuous domain

Let $L=\pi/3$ and $H_j(z)=\int_0^zt_j(L+s)\,ds$. For every reference panel
$[a,a+h]$, the paid exact antiderivative weights and its uniform Peano bound
give, simultaneously for every $\tau\in[0,1]$,

$$
H_j(a+h\tau)\in\mathcal P_j(a)
 +h\sum_iW_i(\tau)\mathcal T_{i,j}
 +\mathcal B\bigl(E_{a,j}+h^7C_*M_{6,j}\bigr).
$$

Here $\mathcal P_j(a)$ is the full stored interval prefix, $E_{a,j}$ its
complete accumulated Peano remainder, $\mathcal T_{i,j}$ the paid complex
point boxes, and $\mathcal B(e)$ a complex Euclidean error disk of radius $e$.
The implementation conservatively encloses that disk by a Cartesian box.
All signs of the exact interpolation weights are retained. Full preceding
panels, the one partial panel and all physical columns are included.

The reader does not infer continuity from samples. The continuous sixth
derivative bounds and all-upper-limit kernel already prove this formula on
the whole panel. The reader checks complete panel coverage, exact node
locations, full column sizes, and the exact cumulative error recurrence. Both
compressed and decompressed scientific archives are verified before queries.

The complete true reflection and centering identities then give every point
in the sector. In particular, with
$R=-1/2+i\sqrt3/2$,

$$
P_j(2L)=H_j(L)-R\overline{H_j(L)},\qquad
c_j=\frac{P_j(2L)}{R-1}.
$$

The reciprocal used here is exactly

$$
\frac1{R-1}=-\frac12-i\frac{\sqrt3}{6}.
$$

The rational midpoint of the true halfperiod is used only as a reference
query location. Its collar is explicitly bounded using
$|t_0|=1$ and the complete physical phase norm bounds $\Lambda_j$ already paid
on the panels. At the exact sector endpoints the algebraic identities
$\Gamma(0)=c$ and $\Gamma(2L)=Rc$ are used. Near an unresolved halfperiod sign,
both correct reflection formulas are enclosed.

For an exact fraction interval $[r_-,r_+]$, let
$r_c=(r_-+r_+)/2$. The true material halfwidth is at most
$L_+(r_+-r_-)$, where $L_+\ge L$. Since

$$
\left|\frac{d}{du}\Gamma_j(u)\right|\le\Lambda_j,
$$

the midpoint box expanded by
$L_+(r_+-r_-)\Lambda_j$ covers **every** point in the interval. The same proof
uses $(u_+-u_-)/2$ for a literal material-angle interval. True sector rotations
preserve this Euclidean bound. This argument permits crossing internal panel
or window joins; it does not require all interval points to share one
interpolation polynomial.

## Complete input and source identity

The provider verifies the complete prior report and producer source, then its
actual rule/table capture, input binding, all inherited reports, exact partial
operator, original rational primitive, execution-root owner, and complete
coefficient C-byte identity
`2ebd67611f83bd6120094a130994247fbe460883eb690c44dab7b668b6b3b411`.
The 408 point records are matched to all 34-by-12 exact locations; every
34-panel record retains its continuous derivative contract and all 41 error
columns. No old 576 point file needs to be reevaluated: its uncertainty is
already included in the new outer point boxes.

This is deliberately a strict consumer of the actually completed initial M40
result. A later coefficient vector requires its own actual capture and newly
paid numerical reference. Similar parameter count or a matching filename does
not permit reuse of these numeric bounds.

## Actual new interval query

An initial write attempt failed when the ordinary repository filesystem had
zero free space, leaving only a zero-byte new draft. No compilation or query
ran from that empty file. After root relocated its own saved upload copies,
the complete source was written at its intended repository path; no alternate
source locator or API was added.

The final source-only compilation returned exit 0 (`af8965`). The one actual
new query was TTY `43375`, initially returned by tool chunk `c999d7` and
completed by `080207`, exit 0. It covered

$$
r\in\left[\frac1{10},\frac{100001}{1000000}\right],\qquad
\text{sector}=2.
$$

It took 3.475514662997739 seconds and 35300 KiB maximum RSS. No original or new
reference point was evaluated. The strict outward **enclosure diameters** are:

| Quantity | Geometry | Physical $q$ | Highest/largest physical column | Complete 41-column diameter norm |
|---|---:|---:|---:|---:|
| Exact interval midpoint | 4.21691193829e-8 | 3.70557988754e-5 | 0.259856457949 | 0.538324205836 |
| Whole continuous interval | 3.00409107816e-6 | 5.55813155550e-5 | 0.260690048307 | 0.540941384197 |

The interval width includes the true spatial variation across the query
interval. Neither row is an error measurement of the original floating
routine. The physical-column enclosures are conservative and are not called
tighter than the displayed values.

The full actual output is
`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/analytic-M40-continuous-position-query-20261129-a/report.json`,
SHA256 `e8998ef090f06d5a2045a9e47b848cec1396cfce7b9d842b8fce6947986f2acc`.
Its 41-column scientific boxes remain external. The small JSON receipt keeps
only source/input identities, execution facts and scalar summaries.
