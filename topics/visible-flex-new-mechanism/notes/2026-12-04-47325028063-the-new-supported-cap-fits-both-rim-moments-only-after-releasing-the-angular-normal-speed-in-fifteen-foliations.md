# The supported polar cap and the ruled shoulder impose two different radial moments

[Run 47325028063, job 145013863836](https://github.com/Rogerhu12/math-research-public/actions/runs/47325028063/job/145013863836) tested fifteen complete positive Gauss foliations between the native ruled shoulder and the newly selected noncircular cap. With \(\eta=P\,ds/dx\), the required radius and projected-area moments were respectively \(0.26410542455284014\) and \(0.15901838429888887\). Fifteen clocks could match both after releasing the angular normal-speed constraint. Adding \(|N_u|\le4P\) at the work sites made all fifteen linear programs infeasible. These were tests of specified foliations and a finite positive clock space. They leave other Gauss fields and other clocks available.

## Physical boundary integrals

All area and meridian flux entries below are divided by \(2\pi\). The circumference and spatial-area rows use the complete curves in their given common pose.

| Quantity | Ruled left rim | Genuine receiving rim |
|---|---:|---:|
| \(P\) | .8193743055868251 | .3783694009168971 |
| \(t=-P_s\) | −.038052729489629455 | .7458617773788708 |
| Vertical projected area | .23059775339490227 | .07157936909601341 |
| Vertical meridian flux \(P\langle T_z\rangle\) | .806190750194489 | .2520409378367374 |
| Mean height | .2464119522642073 | 1.055634031948634 |

The difference between the two horizontal isoperimetric deficits is .6602813472986163. The complete 16,384-angle saved native ruling supplied the left area. The right area came from the 389 uniform original labels among the 393 stored positions at the outer radius of the analytic \(S=.568036293251147,\ h=.99,\ H=1.20\) donor. The horizontal components of the annular area divided by \(2\pi\) had absolute value below \(6.4\,10^{-17}\).

## What the search actually attained

Each graph has positive radial Bernstein increments and a nonnegative periodic cubic angular basis. Its normalized longitude density is \(j=Z_x/t_x\), with \(t=\langle Z\rangle_\Theta\). The positive radial clock sets \(P^2=P_L^2-2\int t\eta\) and \(K=t_x/\eta\). It agrees with the spherical radial metric on the last open collar after fitting the radius moment. The finitely represented angular height and density have smoothing residuals at the measured hard rims. The full projected-area row used \(\langle Zj\rangle_\Theta\) from the same graph. The independent area integration retained the original two spatial boundary curves.

There were 30 primary and 15 secondary linear programs. The 15 angular-constrained primary programs were infeasible. All 15 angular-relaxed programs and their smoothness refinements returned clocks. The secondary program allowed at most \(2\,10^{-9}\) above the primary optimum in its normalized area row. Among the relaxed clocks, case 1 had the smallest selection score. Its sampled minimum of \(P^2-|N_u|^2/16\) was −.694800938182709. Its annular area per turn was 2.147165098498339.

| Independent read | 183 radial stations × 1,571 longitudes | 248 radial stations × 2,543 longitudes |
|---|---:|---:|
| Radius moment residual | 0 | 0 |
| Projected-area residual | \(2.0000\,10^{-9}\) | \(2.0000\,10^{-9}\) |
| Meridian length | 2.7887838437 | 2.7885720034 |
| Maximum model normal differential | 41.48965231 | 41.48491926 |
| Highest curl norm | 23.10793338 | 23.08237665 |
| Extra vertical displacement of integrated tangent frame | 1.83464005 | 1.83445246 |
| Minimum angular density | .22955148 | .22955122 |
| Maximum intrinsic \(K\) | 12.97598836 | 12.97598836 |

The maximum normal differential occurred at \(x=.5\) on both layouts. The measured vertical mean-curvature flux target was .5541498124, within the looser fine interval \([-.04742852,1.25632199]\). The large normal-speed and displacement errors make this clock unsuitable as the input to an expensive spatial fit. The complete recovered state remains available for comparison with new controls.

## Inputs, output and cost

The main trigger was 547b992906a52ed102212151afbd506caead7eeb. The core, entry, config and workflow blobs were 0e5eaeb1adf8558ad05dd2af348246bb183d054d, b311947065302373493bc5fd066f8ff2e57b31ac, 618509ce60b204091fdab558c098b61493450365 and 15a8573f8fa467238f5417adb9d0e5cbb1442f09.

Archive 15833067791 supplied the selected cap object 81f26ef175cc25e6c1b5cbbb079d0b23b42852fc8e3ee7d2d373796d58f7d8dc and full native positional rim 5560b618580a5854af24909781784a4d212768e029bc340f405946dc1bcaa030. Archive 15834020473 supplied the native taper state 7203919ed9a517cd47e048475f67c87d735e568c5672c0e6c942afb833f4fb15 and material nine-jet rim e37efef5a453da8112c808edf88d201b69f9fc558827754267fc984179df9c34. There were zero repeated shoulder evolutions, hard-cap searches, Herglotz tests or spatial fits.

The output archive 15836988139 is 146,543 bytes, SHA-256 ddd1c28c7d69993109f1a3b72434f506402cd171049e14b8c3cdc093a4530fa8. The selected 115,657-byte graph and clock object has SHA-256 d86b1b468ff0b2f648c28aa1386b1f821066e891bda66089355e33a6b80ef0fd. The 89,260-byte summary has SHA-256 43d2627d04fcedaba48d17306e61bb644ff2a3d6cda1780245d1207bcd506dd2. Scientific time was 1,942,248,471 ns. The enclosing time including imports and science was 2,284,791,996 ns.
