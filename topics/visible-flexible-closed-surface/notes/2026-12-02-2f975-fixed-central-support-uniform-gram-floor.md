# The 16,650 edge-supported controls leave a strict central Gram floor

Fix complete metric 89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178 and the three-sector physical seed. On the 256-span, degree-22, five-time correction space of the 3a5348 family, every real coefficient choice has relative Gram error above **44.87008378 ppm** at the same labelled material-time point.

A quintic column with full knot index $j$ has support $[t_j,t_{j+6}]$. The consumer enumerates the rational endpoints of every selected support, including the three-column trim at each end. All 74 retained radial columns have their entire closed support in $[0,4/25]\cup[21/25,1]$. Their position and every positional derivative vanish throughout the open central complement at every phase.

On upper curved chart 0 take $x=273/40000$, body angle $w=1703/250000$ turns and initial phase $h=0$. Direct meridional arclength enclosures give $0.50517474246890<q<0.50517474365842$. Using the 3a5348 archive, the directed six-jet evaluator bounds this point's relative Gram norm strictly between $44.87008378$ and $45.40681855$ ppm. All edge-supported fields have these same first jets there. At the exact equator $x=0$, $w=1/128$ turn, a second independent lower bound exceeds $34.16189150$ ppm. A field attaining 1 ppm on this input must change some of these fixed first jets.

Reproduce using the R436 packet, the a291 overlay, and 3a5348 archive 62d0147fd8510044dd7c182b61c4062ec8486e74d30366e6ae859f8b791a2676.

    S=topics/visible-flexible-closed-surface/scripts
    P="$W/R436/positions"
    python "$S/2026-12-02-2f975-fixed-c3-central-support-floor.py" "$P/native.npz" "$P/metric.npz" "$W/r436-fit256/step-7.npz" "$W/c3-five256-contact.npz" "$W/c3-central-floor.json" --arc 16384

The consumer hashes to 7a92e1fa94f32500289886892ed814d51a9bdbd04c22210b8f816fb2fe953009. The receipt hashes to 412203e5e4540f10995cd58083cc3eb9eee922cd8f9a309380f4a73eff0e9a08.
