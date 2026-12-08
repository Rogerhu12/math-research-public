# Exact ranks and central values of the fifty-four fixed cubic twists at 2, 3 and 5

Among the fifty-four curves \(E_d:y^2=x^3+d\) in the two families below, precisely \(d=-648,-200,225\) have rational rank two. Each has global root number \(+1\). The other curves comprise twenty-six of rational rank zero with strictly positive central \(L\)-value and twenty-five of rational rank one with global sign \(-1\). For every curve the two-descent lower and upper bounds coincide. The point-reduction certificates below prove the three lower bounds of two independently.

## Input and ranks

For each seed \(b_0\in\{-8,1\}\), take the 27 ordered triples \(0\leq a,b,c\leq2\). The original coefficient is \(b_0(2^a3^b5^c)^2=d s^6\). The script removes sixth powers, verifies the identity with the recorded positive \(s\) and checks that all 54 resulting coefficients are distinct. Thus \((x,y)\mapsto(s^2x,s^3y)\) identifies each displayed model with its original input. PARI computes conductor, root number, torsion subgroup and rational two-descent on the displayed model. It also retrieves the rational points attached to its Cremona identification and checks the curve equation on those points.

### Seed \(-8\)

| \((a,b,c)\) | Original coefficient | \(s\) | \(d\) | Conductor | Cremona label | Sign | Rank | Torsion order | \(L(E_d,1)\) |
|---|---:|---:|---:|---:|---|:---:|---:|---:|---|
| 0, 0, 0 | -8 | 1 | -8 | 576 | 576e1 | + | 0 | 2 | [1.717315342254, 1.717315342255] |
| 0, 0, 1 | -200 | 1 | -200 | 43200 | 43200kl1 | + | 2 | 1 | 0 (rank) |
| 0, 0, 2 | -5000 | 1 | -5000 | 43200 | 43200ha1 | − | 1 | 1 | 0 (sign) |
| 0, 1, 0 | -72 | 1 | -72 | 15552 | 15552bx1 | − | 1 | 1 | 0 (sign) |
| 0, 1, 1 | -1800 | 1 | -1800 | 388800 | 388800ok1 | + | 0 | 1 | [4.178023520675, 4.178023520676] |
| 0, 1, 2 | -45000 | 1 | -45000 | 388800 | 388800o1 | + | 0 | 1 | [2.443322977025, 2.443322977026] |
| 0, 2, 0 | -648 | 1 | -648 | 15552 | 15552bq2 | + | 2 | 1 | 0 (rank) |
| 0, 2, 1 | -16200 | 1 | -16200 | 388800 | 388800js2 | − | 1 | 1 | 0 (sign) |
| 0, 2, 2 | -405000 | 1 | -405000 | 388800 | 388800od2 | − | 1 | 1 | 0 (sign) |
| 1, 0, 0 | -32 | 1 | -32 | 1728 | 1728m1 | + | 0 | 1 | [1.363034090427, 1.363034090428] |
| 1, 0, 1 | -800 | 1 | -800 | 14400 | 14400df1 | − | 1 | 1 | 0 (sign) |
| 1, 0, 2 | -20000 | 1 | -20000 | 43200 | 43200kd1 | + | 0 | 1 | [4.195359916437, 4.195359916438] |
| 1, 1, 0 | -288 | 1 | -288 | 15552 | 15552by1 | − | 1 | 1 | 0 (sign) |
| 1, 1, 1 | -7200 | 1 | -7200 | 388800 | 388800h1 | + | 0 | 1 | [1.658049732967, 1.658049732968] |
| 1, 1, 2 | -180000 | 1 | -180000 | 388800 | 388800jr1 | + | 0 | 1 | [0.969633366006, 0.969633366007] |
| 1, 2, 0 | -2592 | 1 | -2592 | 15552 | 15552bm2 | + | 0 | 1 | [1.965835331233, 1.965835331234] |
| 1, 2, 1 | -64800 | 1 | -64800 | 388800 | 388800of2 | − | 1 | 1 | 0 (sign) |
| 1, 2, 2 | -1620000 | 1 | -1620000 | 388800 | 388800i2 | − | 1 | 1 | 0 (sign) |
| 2, 0, 0 | -128 | 2 | -2 | 1728 | 1728v1 | − | 1 | 1 | 0 (sign) |
| 2, 0, 1 | -3200 | 2 | -50 | 43200 | 43200hn1 | − | 1 | 1 | 0 (sign) |
| 2, 0, 2 | -80000 | 2 | -1250 | 14400 | 14400dm1 | − | 1 | 1 | 0 (sign) |
| 2, 1, 0 | -1152 | 2 | -18 | 15552 | 15552bz1 | − | 1 | 1 | 0 (sign) |
| 2, 1, 1 | -28800 | 2 | -450 | 388800 | 388800jt1 | + | 0 | 1 | [2.631989890327, 2.631989890328] |
| 2, 1, 2 | -720000 | 2 | -11250 | 388800 | 388800oe1 | + | 0 | 1 | [1.539197025222, 1.539197025223] |
| 2, 2, 0 | -10368 | 2 | -162 | 15552 | 15552bp2 | + | 0 | 1 | [3.120569072797, 3.120569072798] |
| 2, 2, 1 | -259200 | 2 | -4050 | 388800 | 388800n2 | − | 1 | 1 | 0 (sign) |
| 2, 2, 2 | -6480000 | 2 | -101250 | 388800 | 388800ke2 | − | 1 | 1 | 0 (sign) |

