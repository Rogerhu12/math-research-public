# Exact ranks and central-value intervals for the sixteen curves in the four complementary local sectors

Write \(E_d:y^2=x^3+d\). The following table concerns the two curves in each of the eight fixed ordered pairs. All sixteen global root numbers are \(+1\). The two-descent bounds returned by PARI are \([0,0]\) for each curve. Every listed interval for the primitive complex \(L(E_d,1)\) is strictly positive. Thus all sixteen curves have both algebraic and analytic rank zero. Applying a finite projector that yields a sum of two such products can still give zero at the origin: each individual central product is nonzero.

| Ordered pair | \(d\) | Conductor | Cremona label | \(\#E_d(\mathbf Q)_{\rm tors}\) | Rigorous interval for \(L(E_d,1)\) |
|---|---:|---:|---|---:|---|
| \((-360,3125)\) | -360 | 388800 | 388800ow1 | 1 | [1.821145422538, 1.821145422539] |
|  | 3125 | 2700 | 2700g1 | 1 | [1.100146879996, 1.100146879997] |
| \((-56250,20)\) | -56250 | 388800 | 388800fo1 | 1 | [0.392353887390, 0.392353887391] |
|  | 20 | 2700 | 2700e1 | 1 | [2.553214736762, 2.553214736763] |
| \((-9000,125)\) | -9000 | 388800 | 388800ff1 | 1 | [2.130024607747, 2.130024607748] |
|  | 125 | 900 | 900b1 | 2 | [1.881224702604, 1.881224702605] |
| \((-90,12500)\) | -90 | 388800 | 388800be1 | 1 | [1.147249726387, 1.147249726388] |
|  | 12500 | 900 | 900a1 | 1 | [1.746374314625, 1.746374314626] |
| \((-25000,45)\) | -25000 | 43200 | 43200gs1 | 1 | [3.593064664140, 3.593064664141] |
|  | 45 | 24300 | 24300f1 | 1 | [2.230438516312, 2.230438516313] |
| \((-250,4500)\) | -250 | 43200 | 43200fk1 | 1 | [1.935255788988, 1.935255788989] |
|  | 4500 | 24300 | 24300c1 | 1 | [2.070555702274, 2.070555702275] |
| \((-1000,1125)\) | -1000 | 14400 | 14400cz1 | 2 | [1.536013537633, 1.536013537634] |
|  | 1125 | 24300 | 24300b1 | 1 | [2.608736714276, 2.608736714277] |
| \((-10,112500)\) | -10 | 14400 | 14400da1 | 1 | [3.309240849836, 3.309240849837] |
|  | 112500 | 24300 | 24300e1 | 1 | [0.605434160140, 0.605434160141] |

The certificate constructs each curve on its indicated original Weierstrass model. It computes the exact conductor by Tate's algorithm and the global sign, retrieves the Cremona Mordell–Weil basis, and calls PARI's rational two-descent. In each row the lower and upper bounds coincide at zero. These are exact rank bounds; no numerical height or conjectural order of a Tate–Shafarevich group enters.

For a positive-sign curve of conductor \(N\), modularity and the functional equation give
\[
 L(E,1)=2\sum_{n\ge1}\frac{a_n}{n}\exp(-2\pi n/\sqrt N).
\]
The computation uses \(T=8(\lfloor\sqrt N\rfloor+1)\) exact Hecke coefficients. With \(q=\exp(-2\pi/\sqrt N)\) the absolute tail is at most \(4q^{T+1}/(1-q)\), by \(|a_n|\le d(n)\sqrt n\le 2n\). The Machin formula for \(\pi\), integer square root, exponential enclosures and the geometric recursion for powers of \(q\) are all rounded outwards on the \(10^{-80}\) grid. This includes the tail before displaying the twelve decimal places. The independent descent computation and these intervals provide two separate checks in all sixteen cases.

The exact inputs, original eight pairs and the local rank and central-value calculations are in [the certificate script](../scripts/certify_fixed_sixteen_cubic_packet.py), committed at [9e3641f5db61fabb30618dec472fd41b9a0809ca](https://github.com/Rogerhu12/math-research-public/commit/9e3641f5db61fabb30618dec472fd41b9a0809ca). Its SHA-256 is `f1a97aee2fe1741fb8f571336883ef7cd222892a5d8fab17f2f63568a8cb98ab`. The source and the integer interval routines were checked out at [edac03d643cddacb62bf3b4d696954425602e6b0](https://github.com/Rogerhu12/math-research-public/commit/edac03d643cddacb62bf3b4d696954425602e6b0). GitHub Actions ran PARI 2.15.4 with pari-elldata 0.20210301-1 on Ubuntu 24.04. The log records all sixteen signs, labels, descent intervals, torsion orders and analytic enclosures. [Successful certificate job](https://github.com/Rogerhu12/math-research-public/actions/runs/48054647100/job/147436891269).

The association of these ordered pairs to the complete local torus eigenspaces uses the separate proofs of the projections at 2, 3 and 5. The numerical certificate proves rank and central-value assertions for the sixteen named curves independently of those projections. It gives no new rank-two curve and no bound at a varying physical prime.
