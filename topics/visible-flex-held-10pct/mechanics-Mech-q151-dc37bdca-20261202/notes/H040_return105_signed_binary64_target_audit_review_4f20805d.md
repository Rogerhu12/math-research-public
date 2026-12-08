# Signed-vector target compatibility for H040 return105

This is a pure-source audit of the already executed 452 physical archive. It
does not rerun a material integral, equilibrium, trial, or physical decision.
The original 2e-5 stationarity tolerance and 2% convergence threshold do not
change. No physical continuation is dispatched by this review.

## Actual evidence

The 466 probe (run 48021038067, job 147324342125, execution source
e15e7bb461c0e8708a7dc0f633e3eb9664dc8dde) completed successfully. Its 9735-byte
JSON has SHA256 c871657d39677741b9eae90b0c7ce4ddca5916c19ee1dd496fca4edb78892644
and is pinned in the parameter file at commit
98235c9523cafc1f888befaf6c325530e42679bd.

The signed 452 ZIP (artifact 16145967520; 3266804 bytes;
7e0644c9d4ef93361a88afc734a978d1709ada50bbb01e517c9fdf3172b2c0a0)
has 415 members and no JSONL files. Thus the unrecorded runtime slope cannot be
recovered from a trial log. The i21 direction contains actual 650-component
binary64 delta and gradient vectors. The independently stored same-parent
projected gradient NPZ also exists and its raw hash agrees. The probe verifies
their exact rational dot product and sum of absolute products.

The original readback failed only at its target identity for i21, alpha=1:
the recorded target is -3.3394941282149e-10 Nmm while recomputing from the saved
direction slope gives -3.3394941282149004e-10 Nmm. The actual saved floating
energy difference is -1.8614060266486376e-6 Nmm. This evidence does not identify
the cause of the different last bit or the unrecorded execution slope.

## Arithmetic model and derivation

Let p_i = delta_i * gradient_i be exact rational products of the signed
binary64 values, S = sum(p_i), and A = sum(abs(p_i)). The audit uses Fraction
throughout its authoritative comparisons.

For a normal binary64 operation, rho = 2^-52 bounds the relative rounding
error under any IEEE nearest or directed rounding mode. This is derived from
the binary64 spacing, not a configurable tolerance. Each operand must be zero
or normal and finite. This also excludes subnormal operands affected by DAZ.

The model is an ordinary binary64 product/reduction tree, with optional FMA,
or a higher-precision evaluation with at most one final binary64 conversion.
Arbitrary additional conversions or algorithmic transformations are not
identified or claimed by this model. There are at most n products,
n-1 additions, one final conversion to binary64, and the two original Armijo
coefficient multiplications: K = 2*n+2 rounding operations. Higher precision
or FMA cannot increase this count or the stated per-operation bound. The
audit does not claim knowledge of the particular historical reduction tree.

With K*rho < 1, gamma_K = K*rho/(1-K*rho) bounds the deviation of any product
of at most K factors (1+e_j), abs(e_j)<=rho. Expanding the reduction expression
per original product therefore gives

    T = c * alpha * S
    B = gamma_K * abs(c * alpha) * A
    recorded_target in [T-B, T+B]

Here c is the exact binary64 value of the source literal 1.e-4, not the
mathematical rational 1/10000. Alpha is the actual signed trial value.

Range conditions are checked before applying this model. All exact products
lie on a dyadic grid. Its denominator exponent, plus those of c and alpha,
must not exceed 1022. Rounding a multiple of that grid cannot create a finer
grid; hence every nonzero intermediate remains normal. Separately, the
unscaled dot bound, rounded coefficient bound, and full scaled bound must
remain below the largest finite binary64 value. The saved direction slope
must also belong to the corresponding exact dot enclosure. Unsupported
subnormal or overflow cases fail this source audit; they are not assigned
a guessed tolerance. In addition to continuous interval membership, the saved
slope and recorded target must themselves be normal (or zero) and lie on their
respective proven dyadic output grids. This excludes values that are within
an enclosure but impossible on the stated operation lattice. In the received
i21 evidence their reduced denominator exponents are 71 and 84; the exact-dot
denominator exponent alone is 163, so both extra source conditions hold.

For i21, using the actually received exact S and A, K=1302 gives approximately
B=9.662527507717304e-23 Nmm. The approximate target interval is
[-3.339494128215866e-10, -3.3394941282139336e-10] Nmm. The full rational endpoints,
not these illustrative decimal values, control the implementation.

## Preserve the original physical decision

The saved floating energy difference must be <= the entire interval's lower
endpoint (the Armijo energy comparison is true throughout), or > its upper
endpoint (false throughout). An interval containing a change of truth is
rejected. The invariant result must agree with the comparison against the
actual recorded target. No target, energy, displacement, step length, radius,
secant, or accepted flag is rewritten.

The exact original target comparison remains the first branch. Only if it
fails does the strict source-compatibility audit run. Every other term in the
original verify_search assertion remains unchanged, including the actual
recorded Armijo inequality, field/gradient identities, pose, constraints,
history prefix, energies, and accepted-state linkage. The original 21-step
predecessor and its 2009/2218 trial cursor remain the same.

## Implementation and provenance

The new wrapper checks the original reader, worker, native solver, and probe
signatures. It dynamically copies only the original verify_search function
and replaces the single expression

    target==1.e-4*alpha*m['slope_Nmm']

with

    target_audit.compatible(z,it,alpha,m,v,dec)

The original modules and files are not edited. The top reader still calls
physical_reader.run; that run resolves verify_search through its module
globals while the temporary patch is active. The audit obtains actual
vectors from the original verified NPZ read and verifies the same-parent
independent measured-gradient NPZ before forming exact products.

The output identifies the real wrapper and request, retains the original
document-generator references, adds the wrapper reference, and attaches the
separate audit receipt. Numerical compatibility is labelled explicitly;
unrecorded_runtime_slope_reproduced is false. An adapted successful readback
must not be described as an unchanged original reader passing or as
bit-for-bit runtime replay.

Validation so far: actual probe and small JSON signatures were checked;
the bound derivation and source patch scope received independent static
review. Python compilation and the complete adapted 452 readback have not
run in this unavailable native environment. The review contains no main
update and launches no job.