### Seed \(1\)

| \((a,b,c)\) | Original coefficient | \(s\) | \(d\) | Conductor | Cremona label | Sign | Rank | Torsion order | \(L(E_d,1)\) |
|---|---:|---:|---:|---:|---|:---:|---:|---:|---|
| 0, 0, 0 | 1 | 1 | 1 | 36 | 36a1 | + | 0 | 6 | [0.701091052662, 0.701091052663] |
| 0, 0, 1 | 25 | 1 | 25 | 2700 | 2700u1 | + | 0 | 3 | [2.460003208905, 2.460003208906] |
| 0, 0, 2 | 625 | 1 | 625 | 2700 | 2700h1 | − | 1 | 3 | 0 (sign) |
| 0, 1, 0 | 9 | 1 | 9 | 972 | 972c1 | − | 1 | 3 | 0 (sign) |
| 0, 1, 1 | 225 | 1 | 225 | 24300 | 24300x1 | + | 2 | 3 | 0 (rank) |
| 0, 1, 2 | 5625 | 1 | 5625 | 24300 | 24300z1 | + | 0 | 3 | [2.992447285264, 2.992447285265] |
| 0, 2, 0 | 81 | 1 | 81 | 972 | 972b2 | + | 0 | 3 | [2.022296538898, 2.022296538899] |
| 0, 2, 1 | 2025 | 1 | 2025 | 24300 | 24300g2 | − | 1 | 3 | 0 (sign) |
| 0, 2, 2 | 50625 | 1 | 50625 | 24300 | 24300k2 | − | 1 | 3 | 0 (sign) |
| 1, 0, 0 | 4 | 1 | 4 | 108 | 108a1 | + | 0 | 3 | [1.112912674522, 1.112912674523] |
| 1, 0, 1 | 100 | 1 | 100 | 900 | 900c1 | − | 1 | 3 | 0 (sign) |
| 1, 0, 2 | 2500 | 1 | 2500 | 2700 | 2700t1 | + | 0 | 3 | [1.141832342510, 1.141832342511] |
| 1, 1, 0 | 36 | 1 | 36 | 972 | 972d1 | − | 1 | 3 | 0 (sign) |
| 1, 1, 1 | 900 | 1 | 900 | 24300 | 24300y1 | + | 0 | 3 | [4.061375813927, 4.061375813928] |
| 1, 1, 2 | 22500 | 1 | 22500 | 24300 | 24300w1 | + | 0 | 3 | [2.375106984294, 2.375106984295] |
| 1, 2, 0 | 324 | 1 | 324 | 972 | 972a2 | + | 0 | 3 | [1.605097826619, 1.605097826620] |
| 1, 2, 1 | 8100 | 1 | 8100 | 24300 | 24300j2 | − | 1 | 3 | 0 (sign) |
| 1, 2, 2 | 202500 | 1 | 202500 | 24300 | 24300l2 | − | 1 | 3 | 0 (sign) |
| 2, 0, 0 | 16 | 1 | 16 | 27 | 27a3 | + | 0 | 3 | [0.588879583428, 0.588879583429] |
| 2, 0, 1 | 400 | 1 | 400 | 675 | 675c1 | + | 0 | 3 | [1.033136608569, 1.033136608570] |
| 2, 0, 2 | 10000 | 1 | 10000 | 225 | 225b1 | + | 0 | 3 | [1.208363907782, 1.208363907783] |
| 2, 1, 0 | 144 | 1 | 144 | 243 | 243b1 | + | 0 | 3 | [1.224918895215, 1.224918895216] |
| 2, 1, 1 | 3600 | 1 | 3600 | 6075 | 6075bc1 | − | 1 | 3 | 0 (sign) |
| 2, 1, 2 | 90000 | 1 | 90000 | 6075 | 6075bd1 | − | 1 | 3 | 0 (sign) |
| 2, 2, 0 | 1296 | 1 | 1296 | 243 | 243a2 | − | 1 | 3 | 0 (sign) |
| 2, 2, 1 | 32400 | 1 | 32400 | 6075 | 6075o2 | + | 0 | 3 | [1.490040829778, 1.490040829779] |
| 2, 2, 2 | 810000 | 1 | 810000 | 6075 | 6075n2 | + | 0 | 3 | [0.871381163386, 0.871381163387] |

