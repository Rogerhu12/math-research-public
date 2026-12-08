# The complete original equality fiber and the two rational Mordell–Weil marks

Use \(E:y^2=x^3+1\), \(X=x^3\), \(K=\mathbf Q(\sqrt{-3})\), \(\delta=\sqrt{-3}\), and the common degree-360 sections \(s_A=-27s_{225}(2z)/64\), \(s_B=h_{-200}(\delta z)\). Their actual ratio \(\mathcal U=s_A/s_B\) belongs to \(\mathbf Q(X)\). This certificate determines its degree, its complete zero fiber after subtracting one, and its values at the two original independent rational points on \(E_{225}\). The nonzero primitive cell masses in these fibers give characteristic-zero readings. Their mass-weighted Mellin derivatives are the ones in the original Selmer criteria. [Two physical sections and their normalizations](2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md), [non-torsion point and the fixed fiber at 11](2026-12-08-a-simple-non-torsion-zero-on-the-equality-fiber-of-the-two-original-rank-two-measures.md).

## Rational functions used in the certificate

Write \(Y=X+1,\ Z=X-8,\ C=X+4,\ J=X^2+20X-8\), and set
\[
L=X^3-96X^2+48X+64,\quad B_3=X^3+228X^2+48X+64,\quad
\Psi_5=32Y^2J-27XC^3,\quad W=7C^6+108X^2C^3+11664X^4 .
\]
Let \(P=XYZ^2 CL\Psi_5(7X^2-4X+16)\) and \(Q=XYZJC B_3\Psi_5 W\).
For a polynomial \(F\) put \(F^{\rm hom}(a,b)=b^{\deg F}F(a/b)\).
Before common-factor cancellation, the exact ratio is
\[
  \mathcal U(X)=
 \frac{-Y^3 P^{\rm hom}(XZ^3,64Y^3)}
      {X^2 Q^{\rm hom}(-C^3,27X^2)} .
\]
In fact \(x(2z)^3=XZ^3/(64Y^3)\) and \(x(\delta z)^3=-C^3/(27X^2)\). The sigma division factors are \(\sigma(2z)/\sigma(z)^4=-2y\) and \(\sigma(\delta z)/\sigma(z)^3=\delta x\). Raising them to the required powers 90 and 120, respectively, and retaining the physical coefficient \(-27/64\), gives precisely this expression. Both polynomials upstairs have degree 59 and their gcd has degree 32. Calling their coprime monic reductions \(N,D\), one obtains \(\deg N=\deg D=27\). The map \(E\to\mathbf P^1_X\) has degree six, so \(\mathcal U\) has degree 162 on \(E\).

There is an independent divisor calculation. Identify \(E[420]\) with \(\mathcal O_K/(420)\) and write its elements in the basis \(1,\omega\), \(\omega^2+\omega+1=0\). On this group enumerate the four positive kernels \(4\delta,10,2(2+\delta),2(2-\delta)\) and the four negative kernels \(\delta,5\delta,3(2+\delta),3(2-\delta)\). Their signed multiplicities, after cancellation, are as follows.

| Exact additive order | Multiplicity in \({\rm div}(\mathcal U)\) | Number of points |
|---:|---:|---:|
| 2 | 4 | 3 |
| 3 | −3 | 2 |
| 3 | −2 | 6 |
| 4 | 1 | 12 |
| 6 | 1 | 6 |
| 10 | 1 | 72 |
| 12 | 1 | 24 |
| 14 | 1 | 36 |
| 15 | −1 | 48 |
| 21 | −1 | 96 |

Each of its positive and negative parts has degree 162. The root and denominator lists, including multiplicities, are printed in full in the Actions transcript.

## The entire fiber \(\mathcal U=1\)

Putting \(w=1/X\), the reduced ratio has expansion
\[
 \mathcal U(1/w)=1+7150 w+14673825 w^2+O(w^3).
\]
The quadratic coefficient is 1 modulo 11. The two first terms give the nontrivial Hensel root \(w_*\in11\mathbf Z_{11}\), with \(v_{11}(w_*)=1\), as in the fixed-fiber proof. The finite equality polynomial \(N-D\) has degree 26 and is irreducible over \(\mathbf Q\). Exact factorization over \(\mathbf Q\) is recorded in the transcript below.

Consequently the finite values of \(X\) in this fiber form one Galois orbit, with no multiplicities. In fact the **156 points of \(E\)** above them form one Galois orbit over \(\mathbf Q\). Put \(X_*=w_*^{-1}\). The field \(\mathbf Q(X_*)\) embeds into \(\mathbf Q_{11}\). For each point above it, \(x^3=X_*\) and \(y^2=X_*+1\); both right-hand sides have valuation \(-1\). The local ramification index of \(\mathbf Q_{11}(x,y)/\mathbf Q_{11}\) is therefore divisible by both 3 and 2. Its degree is at most six by the two equations, hence exactly six. This proves \([\mathbf Q(x,y):\mathbf Q(X_*)]=6\) and \([\mathbf Q(x,y):\mathbf Q]=156\). None of the finite \(X\)'s is \(0,-1\) since an irreducible degree-26 polynomial has no rational roots. Thus the quotient by \(\mu_6\) is unramified at all those points. The sixth-order point \(O\) accounts for the rest of the degree 162.

