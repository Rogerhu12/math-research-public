# Actions certificate for the two complete old theta polynomials

GitHub Actions verified the exact symbolic identities in equations (1), (4), and (5) of the [two-polynomial source](2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md). Run [48035608026](https://github.com/Rogerhu12/math-research-public/actions/runs/48035608026) and job [147371468339](https://github.com/Rogerhu12/math-research-public/actions/runs/48035608026/job/147371468339) completed successfully. The mathematical verification recorded here is the Actions run. An earlier V8 check of two integer columns was outside the project's computation procedure and supplies no part of this certificate.

| Input or implementation | Immutable identifier |
| --- | --- |
| Mathematical source blob | `80b95a8279a7dbc8ea03e686251b58e93163ef26` |
| Source SHA-256 | `9d2f4b2d4d944e28fe9d18369c3cb757d4baeb7ec9ec6f991015312fa2420ce1` |
| [Certificate script](../scripts/check_two_integral_old_theta_polynomials.py) commit | `8d52a41618508501943be8199ee36ac0090b6f8b` |
| Script SHA-256 | `9e52d2ad83c299dd0e6d1ea5a04e9219952cbad4dfeb99244813cbddf9677020` |
| [Workflow](../../../.github/workflows/rank2-two-old-theta-polynomials.yml) and run commit | `e1b9832270a84ad761eceead8a686355178e17d0` |

The script used SymPy 1.13.3 and exact rational polynomial arithmetic. The parameters were degree 72, rotation order 3, binary weight 24, and (t=(X-8)/(4(X+1))). It retained the variables (a,b) when computing both sides of equation (5). Their coefficient pairs were ((159744,-49152)) and ((-6144,-132096)). After imposing (a=1,b=-2), the averaged polynomial with the source's common factor (2^{14}) removed was exactly (9P_1/2048). The script verified the full three-term identity at binary weight 24 and both displayed polynomials, with degrees 12 and 11 and leading coefficients 1 and 7. The certificate addresses the finite algebraic identities and leaves the nonvanishing of the moving physical residue to the arithmetic argument.
