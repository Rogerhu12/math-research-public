# Physically weighted continuation advances the actual compact carrier to pole amplitude .070

**Status: numerical evidence, with the failed outer gate retained.** The exact residual conversion was proved in the [preceding result](R940-one-actual-radial-control-correction-and-the-exact-physical-residual-scale-of-the-compact-finite-carrier.md). This computation changes the transverse metric parameter and sometimes the six radial controls; it is not a fixed-metric time path.

## Actual input and native output

Run **48413246399/J148694256564**, trigger **89c7e1a33835383504f39c832bbda372d7c7fda2**, restored the one previously accepted controlled state. It used source **c3edcef07a9e5d0c4144b4050b49118c338613a7**, configuration **2fda9529fe81b1e39b72698ed31955c60fc41a9c**, equation source **e2ab8cfc8aea039175fd10612238a08c474413df**, and unchanged K12,N224.

The six physical control derivatives passed centered differences with best relative error 5.16e-11. At every accepted field the independently computed Gauss residual and its proved weighted-equation conversion agreed to less than 6.7e-15 in absolute value. This validates the units of the new merit function; it does not supply missing angular modes.

The previous .065 continuation failure was overcome by a direct-height predictor and physically weighted Newton merit. Three full Newton steps reached retained physical peak 7.59e-13. Its independent all-mode Gauss defect was 4.76644e-4; beta=.0703272491161726. This is an actual new retained-equation solution and an accepted construction input, not a ppm metric certificate.

## Last accepted construction input

At pole amplitude .070, one additional actual radial-control step of length .0125 was accepted. The last six controls are
$$
(.001394710870890531,-.005377788409844398,
.005235360922717843,-.03164286277989311,
.025742850656977692,-.10309814791369769),
$$
and beta=.08342402093668691. Independent physical Gauss defect is .0009258691554471232; the sampled height-Hessian principal curvature is 3.1313658770364943. The conditional vertical paired-chord witness is .035916301208558155. The value 2.0364240017533417 is only the previously specified diameter steering proxy, not a spatial diameter bound.

The original unweighted retained residual is still reported. At the independent grid its peak is 1.338150309, and the unretained scaled peak is approximately 4.69e12. These large scaled numbers are not erased by the physical conversion. The outer physical error, not a claim about these old gates, controls acceptance.

The last accepted NPZ is **accepted-amplitude-2.npz**, 23767 bytes, SHA256 **2f4a564bbe5572042b20915c80153af78c4634f431ed33daf968de5a5ca12a71**. The entire 130.055-second scientific run is in artifact **16338427851**, ZIP 139240 bytes, SHA256 **89a370512a6685039e125807dec6237caefb8080ef4f35df8ac9b8cba9185f3f**. It includes every actual shape trial, both failures and successes.

## The next point was rejected

At .075 the retained physically weighted peak reached 1.399e-12 in four full Newton steps. However, the independent all-mode physical Gauss defect was **.0037348719108711848**, exceeding the unchanged .003 construction gate. The program rejected this point and stopped its continuation. Its projection stayed positive, with sampled minimum .8789455; positivity alone did not override the outer residual.

The successor restores only the accepted .070 state. It raises the angular and radial orders when the actual outer gate requires it and reconstructs the same fields in Cartesian space using the independently developed primitive that preserves the measured angular returns. Changes in beta are explicitly changes of the construction metric. A final material must still be selected and frozen, then pass refinement, exact closure and C2 seams, the whole time-dependent normal tube, macroscopic displacement and positive unmarked shape change.
