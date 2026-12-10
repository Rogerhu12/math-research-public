# One fixed finite check for the original unit-numerator branch

The original curve has J=1/D, D>0 and (D,6)=1. The prospective theorem first forces its actual rotation field to Q(sqrt(1-1728D)) on the specified support branch, then uses the two actual small Frobenius values and the actual ideal character. With n=863 and den=432, the two quadratic values are Y=-155+24 sqrt(77) and Y=-713+30 sqrt(14). The identity for the fourth power trace factors into (n-Y)(n+Y)(n^2+Y^2-4 den^2), after clearing the same denominator.

The script computes the exact quadratic norm of each of these six factors and its complete prime factorization. Only the derived primes p>37 are then tested, using y^2=x^3+3*1727*x+2*1727^2, which has j=1. It counts quadratic residues and sums the Legendre symbol, preserving the sign in a_p=-sum_x chi(x^3+a*x+b). Good reduction at each input is asserted. This is a closed finite consequence of a symbolic identity, not an expanding search over primes. The complete general theorem will retain the restrictions forcing the actual K and all denominator conditions.

Script SHA-256: 0c3a3b11544c323f7858036257c76f42c9aae301a0ea6e065bde8c51bef15d9d. Original frozen source blob before the Actions-only guard: 9fa0dbbbcddeeda1c8ab8ff13940f898aa3b9c1a.

Execution is requested on the existing public workflow serre-current-exact-research.yml; results and precise run/job pins will be recorded after actual completion. No numerical conclusion is asserted in this request.