At the chosen place above 11 all six points above \(X_*\) reduce to \(O\) and have formal-parameter valuation \(1/6\). The supersingular height-two Newton polygon gives \(1/(120\cdot121^{r-1})\) on points of exact order \(11^r\), and the kernel of reduction has no prime-to-11 torsion. Hence these six points are non-torsion. Galois conjugacy proves the same for all 156 points. In particular \(O\) is the **only torsion point** of the entire equality fiber. The statement concerns the ratio \(\mathcal U\); the difference section \(s_A-s_B=s_B(\mathcal U-1)\) can have additional old zeros where the two sections already vanish.

## The original two marks and torsion specialization

The independent points \((-6,3)\) and \((6,21)\) on \(E_{225}\) have invariant coordinates \(X=-24/25\) and \(24/25\) on \(E\). Their exact values are
\[
 \mathcal U(-24/25)= -\frac{318539213255649115789682524936341521753}
 {4802006259886097440985652676529108811372},
 \qquad
 \mathcal U(24/25)= -\frac{92634952806658585050375866145913849361983331}
 {230125530422548664996305278496364397918803544}.
\]
Both values are nonzero, distinct and different from one. They determine two additional pencils \(s_A-cs_B\) with zeros on the named Mordell–Weil orbits.

For any torsion point \(T\) with \(0\ne\mathcal U(T)\ne\infty\), its value can have a nonzero valuation over **at most one rational prime outside \(2,3,5,7\)**. Indeed at any place above such a rational prime \(\ell\) the fixed rational function has no vertical divisor, by \(\mathcal U(O)=1\) on the smooth good model. If its value has nonzero valuation then \(T\) specializes to the reduction of a zero or pole \(S\) of the original eight-kernel divisor. This \(S\) is supported at the old primes. The difference \(T-S\) is a nonzero torsion point in the kernel of reduction and thus has \(\ell\)-power order. This forces \(\ell\mid {\rm ord}(T)\) and forces every other prime of that order into the old set. A second different prime outside the old set is impossible. In each of the two displayed reduced fractions, both the numerator and the denominator still exceed one in absolute value after removing all old prime factors. They are coprime. Each rational value therefore violates the necessary condition, so **both marked rational fibers consist entirely of non-torsion points**. This argument does not need a transitivity assumption for those two fibers.

Finally only finitely many rational values \(c\) can occur as \(\mathcal U(T)\) at a torsion point \(T\). For a finite such \(c\), the point has degree at most 162 over \(\mathbf Q\), and the canonical height is zero. Northcott finiteness applies to this one fixed elliptic curve. Thus all but finitely many of the distinct rational fibers obtained from the multiples of the original Mordell–Weil points also have no torsion points.

## Computation

The named script constructs the two physical functions in \(\mathbf Q[X]\), counts the independent eight-kernel divisor on all of \(E[420]\), factors the finite equality polynomial exactly, and evaluates both points as rational numbers. The original run used Python 3.12 and SymPy 1.13.3, script commit `93eb35cd6c069390536593e10d74c22dc70c86fa`, SHA-256 `c7519912d253d24dd2738dd868585ea05908ac7428739d49ff0ca79566c52da1`. Workflow commit `ed90cbb781ff76af728fb1f20379ba995ff2e511`, run `48065239214`, job `147473455419`, completed successfully. [Script](../scripts/check_original_equality_fiber.py), [original certificate log](https://github.com/Rogerhu12/math-research-public/actions/runs/48065239214/job/147473455419).

The finite-field witness for irreducibility uses only 7 and 17. The leading coefficient of the primitive integral equality polynomial is a unit at both primes. Both reductions are square-free. The degrees of the irreducible factors modulo 7 are \(4,4,7,11\), so a rational factor of degree at most 13 could only have degree \(4,7,8,11\). Modulo 17 the two degrees are \(9,17\), which allow only 9 in that range. Gauss's lemma therefore rules out every proper rational factor. The ramification calculation also shows that \(\mathbf Q(x,y)\cap K=\mathbf Q\): its completion above the chosen embedding is totally ramified of degree six, whereas \(K_{11}\) is unramified quadratic. Thus the 156 finite zeros also form one orbit over \(K\).

The absolute values remaining after all factors of 2, 3, 5 and 7 have been removed from the reduced numerator and denominator are as follows.

| Original rational mark | Remaining numerator | Remaining denominator |
|---|---:|---:|
| \((-6,3)\) | 45505601893664159398526074990905931679 | 400167188323841453415471056377425734281 |
| \((6,21)\) | 5511688749131825135382630222283206364133 | 9588563767606194374846053270681849913283481 |

The additional check used script commit `e5f15cfd25c7187707c47d19f99bd56c3f7038b7`, blob `ca4eeb000de4c580d56b70127bb30e1547e45449`, SHA-256 `32ac1525153f1acc4094b2ad26943b5d4be13803fc95553b1523383ed824170b`. Actions run `48067500498`, job `147481248762`, completed successfully and reproduced both original rational values. [Finite-field and prime-to-old certificate log](https://github.com/Rogerhu12/math-research-public/actions/runs/48067500498/job/147481248762).
