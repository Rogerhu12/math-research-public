# One fixed finite check for the original unit-numerator branch

The original curve has J=1/D, D>0 and (D,6)=1. The prospective theorem first forces its actual rotation field to Q(sqrt(1-1728D)) on the specified support branch, then uses the two actual small Frobenius values and the actual ideal character. With n=863 and den=432, the two quadratic values are Y=-155+24 sqrt(77) and Y=-713+30 sqrt(14). The identity for the fourth power trace factors into (n-Y)(n+Y)(n^2+Y^2-4 den^2), after clearing the same denominator.

The script computes the exact quadratic norm of each of these six factors and its complete prime factorization. Only the derived primes p>37 are then tested, using y^2=x^3+3*1727*x+2*1727^2, which has j=1. It counts quadratic residues and sums the Legendre symbol, preserving the sign in a_p=-sum_x chi(x^3+a*x+b). Good reduction at each input is asserted. This is a closed finite consequence of a symbolic identity, not an expanding search over primes. The complete general theorem will retain the restrictions forcing the actual K and all denominator conditions.

Script SHA-256: 0c3a3b11544c323f7858036257c76f42c9aae301a0ea6e065bde8c51bef15d9d. Original frozen source blob before the Actions-only guard: 9fa0dbbbcddeeda1c8ab8ff13940f898aa3b9c1a.

Completed successfully on the existing public workflow serre-current-exact-research.yml: [run 48445029261, job 148806296133](https://github.com/Rogerhu12/math-research-public/actions/runs/48445029261/job/148806296133), source commit 469dec82bed6dfe89ae6cebfcf2ee933cc11fc37. The exact extracted stdout below has SHA-256 1c96cc2907fd1ece6c89cc435dd12f34937248cbe31e951bdfb60d11932fde46. The complete original-curve proof is [the reciprocal-integer theorem](../results/R2119-all-coefficient-classes-on-the-original-reciprocal-integers-and-a-fixed-numerator-bound.md).

```text
SOURCE_COMMIT=469dec82bed6dfe89ae6cebfcf2ee933cc11fc37
BEGIN_COMPUTATION=unit-numerator-six-norms-and-seven-traces
norm 77 991972 [2, 247993]
norm 77 456912 [2, 3, 19, 167]
norm 77 179995300 [2, 5, 31, 1873]
norm 14 2471176 [2, 103, 2999]
norm 14 9900 [2, 3, 5, 11]
norm 14 243990456964 [2, 103, 2351, 251897]
trace 103 -6
trace 167 -18
trace 1873 -54
trace 2351 42
trace 2999 6
trace 247993 -505
trace 251897 -443
END_COMPUTATION={"name": "unit-numerator-six-norms-and-seven-traces", "exit_code": 0}
```
