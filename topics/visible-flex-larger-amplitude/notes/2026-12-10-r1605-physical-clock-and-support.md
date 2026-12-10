# Ordinary support and finite continuous clocks on R1600

The [strict support test](../scripts/r1605/ordinary.py) is the Python 3.12, python-flint 0.8.0 calculation of [R1605](../results/R1605-the-temporal-span-and-real-poles-of-a-closed-bending.md), with the angular variables in the rotating cylindrical basis. The scalar short certificate is identified below. The initial compact-domain inverse-radius Taylor functions agree with the first part of [R1601](../scripts/r1601/transfer.py).

## Simultaneous finite clocks

[Complete solver](../scripts/r1605/clock.py): Python 3.12, numpy 2.2.6, scipy 1.15.3, JOINT_FILM 0,1,2. This changes the physical tensor model of [the independent traces](2026-12-10-r1601-whole-dihedral-metric-and-trace.md). There is now one polynomial time curve on $[-1,1]$ with **both exact endpoints**, equatorial and half-turn parity, and the prescribed mirror at zero. In that notation it is
$$
 S(c)=S_0+cS_1+(1-c^2)Z(c),\qquad
 Z(c)=\sum_{j=0}^{k-1}T_j(c)Z_j ,
$$
where $T_j$ are Chebyshev polynomials. The $Z_j$ have the corresponding mirror parity in angle $q+\pi/4$. Every tensor is expressed in the base orthonormal frame; all defect norms below are in the actual physical metric. The determinant defect divided by $1-c^2$ is the polynomial
$$
 -\det_g S_1+\operatorname{mix}_g(S_0+cS_1,Z)+(1-c^2)\det_g Z,
$$
where mix is the bilinear cross term of the determinant. The linear Codazzi error divided by the same factor is just that of $Z$. This formulation does not discard the outer phases when fitting.

For the correction write $v=\tanh(.5704x/2)$, $\ell,m,n$ for the meridional, mixed and parallel components. At the waist impose $\ell=m=0$, $\ell'=n'=m''=0$ on the correction. At $v=1$ enforce vanishing first radial derivatives, scalar trace of frequency zero and $(\ell-n)/2+im$ of frequency two only. At radial order two allow trace frequencies $0,\pm2$ and complex anisotropy frequencies $0,2,4$; these are the regular polar jets, since the base frame rotates and reverses its radial direction there. The numerical null spaces implement these linear restrictions. They do not prove smoothness of a stored floating field.

For each symmetry use the lowest sampled generalized eigenvectors of squared Codazzi error against a squared component norm, retaining the number in the take column. The nonlinear fit weights both Codazzi rows and the full determinant, with an additional penalty on sampled curvature above 3.036. The table is from the separate staggered spatial check on 33 phases $c=0,1/32,\ldots,1$. $G$ is maximum absolute Gauss error, $D$ maximum Codazzi norm, $C$ maximum curvature magnitude. The last three entries give one location of the largest combined norm; these independent maxima need not coincide.

|word|radial|$J$|$k$|take|weight|$G$|$D$|$C$|$c$|$x$|$q$|
|---|---|---|---|---|---|---|---|---|---|---|---|
|0|17|4|3|31|1|0.396745|0.000999499|2.91575|0.218750|0.855674|-0.0000951998|
|0|26|6|5|72|1|0.177139|0.000206544|3.02545|0.0312500|1.33922|-0.768015|
|0|37|8|7|143|1|0.157604|0.0000123725|3.05030|0.0312500|1.56853|0.771564|
|1|19|5|3|41|0.21|0.393938|0.000251285|2.90988|0.156250|0.525372|0.0401963|
|1|27|7|5|103|0.4|0.191830|0.0000833292|3.03893|0.0312500|1.56565|-0.770060|
|1|38|9|7|171|0.57|0.145650|0.00000678665|3.10551|0.0937500|1.65742|-0.723115|
|2|18|4|4|50|2.8|0.300521|0.0204187|2.92852|0.281250|0.573303|-0.0000951998|
|2|25|6|6|120|2.15|0.150103|0.00739493|2.93716|0.156250|1.65870|0.698062|
|2|34|8|8|190|1.5|0.140546|0.000818485|2.97311|0.312500|1.37191|-0.275633|

The small first-order errors coexist with large Gauss defects. The worst combined discrepancies of the last allocations fall in the intervening rings, not at a pole. None of these trials meets R1601. They are not an exclusion at unbounded degree.

## External numerical data

Run 48574639666; words in increasing order.

ordinary.json (SHA-256):

- 0: c81e4daecdf4281cdc4e3ea5cdb6dd4cb6f7811af8003ddbca23db8c68e2e1fc

Run 48573068644; words in increasing order.

films.json (SHA-256):

- 0: 8660916f11c36b4a7f012d1e0f8bc2493d3398a434e844f219dcbf0d2d78c6fe
- 1: 8435627886ec8f0cb1d45220136b08da785a5410f323e859e74f7861816a4e4e
- 2: 65e11b17a854ffcf6dd2440c20d90954fe5d61848c9a2a261792a86f209c2a6c

films.npz (SHA-256):

- 0: cca037b2d30a6bc44f16ef065344a52e50729908e626d45f51049552354d47f7
- 1: cccd92137d36c9f14ea125da7d4ec1d2ba60671e2f41c272efeb6ae51dd0751d
- 2: f9bbd0f0704cf68bf45c314ce002e8c14488731cc9df5b5873e4212697b257b8

