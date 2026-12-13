# R3534. The unchanged disk of the fourth octic

On the closed piece $[5/8,31/48]$ of R3199 the disk alone costs below $.4521$ ppb with the true R2151 background. This applies verbatim to R3494, R3498, R3514 and R3522 since the new fields on this piece stop inside the shoulder. It tightens the upper bound on the same maps. It counts as no additional decrease of the true maximum.

Take the 129 left clocks and the original $802$ disk cells of R3019. As in R3199 and R2995b start with $10^9(1-\mu/\Lambda)/M$ in each cell. The implementation inflates each such positive price by $1+10^{-13}$ and adds $3\cdot10^{-12}$ ppb, rounding up. This covers the division, subtraction, scaling and final rounding even when $1-\mu/\Lambda$ is small, since $0<\mu\le\Lambda$ and the leading $10^9/M$ is below one.

At every resulting bound above $.439$, rebuild the two positions on that cell at the exact cosine clock by R3019. With pole cancellation where necessary, apply the same radial and angular interpolation and integer convolution to $g_B\pm M'(g_u-g_B)$, trying $M'/10^9=2.6,2.3,2.2,2.1,1.95,1.8$ in that order. Keep the smaller of the previous price and $10^9/M'+10^{-12}$ at the first pair of positive margins. In [49173701364](https://github.com/Rogerhu12/math-research-public/actions/runs/49173701364) the maximum prices by clock index modulo four are below $.438970,.438992,.438988,.438995$. For every material label and direction use R3199's strong Bernstein bound at degree 16 in cosine angle. R2835 then gives
$$
 .438995\sec(\pi/16)+.00443028<.4521.
$$
With the witness in R3522 and the exterior in R3514 the global maximum for that realization must be attained on the shoulder of this piece.

[Source](https://github.com/Rogerhu12/math-research-public/commit/7508520c425467bcc6749293b2f4a9bc0b604d63). Report SHA-256 by residue

    82dcc8f4560cd6043ec6d0763a0b0930a34276dae1fd2bd4c50d0e40d4701b01
    8110f31e0a16843a3766443cd642589fdf2fa96cc6861f37e90e7f393f8ca328
    a0d8ff1734875ea3b698f7d41b49fc2ee3f612be162bdf1a64377969c0783819
    ea6ca76ba1350ea863a87c0a2641f405bee857b42b6e69b7a760b4592b55b236
