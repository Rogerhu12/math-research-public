# Transporting the entire lower rim along one trial radial coordinate

[Run 47466759131, job 145505367645](https://github.com/Rogerhu12/math-research-public/actions/runs/47466759131) restored both complete spatial fields of [the physical Hadamard run](2026-12-05-47454591463-the-spatial-normal-forces-of-the-lower-rim-and-the-two-capacity-fields-on-the-complete-updated-polar-surface.md), the same reference $g=\lambda(q)^2dq^2+P(q)^2du^2$, and the original rigid donors. One new 144-column direction changed all three physical coordinates and the trial radius. The accepted amplitude was $.012$. Its maximum physical displacement was $.0002741$. Both layouts improved on the new transport measures, while their full material Gram errors, their absolute curvature peaks and their two ordered ball penetrations increased.

| Quantity | Layout 0 before | Layout 0 after | Layout 1 before | Layout 1 after |
|---|---:|---:|---:|---:|
| Maximum absolute radial log error | .140682 | .140652 | .140694 | .140655 |
| Integral of sampled latitude maxima | 5.140978 | 5.133372 | 5.540001 | 5.522692 |
| Full relative Gram error | .151251 | .152684 | .151468 | .152688 |
| Maximum absolute principal curvature | 3.267350 | 3.291312 | 3.293216 | 3.295726 |
| First ball penetration at radius .36 | .011082 | .011198 | .011072 | .011192 |
| Second ball penetration at radius .36 | .002176 | .002231 | .002176 | .002272 |
| Maximum absolute terminal angle displacement | .113454 | .113174 | .113024 | .112757 |
| Terminal angular derivative range | .23407–2.44657 | .23300–2.39424 | .21323–3.20346 | .21205–3.13837 |

The first row measures $|\log(\lambda^2 b)|$ with $b=|\nabla_I q|^2$ in the actual spatial metric. The second uses $\xi=\Delta_Iq/b+(\log(\lambda/P))'$. In the continuum, transport the true lower material angle by $\nabla_I q/b$ and denote its transverse length by $J$. The coarea formula in the resulting orthogonal coordinates gives
$$
 \partial_q\log(J\sqrt b\,\lambda/P)=\xi .
$$
When the starting material radius agrees with the native donor on its open collar, $J\sqrt b\,\lambda/P=1$ on the initial circle. For the true transported angle the two diagonal log strains are $-\log(\lambda^2b)$ and $2\int_0^q\xi\,dq-\log(\lambda^2b)$ along that characteristic. Both diagnostic quantities can be evaluated on the original material surface using its two-jet and the first two derivatives of $q$. They do not require a fitted capacity potential.

Here the integral estimate used maxima of the sampled points in 128 radial bins. The two initial layouts had five and one empty bins, respectively. The largest initial values occurred in bins 121 and 122, near $q=.95$. The numerical transport independently integrated the gradient trajectories from the physical lower circle to the upper using periodic cubic angular interpolation and linear radial interpolation of the working velocity. Its variational equation integrated the angular derivative. Layouts 0 and 1 used 65 and 73 true working latitudes and 238 and 262 initial angle marks. Changing from one to three Runge–Kutta substeps per radial interval changed the final maximum displacement by less than $2.1\,10^{-7}$ on each layout. The two layouts gave different peak terminal stretches. These are finite transport diagnostics. The archived field retains the explicitly defined radial correction and its original degree-one angular registration, and the table gives its actual Gram error.

Full-column centered differences of the physical and trial-coordinate perturbations had maximum errors $8.33\,10^{-11}$ and $1.17\,10^{-9}$ for the two operators. At amplitudes $1$ and $.5$ a sufficient lower bound for the new radial derivative was below $.07$. At $.2$ and $.08$ both layouts exceeded the permitted Gram, curvature and two-ball increases. At $.032$ layout 0 exceeded the Gram and curvature limits and layout 1 exceeded the curvature and first-ball limits. At $.012$ the all-domain derivative lower bound exceeded $.9743$ and the new objective fell from $2.1$ to $2.09657$. The field does not meet the required metric or tube tolerance.

The [operator](../scripts/r938_read_the_intrinsic_gradient_and_transport_the_horizontal_length_of_a_trial_polar_foliation_on_a_complete_immersion.py) is blob 93acd02d8989915ae523e440810ef0f22086b102. The [complete physical experiment](../scripts/r938_change_the_actual_polar_world_and_its_radial_coordinate_by_the_intrinsic_pointwise_speed_and_the_transported_length_of_every_latitude.py) is blob dbd6ba1ccfa58971dffb4b63053a18e58d54ed46, with configuration 0fee7a04e453c136609ee9b1a9929463f76b0fbc and trigger 9a970fe720a25307dff10e446ed1a37b0347a913. The scientific interval was 86,894,737,861 ns. The receipt's summary is 11,897 bytes, SHA256 70451fcd23667cf484fd9fd966b769d9dd8c64cda8dcd37aa0f420ffd9d8a781.

[Complete artifact, 44,677,770 bytes, SHA256 879dc32e93be57d6a237aca31c191a6779eee8956f884f16ca996873b952615c](https://github.com/Rogerhu12/math-research-public/actions/runs/47466759131/artifacts/15909853687)

| Saved object | Bytes | SHA256 |
|---|---:|---|
| transport-world-and-material-direction.npz | 2870 | d973d85bf695e4cd5be5b6b507e7acc62cc7e54c6f4eb300755bea2aa25406ec |
| complete-transport-polar-field-0.npz | 19598175 | 37c86ffbd64fd92c537adea3e3b923eef7d782dd5d9bb8cbcd638a71d67c9919 |
| complete-transport-polar-field-1.npz | 25095948 | 2eddce332fdd2db13019b0b0b95170bda4ab3e2a682ace7e09176e5b74880dae |
