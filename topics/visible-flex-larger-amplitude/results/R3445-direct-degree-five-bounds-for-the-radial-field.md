# R3445. Direct degree-five checks on a degree-21 displacement

The actual peak of R3397 is below $.9358951$ ppb. This improves the comparison with R3389 to a strict decrease greater than $.02605389$ times the interpolation fraction. The movie and material metric are unchanged.

[Active cells](https://github.com/Rogerhu12/math-research-public/actions/runs/49251127546). Load the verified degree-16 controls and all the final upper bounds from R3397's artifact 16731673972. Keep the original bound wherever below $.873$ ppb. On other cells perform the following additional test, always allowing the original result as well.

For the radial interval $[c,c+d]$ use $z=(x-c)/d$. On this cell $s(x)A(x,\phi)$ has radial degree at most 21. In each angular column, if its coefficients are $p_i$ in $z$, accrue the charge
$$
 \sum_{i=6}^{21}|p_i|(i/d+19)
$$
summed over all columns and coordinates. The frequency on $A$ is at most 19. Thus this charges both differential columns when the radial power series is stopped at degree five. Only use the test when this sum is at most $10^{-15}$. This truncation applies just to the new field and just within each separate estimate. All existing native and spectral terms remain as in R3397.

Keep the R3397 phase nodes. The trial multiplier has magnitude below $1.32$ even on the uncut interval, and the additional differential bound is $1.365\cdot10^{-9}$ before the multiplier. Consequently the full signed surrogate is below
$$
 1.38+1.321(2.000003)10^9(1.365\cdot10^{-9}/.22476)<17.62
$$
in ppb. At each retained node use R3377's spatial calculation for the degree-five trial with R3429 arithmetic if within its mass and defect limits, R3381's $.023$ and $.002$ reserves otherwise. The maxima of native, spectral, correction and preconditioner masses are below $1.790,.008,.000693,4.667$, the clock sum below $11$. The node estimate $m$ includes the spatial denominator and return charge. Use R3381's window of degree 40 at radius $.1$ with omitted-node factor $1/\cosh(4)<.0367$ and secant factor below $1.015$ since the phase penalty is at most $1+40/128$. Hence in ppb take
$$
 1.015\max\{.0367(17.62),m+.000201\}+.000201+.000013.
$$
The last allowance pays the entire degree-five replacement since $1.015(2.000003)(1.32)10^{-6}/.22476<.000012$. Add $10^{-7}$ ppb for final arithmetic. The material estimates are checked on all 1125 cells, by three disjoint residue classes. The 122 recomputed cells all have charged derivative tail below $8.85\cdot10^{-17}$. The maxima in residue order before the final allowance are below $.92269877,.93589491,.92534350$. Apply R3429 on the other 25 pieces and R3389 at the attachments. The last claims follow from R3421 by R3397's variance bound, including the shorter interval option after its attachment estimates. In the notation of R3449 the same signed witness gives $P_a>.93603$ for $0\le a\le.209$. Hence $P_b<P_a-.00013(b-a)$ whenever $a<b\le1$ in this range of $a$, by its last inequality.

Report SHA-256 in residue order

    3c11f7548adeaf53e581c41eacb6f6d2cf5aea53d8ed8713bc4e424f6782ae5e
    4f9ea4ddc7737eb9649414fdd7e9b2d5705927eaca8060b277983e5fefa3cd26
    9c988dcae2ac99c553741ba008e80fa2f7956ed67ac8b28bf28aae3008114929
