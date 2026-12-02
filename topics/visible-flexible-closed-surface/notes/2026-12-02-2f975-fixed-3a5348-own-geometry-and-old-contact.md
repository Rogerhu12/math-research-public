# The repaired 3a5348 family retains the material and embedding margins and clears the rejected rational contact

Use the exact same complete metric `89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178` and the accepted 16,650-control physical family `3a5348e2e0f6642030216dceee4c9be676c02abaf5eabbbb2e610ac047a745e0`, archived as `62d0147fd8510044dd7c182b61c4062ec8486e74d30366e6ae859f8b791a2676`. The precursor computation, raw archive production and original failed reach contact appear in [the contact-repair note](2026-12-02-2f975-fixed-directed-reach-failure-and-actual-contact-repair.md).

## Whole-family embedding and material displacement

The dyadic coefficient consumer gives the uniform added displacement below $0.000757562643144$ and the added intrinsic first-derivative bound below $0.037715484538$. Relative to the original closed reference, the total bounds are $0.002943374142199$ and $0.156671052273$. The inherited chord–arc comparison in the three-sector embedding argument applies to this family's own displacement. The result is embedded at every phase. Its initial diameter is below $3.699060598285$. All time tensors vanish at the protected equatorial triangles, giving $\delta_{\rm mat}/D>0.0500721810743$. The four marked static germs retain their affine frame. The labelled moving radius witness has image separation margin above $0.1541132517156$. In particular the two endpoint images are inequivalent and $\delta_E>0$.

## Two directed site checks

Use the same labelled initial chord and rational sites as for the failed b878 parent. The 3a5348 chord lies between $3.66258755225318$ and $3.66258827629185$. At lower curved chart 5, $x=2444761/50000000$, body angle $40511/200000$ turns and phase $20383/200000$ turns, the absolute principal-curvature maximum is between $2.6280262933370$ and $2.6280320066730$. Its product with the initial chord is below $9.6253992173600$. The b878 product exceeded $10.00680787$ at these same material and time coordinates. This clears that specific reach exclusion. Other points, all pairwise normal interactions and the own global reach remain to be checked.

At upper chart 0, $x=19488657/20000000$, body angle $74567/500000$ turns and endpoint phase $1/6$ turn, the fixed-metric relative Gram norm is between $409.6040514803$ and $409.8839914264$ ppm. This lower bound excludes a 1 ppm whole-family report for 3a5348 itself.

## Reproduction

Use the preceding note's input layout, including the seed and R436 transfer receipts, and run

```sh
S=topics/visible-flexible-closed-surface/scripts
P="$W/R436/positions"
python "$S/2026-12-02-2f975-fixed-c3-global-geometry.py" "$P/native.npz" "$P/metric.npz" "$W/r436-fit256/step-7.npz" "$W/c3-five256-contact.npz" "$W/three-rim-geom.json" "$W/r436-a29-geom.json" "$W/c3-3a-geom.json"
python "$S/2026-12-02-2f975-fixed-c3-curvature-diameter-point.py" "$P/native.npz" "$P/metric.npz" "$W/r436-fit256/step-7.npz" "$W/c3-five256-contact.npz" "$W/c3-3a-actual-point.json" --arc 16384
```

The geometry source hashes to `cab42be4bc29f9ac81616867380c8d3e0683593ee0b1b9886dc6eeb9bd254fb1` and the rational-point source hashes to `acb1becb0ccfcabc1ff99bb61bf36ede2ef9637f2e2ecd2c09765793e8089662`. Their two JSON receipts hash to `d9714f2879e9abb9e646a53de71f8d897e5cf1e472e91107591d9dce10b34b5e` and `4c9fd4a86120c1c514af7f3129dd0398fe2eb73a583e4b5d4c9979da00b4522f`, respectively.
