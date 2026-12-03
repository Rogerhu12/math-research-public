# Two globally positive frozen metrics: true Levi–Civita curvature remains large

Root read the official logs of [run 46997806643](https://github.com/Rogerhu12/math-research-public/actions/runs/46997806643), job 143881875910. The run reuses the actual returned indefinite common-metric fit, its real material chart and connection. Source blob `5fdeaa0b5e62d12ef88be26ce39371c0c763ef44`, source SHA-256 `fb3800e238be6a74fed25c14ac1920505fb46097e345e847576ac3f444453274`, checkout `3b34a69afff08a5b0c4c3718f868c28288267d90`.

## The new metric is positive over the complete material sphere

The two new designs use nonnegative Bernstein controls of degrees 2 and 3, followed by frozen harmonic representations of degrees 6 and 9. Each control matrix passed exact rational Sylvester tests between 51/100 and 199/100. The independently restored finite harmonic coefficients were compared against that polynomial representation with directed Arb coefficient bounds over the complete unit sphere. The largest reported symmetric-entry discrepancies are less than 3e-13 and 4.13e-12 respectively. Both actual final metrics satisfy the certified whole-domain inequalities

`(1/2) I < G < 2 I`.

This is a genuine global positivity statement for each actual finite metric. It is not a statement about its physical realization or its curvature. The two different initial designs are not refinement of one fixed metric. Each was frozen for its own subsequent all-time comparison.

| State | Bytes | SHA-256 |
|---|---:|---|
| positive-frozen-2.npz | 4753 | `5bd98943432acb3976490acb7c7ed77336e3d93adddb643b8442d7e7771fc493` |
| positive-frozen-3.npz | 8376 | `00bc93d1f89d653fc9d78c0078a7e88a9800ebc483bc08e6528bae87998527df` |
| positive-curvature-2.npz | 6314867 | `cd2eecf01f767ca0951de5102071e556d5efae7f811ce0e84056c5d3cd1fbdd3` |
| positive-curvature-3.npz | 6335399 | `24630e5fa6cc3206278919d55b93defc0538ad27e2b19ca7f08b93356c16e92e` |

The curvature arrays remain in the reconstructible Action artifact, not repository mesh deliverables.

## The actual metric connection does not close

For the degree-3 design the nodal metric eigenvalues range from 0.5119999999999963 to 0.9999999999999988. The singular values of the same-metric solder range from 0.5392378775573917 to 1.8035688634898157; the minimum nodal time denominator is 0.9939366857382443.

The following are the true Levi–Civita readings and all-time envelopes evaluated on the archived spatial nodes. They are floating diagnostics; the region label “whole” includes all those nodes and is not a continuum spatial certificate.

| Spatial region | Gauss baseline | All-time Codazzi | All-time full curvature |
|---|---:|---:|---:|
| whole | 8.479969407215576 | 23.999762493316762 | 25.190058499454672 |
| core | 3.5426875798305653 | 1.6217863038892184 | 3.7929062927238837 |
| ring | 8.479969407215576 | 23.999762493316762 | 25.190058499454672 |
| tips | 0.00004768694414211874 | 1.3013671477364293 | 1.3013671477627307 |

The degree-2 values are nearly the same: 8.479969404750435, 23.9997624933502 and 25.19005849910964 in the whole-node row. Increasing this initial metric design degree did not remove the large residual. The original fitted connection has whole-node metricity error about 2.3048946687024e13, so its small selected traces cannot be used as the connection of this positive metric. The final energy norm is 7410945831416.128, with the reported algebraic positive-metric L2 lower diagnostic 6418064513547. The discrete connection/curvature identity mismatch in the ring is 0.6863532074145486; the independent curvature-from-connection comparison is 0.05880798323909042. Neither is hidden as roundoff.

A further step must use a selected frozen positive G and its actual Levi–Civita connection, change the true second form while preserving the material loads, and address the nonzero Gauss baseline as well as Codazzi. Re-fitting the old connection against G would not produce the missing physical surface. No new XYZ, material displacement, diameter or reach certificate was produced by this run.

## Authenticated return and cost

Summary 13623 bytes, SHA-256 `506ff68259c2b61c43ee734c61d3bed43c988000485e6780f8b6824e6902cc77`. Artifact 15669048344, 12634178 bytes, ZIP SHA-256 `87a9e3a7a8e0a514c80da7907877a9624965e7ae1c7f5856b489a5efb9cff9b8`. Actual outer time 14754540318 ns; contained scientific time 13739901789 ns, not additive. The reused material chart has SHA-256 `9b1e23329fff1fd6af1d10fa907df4c4c49a1342c77659d8dc0b43d7949ca435`. The native controls, actual harmonic coefficients and all curvature fields are preserved for a genuinely new continuation.
