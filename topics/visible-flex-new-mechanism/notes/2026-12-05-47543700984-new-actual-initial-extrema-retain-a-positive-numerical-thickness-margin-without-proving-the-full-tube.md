# New actual initial extrema retain a numerical thickness margin

Run47543700984/J145747457567 evaluates new points near the retained diameter and curvature witnesses of the unchanged475273 initial surface. It does not find a violation of the necessary inequality D0 max|kappa|<=10. The result is a local numerical diagnostic, not a diameter upper bound, global curvature bound or full reach certificate.

The previous retained point pair has distance3.55796079977562, at common material coordinates(.7425,3.172714055814417) on the reflected lower half and(.7425,.03112140222462389) on the upper half. An actual two-point optimization uses the full first derivative of this same initial immersion, not an interpolated mesh. It converges after8 iterations and9 objective evaluations to a pair at(.7418688953400714,3.1415926519208877) and(.7418689007508372,1.6646664386286943e-9), with actual distance3.5580048229105823. The objective gradient has maximum absolute component1.93e-8. The local search boxes were radial .16 and angular .35 around the original two points; nothing outside those boxes is certified.

The curvature search starts at the paid maximum2.8059934903695303, at(.026,1.7217870994859854). It reads actual complete second jets at new parameters. The best saved point is(.025264666942748617,1.727905609226819), with principal curvatures(-.08690914800022807,2.8065758592045267). The300-evaluation budget was reached after3 Powell iterations, so this is not a converged maximum or a curvature upper bound. The earlier independent sampled2.806807 value remains recorded in its own original return.

The new displayed point-pair distance times this best new absolute curvature is9.985810442914117, still below10. Neither this nor the earlier finite tests prove that the required initial reach holds everywhere. No directed exclusion is claimed and no unproductive continuation of this same local numerical search is scheduled. The actual315 new second jets and both extremum witnesses have been saved for later directed work if a concrete need arises.

The unchanged complete reference isff12be3e1fc7ba96e4a9ae403f4413378edb9ff8364ec4b4153dde2a037a26f1. Restoration uses the exact same ten initial-body members and source1412896a9121ab5b9e47ac80a50986bd5907ae6d. The closed lower half is the actual reflection across z=0, as in the original whole-film definition; no hypothetical antipodal point was introduced.

## Cost and complete retention

There are315 new actual source points,5 hits on paid original points,6 hits on new cached points, and2 new local extremum solves. No old graph, old physical fit, material model, PDE or rim bank was recomputed. Scientific time79.993185189 seconds; outer subprocess time including imports80.841095645 seconds. The counts include both searches.

Source6884d7b53e141eca947ca5b03bb0c51560da004e/blobf36bccf557af136efa3376b7ee61d67892261d71. Configuration2c6e083173746469a49143b9f4b53f30c22057fc/blob6ff9be51c61b01ec5403674830a8e09f62130b99. Trigger90056347a797b6c0dc378859f1b61dc93d2dbf19; the workflow is necessary new scientific evaluation under root README section2.

Archive15942399373 has40415 bytes and SHA-2565d786be62722fe815377561c54109d8041fc691d5be705d680166d14944040df. Its2745-byte summary has SHA-256fb5d46418888bd54724e3169da9d21fccdd8b24eee568ae4567477403806d075.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| actual-initial-thickness-witness.npz |2803|e1f695264b1da4bac99dcd11fa50ef1010b23348114da41995a86ab377209c3b|
| new-actual-initial-extremum-six-jets.npz |37291|f3cff056532f7774f81ca0f288834ee0c098171e3dded3a42d02c70d995229f3|

The first file includes the true two material points and hemispheres, physical point positions, the curvature point's complete second jet, its material Rayleigh vector and the reference identifier. The second retains every new evaluated coordinate and complete six-slot jet. This closes the new local diagnostic; the whole-time physical and common-metric construction continues.
