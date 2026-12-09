# Measure the new GC/frame defect inputs on the actual frozen core

The [fixed-material residual theorem](../results/R940-a-fixed-material-residual-majorant-controls-the-true-Gauss-Codazzi-shoulder-and-its-full-world-twojet.md) needs quantities not supplied by the old one-ppm Gram bound: full third jets, both r/s PDE residuals, an orthonormal frame residual and all six-jet algebraic defects.

This first calculation restores only the same shared-jet member 713ad11e459444ab7d63d68c5595e105bc5c4de6cf0868848d9a6af7cfabdeb6 and exact-waist primitive 06a3eaff339310bd6cc213b337636152b18c66b56328f3ac8cf39c63b82bea98. It performs no PDE integration, physical optimization or old full Gram certification. The primitive already contains directed remainders through order three. The diagnostic evaluates its midpoint polynomials and the actual tensor-quintic shared correction in floating point; it does not convert these evaluations into interval upper bounds.

All 1024 original angular cells and four depth cells receive three angular offsets and five positive depth offsets, for 61,440 actual derivative evaluations. The actual physical x coordinate is waist arclength, with u=x/R. Third derivatives differentiate the same positional quintic, not independent supplied derivative values. The surface normal and longitudinal tangent are normalized from that position. Gauss-compatible k,m,n enter the exact residual formulas, including the algebraically cancelled incoming 1/z expression.

The output saves every sampled residual and full material address, plus depth profiles. It also reports an illustrative scalar-majorant value formed from finite maxima. This number is explicitly not a rigorous distance bound: a continuous residual enclosure remains necessary. Its purpose is to decide whether natural interval bounds on this input are useful or whether a better trial representation is needed.

[Actual configuration](../computations/20261209-measure-the-actual-shared-core-third-jets-and-fixed-material-GC-defects.json). [Source](../scripts/r940_measure_actual_shared_core_third_jets_and_fixed_material_GC_defects.py). No result is claimed before the unique native run returns its receipt.
