# Global audit: R28's original integral quadratic moment

Read on 2026-12-03 at commit `dfc6df4dadffdcd676ce8373ffe9860db1e4d8ed`. Sources are the companion session `Astra-2Sha-a091f83b-20261203/results/R28-two-normalized-diagonal-classes-and-the-usual-shafarevich-tate-groups.md` (blob `6d5af8a2fb5ec142dd01c8877d690b2897286224`) and `R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md` (blob `1fdbe9ad8303441d43a33f92a048e496720b86e6`). Both were read in full. This audits the interfaces and quantifiers; it is not a second proof of the registered results.

## What is now an exact original interface

The study set is ordinary and has density 1/8: `(−1/p)=+1`, `(137/p)=(30003/p)=−1`, hence `(219/p)=+1`. It is not the earlier set with both `(137/p)` and `(219/p)` negative. Both weight-one forms in this particular triple are regular. The two refinements are distinct eigenpoints, with no claim that they are branches at one eigenpoint.

Write `e_d=ord_U F_d`, let `t_d` be the index of the actual reversed compact line in its local line, and let `tau_d` be the length of the torsion in the reversed Selmer complex's H^2 over `L[[U]]`. R28 proves `e_d=2 t_d+tau_d`. The number of its nonzero cyclic torsion factors, rather than their total length, is the usual Sha corank `delta_d`. Its actual diagonal class is a unit times `U^(tau_d/2) V^(e_d'/2)` in the original reversed rank-one global line. After division by precisely the independent transverse factor `V^(e_d'/2)`, its central global class is nonzero if and only if the corresponding usual Sha primary group is finite.

The companion proof identifies the full ray system, including the finite CM character, with the original marked Robert functions. For the one fixed smoothing ideal `(2+i)`, primary generator `−1+2i`, the identity is

`z_(d,a) = 3 (psi_(d,p*)(sigma_a) [sigma_a] − 5) Z_d^R`.

The smoothing factor is an integral Iwasawa unit for `p>5`: the norm of its augmentation difference is 20 or 40. Consequently no missing p-denominator remains in the consequence

`delta_d>0 => Z_d^R in U^3 S_rel`,

where the integral relaxed module is free of rank one over `Z_p[[U]]`.

## What the first finite layer does and does not detect

Let `xi_(d,p)` be the actual projected class over the first degree-p anticyclotomic extension. Infinite usual Sha implies

`sum_(j=0)^(p−1) binom(j+2,2) gamma^j xi_(d,p) = 0`.

This is an equality of the indicated mod-p global cohomology classes. After the specified CM character projection it is a p-th-power assertion for the stated Kummer product in the division-field compositum. Nonzero for either target is therefore a sufficient certificate for the desired finiteness at this p. R28 does not claim the converse for this mod-p moment. In particular, finite Sha may still leave an integral p-divisibility in this single finite-layer test.

The primitive input, CM character, auxiliary norm and entire degree-p orbit must be retained in any transfer. Raw multiplicative independence before the character projector does not decide the quadratic moment. A gamma-fixed Pell unit cannot read it by a direct invariant pairing: the sum of its coefficients is `binom(p+2,3)=0 mod p` for p>3.

## Remaining global assertion

One still needs a nonvanishing statement for infinitely many study primes for at least one of the two prescribed original moments (sufficient), or for the normalized characteristic-zero classes (equivalent to usual finiteness on this set). R28 has removed an original-system and integrality comparison, not this cross-prime nonvanishing. A generic big class or a nonzero different character component supplies no such statement without an explicit projection to this moment. Parent R20/R22's nonzero actual BF component on the overlapping ordinary set should likewise retain its own representation and derivative; no equality with this quadratic moment has been registered in the texts audited here.

