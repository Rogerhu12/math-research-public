# Exact certificates for the original seven-neighbor support

Session: Astra-rank2-Sha-405cb21f-20261207. Date: 2026-12-07 (Asia/Taipei).

## Scope and execution status

The two scripts contain their complete parameters. The local cyclotomic identities have passed an exact JavaScript BigInt implementation in the active session. Both Python scripts passed public Actions run 47705671403, job 146259541169, at commit cd9ce993070e4f01374e4599d473ec8534d29871 on 2026-12-06 21:43 UTC. The reproducibility receipt and full mathematical use are in R1217.

- scripts/check_original_old_places.py: arithmetic in Z[zeta_96] and Z[zeta_9]; 256 rank-one identities, 256 conjugate-sign identities, 1024 rational-unit tests, 256 norm-37 decompositions, the two 16-entry torus checks and the exact ternary overlap.
- scripts/check_seven_neighbor_central_values.py: M=3500, scale B=10^12; exact rational bounds on pi, sqrt(N), exponentials, Fourier sums and all error terms. The eight (D,N) parameters are embedded in the script.
- Public workflow: .github/workflows/rank2-sha-exact-local-certificates.yml; push or manual trigger, standard Python, no downloaded mathematical data, no result artifacts committed.

## Coordinate convention

For the original E24/E-3 pair the old modulus is N=144. R1191 uses
W(t+delta*j)=sum_k b_k a_(k+t) exp(2*pi*i*j*(2k+t)/(2N)).
The physical variables are Q=t/36 and P=j/4, so multiplication by x+y*delta has matrices
[[x,-3y],[y,x]] on (t,j), and [[x,9y],[-y/3,x]] on (P,Q).
At 2, t=9t2, j=9j2, k=9k2 gives the phase zeta_32^(9*j2*(2*k2+t2)).
The script uses this phase, not the differently scaled E17 grid.

## Central-value argument

The surviving ordered pairs are (E96,E-12), (E-32928,E4116),
(E4704,E-588), (E-1613472,E201684), where E_D is y^2=x^3+D.
The base conductors are 15552 and 972, as in R1211. At 2 the added factors
7 and -7 are respectively a cube and a square. At 3 the additional cubic
character has conductor at most delta^2, below the original delta^4, and
the quadratic character is unramified, so the old conductor exponent 5
is unchanged. At 7 any new bad reduction has valuations 2, 3 or 5 modulo
6 and is tame additive potentially good, with exponent 2. Thus the
conductors in the script and the rule a_l=0 at all bad primes are exact.

At good primes direct point counts give a_l; Hecke recurrences and
multiplicativity give a_n. The bound |a_n|<=d(n)*sqrt(n)<=2n controls all
tails. The two Fricke points have heights 11/(10*sqrt(N)) and
10/(11*sqrt(N)); their certified nonzero values have positive product
if the root number is +1. For that sign, L(E,1)/2 is the exponentially
convergent sum of a_n/n at height 1/sqrt(N).

The script proves every required sign and positivity with rational
intervals. Machin's formula, alternating arctangent and exponential
bounds, and integer square roots bound each exponential base within
1/B. Integer Horner rounding costs at most (2M+1)/B. For rho=497/500,
the base replacement errors are 2/(B*(1-rho)^2) and
2*(1+rho)/(B*(1-rho)^3); the exact inequality rho^(M+1)<10^-9 bounds
the remaining tails. Their combined errors are less than 10^-5 for
the half L-value and 1/500 for each Fricke value.

This is a finite rank-zero/support certificate. Even after it passes,
it does not establish cross-prime nonvanishing for a rank-two curve.

## Verified public receipt

Run: https://github.com/Rogerhu12/math-research-public/actions/runs/47705671403

- Local script SHA-256: 3c5d5dcd6c8777d700080905e65ba72d81ea016007f40fd3ad42ee10d082f251
- Central-value script SHA-256: 2748b44f00fa2d3de303b58643584eb68d76d74e20743921cf8cf3e4e072a58b
- Local stdout SHA-256: 3eadc13978b6909ccd4b54f5b15b855ae210ef4015ffab1aba6a21405dba3e55
- Central-value stdout SHA-256: 1811b9a55a6ecb03b49fe7a6f20c37f1024c5e96b5ede9b4931eef40bcd41d23

All local assertions and all eight strict central-value positivity assertions passed. Recomputable output files are not committed.