For curves with sign \(-1\) the functional equation gives the central zero. For each positive-rank curve of sign \(+1\), the implication from analytic rank zero to algebraic rank zero gives the exact vanishing. The positive values use the integral enclosure described below. In particular the rows \(d=324,-20000,22500\) give the three nonzero reference values required in the comparison with \(E_{225}\).

## Independent rational points

Use the following ordered pairs. Their coordinates are on the displayed Weierstrass models.

| \(d\) | \(P\) | \(Q\) |
|---:|---|---|
| \(-200\) | \((6,4)\) | \((9,23)\) |
| \(-648\) | \((18,72)\) | \((9,9)\) |
| \(225\) | \((-6,3)\) | \((6,21)\) |

The rational torsion order is prime to \(5\) in each case. For every line \([a:b]\in\mathbf P^1(\mathbf F_5)\), the table gives a good prime \(\ell\), the reduction group order \(n_\ell\), and the nonzero point
\[
 [n_\ell/5]\left([a]\widetilde P+[b]\widetilde Q\right)
          \in E_d(\mathbf F_\ell)[5].
\]
The displayed map kills \(5E_d(\mathbf F_\ell)\). Thus the two rational points are independent in \(E_d(\mathbf Q)/5E_d(\mathbf Q)\). Reduction of a primitive rational relation would yield a nonzero relation modulo \(5\), which proves rank at least two. The two-descent upper bound two proves equality.

| \(d\) | \((a,b)\) | \(\ell\) | \(n_\ell\) | Nonzero reduction |
|---:|---|---:|---:|---|
| -200 | (0, 1) | 29 | 30 | (18, 8) |
| -200 | (1, 0) | 29 | 30 | (6, 4) |
| -200 | (1, 1) | 29 | 30 | (18, 21) |
| -200 | (1, 2) | 59 | 60 | (48, 48) |
| -200 | (1, 3) | 29 | 30 | (18, 8) |
| -200 | (1, 4) | 29 | 30 | (6, 25) |
| -648 | (0, 1) | 29 | 30 | (22, 16) |
| -648 | (1, 0) | 59 | 60 | (28, 8) |
| -648 | (1, 1) | 29 | 30 | (22, 16) |
| -648 | (1, 2) | 29 | 30 | (8, 3) |
| -648 | (1, 3) | 29 | 30 | (8, 26) |
| -648 | (1, 4) | 29 | 30 | (22, 13) |
| 225 | (0, 1) | 29 | 30 | (17, 18) |
| 225 | (1, 0) | 29 | 30 | (23, 3) |
| 225 | (1, 1) | 29 | 30 | (17, 11) |
| 225 | (1, 2) | 59 | 60 | (19, 57) |
| 225 | (1, 3) | 29 | 30 | (17, 18) |
| 225 | (1, 4) | 29 | 30 | (23, 26) |

## Exact evaluation and reproduction

For sign \(+1\) the modular functional equation gives
\[
 L(E,1)=2\sum_{n\geq1}\frac{a_n}{n}q^n,\qquad
 q=\exp(-2\pi/\sqrt N).
\]
The calculation uses \(T=8(\lfloor\sqrt N\rfloor+1)\) exact Hecke coefficients from the original model. From \(|a_n|\leq d(n)\sqrt n\leq2n\), the omitted tail has absolute value at most \(4q^{T+1}/(1-q)\). All roundings for \(\pi,\sqrt N\), the exponential and accumulated powers use outward integer endpoints on a \(10^{-80}\) grid. The printed endpoints include the absolute tail before conversion to twelve decimal places. The scripts and the companion derivation give the complete arithmetic. [Fifty-four-curve script](../scripts/screen_fifty_four_fixed_cubic_twists.py), [finite-field and interval wrapper](../scripts/certify_fixed_sixteen_cubic_packet.py), [integer interval arithmetic](../scripts/certify_a102_actual_conductor.py), [companion sixteen-curve certificate](2026-12-08-actions-certificate-for-the-sixteen-curves-in-the-complementary-cubic-sectors.md).

GitHub Actions executed the script on Ubuntu 24.04 with PARI/GP 2.15.4 and pari-elldata 0.20210301-1. The script commit is `56a2560cadb12ac8efadcd1ef76001eab1a3244c`, its verified SHA-256 is `1fcd392eb2ea1212f8b5f7f0184af26f420268011fa67a30fcdf322807162555`, and the job checked out `a7cd936a2f57bc74505d06d78e9c2f88f83b19bc`. Run 48055966757, job 147441437254, completed successfully and printed one complete JSON row for every input plus the final distinctness and checksum record. [Immutable input commit](https://github.com/Rogerhu12/math-research-public/commit/a7cd936a2f57bc74505d06d78e9c2f88f83b19bc), [complete certificate log](https://github.com/Rogerhu12/math-research-public/actions/runs/48055966757/job/147441437254).

The finite theta comparison has to identify each curve's original local vectors at 2, 3 and 5 separately. This certificate supplies the rational ranks, rational points, root numbers and central values for that comparison. The assertion concerning infinitely many primes for one of the three rank-two curves remains open.
