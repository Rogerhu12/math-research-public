# Both whole-time elliptic circles persist after the 16,650-control repair

The physical field is `3a5348e2e0f6642030216dceee4c9be676c02abaf5eabbbb2e610ac047a745e0` on the complete metric `89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178`. Its archive hashes to `62d0147fd8510044dd7c182b61c4062ec8486e74d30366e6ae859f8b791a2676`.

At material parameter $v=1/40$ on each outer curved wall, take the same common oriented, unnormalized second form $(L,B,H)$ used for the 8f19 predecessor. Direct interval enclosures of this field's three-sector warp and ten spatial tensors cover $0\leq w\leq 2\pi/3$ and $0\leq h\leq\pi/3$. The $C_3$ identity covers every material longitude. The lower wall required four-way subdivision of 364 of the original $768\times24$ rectangles. The upper wall closed at the original resolution. Both final rational coverage masses equal one.

| Curved chart | Upper bound on $L$ | Upper bound on $H$ | Lower bound on $LH-B^2$ |
|---|---:|---:|---:|
| 5 | −0.81751616827 | −0.0018363929957 | $4.89764322\times10^{-7}$ |
| 0 | −0.70133029267 | −0.0039254911517 | 0.0028995181119 |

Thus both full circles have the chosen definite second form throughout the motion. The exact prescribed Gaussian curvature is positive on these circles, as in the previously registered fixed-curved-wall certificates.

Independent point searches on this identity used 33 baseline radial, 55 angular and 17 temporal nodes, an extra 49 radial nodes on each shoulder band, and seven separately optimized starting points per observable. They recovered relative Gram norm $409.9062210407$ ppm on chart 0 at $(x,w,h)\simeq(0.97442727193,0.92987264215,\pi/3)$. A principal-curvature maximum of $2.70858144137$ occurs on chart 0 at $(0.94933085158,2.05755190010,0.20276372242)$. The latter exceeds the previous hard-contact maximum $2.69320362549$ on this same field. These two search values are point evaluations. The separate directed old-contact consumer already gives an independent Gram lower bound exceeding 409.604 ppm. The present whole-latitude proof supplies no full-domain reach or Gram upper bound.

Reproduce from the 3a5348 archive using the same input layout, with the three parents ordered as native, reference and physical overlay.

    S=topics/visible-flexible-closed-surface/scripts
    P="$W/R436/positions"
    python "$S/2026-12-02-2f975-fixed-c3-five-time-ring-proof.py" "$P/native.npz" "$P/metric.npz" "$W/r436-fit256/step-7.npz" "$W/c3-five256-contact.npz" "$W/c3-3a-circle.json"
    python "$S/2026-12-02-2f975-fixed-c3-gram-curvature-pricing.py" "$P/native.npz" "$P/metric.npz" "$W/r436-fit256/step-7.npz" "$W/c3-five256-contact.npz" "$W/c3-3a-new-peaks.json" --radial 33 --angles 55 --phases 17 --refine 7

The interval source hashes to `0de2f029ad558e38b04e9ec7ce35da0595316e1a8fe1019cdf0c8a501835e4a9` and its receipt hashes to `43e82dfd62f442064775becab1c273be56f8d4fa5aa9c5b76536aa4bd38ca78d`. The numerical search source hashes to `713421485668310c10df46f9804f3b45b41b16ee345622345b5ed3c145ecc9dc` and its receipt hashes to `35dde3ddadd3e290aa76004df6397966226a2689818ca85aedf5104e82718fe6`.
