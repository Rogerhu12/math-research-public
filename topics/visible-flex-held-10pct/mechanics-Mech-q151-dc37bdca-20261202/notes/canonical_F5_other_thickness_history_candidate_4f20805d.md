# Other H150 thicknesses in the accepted fixed material F5 space

Session: Mech-q151-4f20805d-20261202.

This is a prepared reader, with no registered producer or job. It cannot run a
history until an actual signed 0.6 mm first-point producer has completed both
source-stationarity checks and supplied the qualified physical natural tensor.

The original 2970-column Cartesian tensor and 39-column material border are
thickness-independent unit membrane and bending tensors. For another thickness,
the reader forms H(h) = h Cm + h^3 Cb without another physical source integration.
The complete accepted 0.6 mm map W0 is an invertible coordinate map on the same
six-rigid-gauge quotient. In these coordinates, factor
G(h) = W0^T H(h) W0 = L L^T and use W(h) = W0 L^(-T). All target natural modes must
remain positive. The delivered physical product W(h)^T H(h) W(h) and the rigid
gauge must meet the existing 1e-5 and 1e-8 gates. No eigenvalue is clipped. These
natural-coordinate checks are not a deformed stability test.

Each new wall starts from its own undeformed A. At a five-degree first step,
the analytic F5 seed is only a predictor; its energy and gradient are evaluated
at that wall's thickness and the state is relaxed. The 0.6 mm equilibrium is
reused only for 0.6 mm with a five-degree step. Every later point keeps its actual
previous field and the original source-stationarity threshold. A 2.5-degree
schedule follows its own A -> 2.5 -> 5 path.

Material changes propagate through both the fixed F5 parent and the canonical
F15 legacy_parent links. One sampled physical block checks the target h, Cm and
Cb before any source reading.

The target natural-reference archives and native correction preconditioner use
separate folders from the accepted 0.6 mm source. They are restored before target
reference preparation, so accepted target factorizations are not repeated.
A minimal signed history_identity.json is saved before either new target
factorization; a completed full map survives an interruption during the retained
map even when the complete source.json has not yet been written.
The native correction matrix is only a search preconditioner; its shifted
directions do not classify stability. Partial histories keep their exact fields
and physical-stop status. No uncomputed tail or other-thickness equilibrium is
substituted.

This candidate supports the five requested H150 thicknesses only. It does not
rename H150 coefficients or results as D150. A future D150 history, if needed,
must state the physical homothety and output scaling explicitly.

The request must sign amplitude_canonical_thickness_reference_4f20805d.py in its
operators map. No new request file is supplied here because the actual 0.6 mm
producer is still running. No physical calculation, equilibrium, convergence
result, or full-cycle conclusion is created by this checkpoint.
