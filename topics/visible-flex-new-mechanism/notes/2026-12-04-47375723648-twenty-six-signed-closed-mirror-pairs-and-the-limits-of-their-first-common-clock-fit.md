# Twenty-six signed closed mirror pairs at the larger negative shoulder

The full 16384-label terminal state of the new shoulder gives the following physical data at $s=0.30$. The turning angle is measured from the outward horizontal direction as each meridian runs from pole to shoulder. The two radial tangents at the joining circle therefore point opposite the shoulder development. The shape convention is $dN$ for the same outward normal on both pieces.

| Mirror | Horizontal radius | Height | Turning angle | Latitude curvature | Meridian curvature |
|---|---:|---:|---:|---:|---:|
| $u=0$ | 1.6221782916025782 | 0.2999988224539288 | 1.5758184998398996 | 2.697533513183506 | $-0.017942316476684116$ |
| $u=\pi/2$ | 0.4695464905081128 | 0.29879991231655606 | 1.7315049662591013 | 0.08357223984544301 | $-0.579139677116589$ |

At both points $P_j=1.1722250421807228$, $v_j=0.015880853162135875$ in the original shoulder direction, and $K_j=-0.0484$. The mixed curvatures have absolute value below $10^{-16}$. The native angular tangent differs from the frame tangent by at most $6.49\,10^{-10}$ on these two axes. These are reads of the archived finite hard opening.

## Two spatial meridians

The calculation tested 18 pairs of signed turning functions, two endpoint speed scales and two linear objectives, for 72 geometric programs. The program fits the two independent endpoint displacements, a common physical arclength, both terminal curvatures and the polar height. It varies the common tube scale within $[0.3301,0.34]$. It also enforces sampled support planes for the origin-centered position bound. Their intersection is a polygon, so these planes alone cannot certify the radius of either complete meridian.

Twenty-six distinct returned geometric solutions obey these linearized-in-the-speed endpoint equations. The remaining clock program used a continuous piecewise-linear $w$ and the common physical radius
$
 P(\rho)=\rho-\int_0^\rho(\rho-a)w(a)n_0(a)n_1(a)\,da.
$
This shares the signed Gaussian curvature and gives $\ell_i=w n_{1-i}/P$ across a zero of either signed meridian curvature. The program imposes both terminal moments, the polar and rim values of $w$, positivity of $P$ on the working grid, and $w\ge0$ wherever the two axial principal curvatures have opposite signs. It confines the other nodal values of $w$ to $[-12,12]$. None of the 26 returned curves yielded a feasible clock in this discretization, even with an auxiliary slack on the transverse curvature inequalities. No fourth-column frame test or independent whole-curve read followed. This result neither excludes a clock outside this finite search nor excludes a different pair of meridians on the same true hard opening.

The result archive records the returned radius and height of each geometrically closed case, its input heading parameters and its clock status. Curves with an unsuccessful clock were not written as separate coefficient arrays. A subsequent joint calculation must retain the spatial states independently of clock selection.

## Receipt

Run [47375723648, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/47375723648), job `145190166612`, completed in 3749517533 ns internally and 4284466939 ns externally. The input shoulder was only read. The main trigger was `84bbc6c9edbb3d06182ef9226314056cbaa6bab8`. Source blobs were `849f260a5b94a47324cf40f2ad6d382f15be2702` and `b1f4c3a7ddb380ea11f3ead1719782ee0e82193c`, configuration `101b3d6c60fc93018903aecf36803b2437213eb0`, and workflow `98ddc0044224332eea77ca755341fa12ceac9507`. Summary `d5f7bb5f5cba31272eeffaba235e05478a905bac3aef5df1b246a5aa20c19a7d` has 10590 bytes. Artifact `15861408597` has 1979 bytes and SHA-256 `01edfbe5bda5480c9ff54de4cb6c38345d89d03a78e84a4f70d79d4714153e08`.
