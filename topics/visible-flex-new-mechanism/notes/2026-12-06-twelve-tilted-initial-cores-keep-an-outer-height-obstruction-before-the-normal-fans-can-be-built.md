# Twelve tilted initial core inputs retain a real outer height obstruction

The four initial hard-disk inclinations are rotations about their physical pole by \(\alpha=\pm .08,\pm .17\) around the \(x\)-axis. For each inclination the actual radial-floor raise amount is changed to .16, .08 or 0, while \(R=.47,r_s=.47005,q=.8352,H=2.0048\) and the original lower opening are kept. This is a new physical core calculation; the independent hard-geometry checks for the tilted disk do not supply its free closing surface.

The old nested planar chart is retained and changed by
\[
 (X,Y)_{\rm new}=(X,Y)_{\rm old}
 +S_7\bigl((p-p_s)/(q-p_s)\bigr)
       \bigl(\Gamma_{\rm tilted}(u)-\Gamma_{\rm old}(u)\bigr)_h ,
\]
with \(p_s=p_0+.001\). It exactly keeps the round inner edge and attains the true new outer core boundary. In particular it does not impose the failed polar-star parameterization of the preceding displaced-core calculation.

Run **47653326779**, job **146094053940**, computes all twelve actual core third-jet fields. Every input has a negative gap between its tilted upper rim and the proposed radial lower floor:

| Inclination | Raise .16 gap | Raise .08 gap | Raise 0 gap |
|---:|---:|---:|---:|
| −.08 | −.002950301473467 | −.002950301473467 | −.002950301473467 |
| +.08 | −.003239289892299 | −.003239289474364 | −.003239289056428 |
| −.17 | −.009225658219428 | −.009225563914345 | −.009225469610329 |
| +.17 | −.009428552001268 | −.009428551805527 | −.009428551609786 |

The tested nested chart has positive planar Jacobian, with minimum .002499999468150714, for both .08 inclinations. For the two .17 inclinations this particular interpolation also reverses its planar orientation, with minima about −.12025 and −.12018. That second failure concerns this interpolation only. The genuine outer height gap already invalidates every one of the twelve specific vertical-wall inputs.

The floor-raise change hardly affects the worst gap because the offending rim part lies at or below the start of the raise. Thus another trial amplitude for this same raise is not the missing correction. No invalid core is rounded, and no metric, whole-body ball fitting or independent-layout rerun is started. The next changed input reduces the actual lower rolling radius together with the core offset, and therefore changes the reflected floor itself, while keeping the target reach in view.

The new source contains an actual Cartesian inverse for a tilted upper core and branches for complete ordinary faces, normal fans, six balls and diameter. Those branches were not reached here and are not claimed as successful results.

## Receipt

- [Source](../scripts/r940_build_actual_tilted_initial_saddles_with_a_nested_core_domain_and_new_floor_and_normal_fans.py): commit 737dfbca0538264d974567f55742e57bb579b791, blob 56cc9a4e95832224adc9d02b0039f8c406945557; SHA256 d6c8e58ba593d84d5c8cfabafb908861b77db6f431d277b0f7e3488b3cde9089.
- [Input](../computations/20261206-twelve-actual-tilted-initial-cores-with-three-different-floor-lifts.json): commit bea678123c7e0fd04040a80e33aa211e6dd0528a, blob 293fbfce5d97955cea1345f811001ab787299401.
- [Workflow](../../../.github/workflows/r940-twelve-actual-tilted-cores-and-their-changed-radial-floors.yml): commit 34ffd62c2e5716131a8e26ec153862b11da28ce7; unique trigger c286b60b74e822e0ebb722db2c68c27f4e200b97.
- Artifact **15989551047**, **22,378,956 bytes**, SHA256 **c5a19424165daca0dc9a326b1c82df15e7764b735ec3da715956fdbb33ff9f81**.
- The 2.735311135 seconds include restoration and saving of all actual new fields. The previous four displaced-core inputs are not replayed.
