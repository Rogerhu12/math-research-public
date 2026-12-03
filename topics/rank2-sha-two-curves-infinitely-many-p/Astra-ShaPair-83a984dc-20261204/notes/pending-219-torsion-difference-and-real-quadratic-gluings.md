# The 219-coordinate torsion-difference test on every three-common-branch gluing

Pending independent review. This concerns general quadratic points on the four smooth genus-two curves in the preceding note. Let \(\nu\) denote the nontrivial automorphism of a quadratic field \(L\). If the 219-coordinate \(Q\) of a point has torsion difference \(Q-\nu Q\), the point cannot give a nonzero free mixed symbol by trace.

Indeed \(Q-\nu Q\) is an anti-invariant torsion point, hence corresponds to rational torsion of the quadratic twist of \(E_{219}\) by \(L\). Every such rational twist again has model \(y^2=x^3-e^2x\) after scaling. These curves all have exactly their rational two-torsion. At good rational primes \(\ell\equiv3\bmod4\) the trace is zero by pairing \(x\) and \(-x\). To exclude any odd torsion prime \(r\), use a good \(\ell\equiv1\bmod r,\ell\equiv3\bmod4\); reduction injects the \(r\)-torsion and \(r\nmid\ell+1\). At a good \(\ell\equiv3\bmod8\), the two-part of \(\ell+1\) is four, already accounted for by the full rational two-torsion. Thus \(2Q\in E_{219}(\mathbf Q)\). If \(Q\) is rational, the rational Möbius graph forces the first abscissa rational, so \(\nu P=\pm P\). The plus case would give a rational lift away from the torsion branches, excluded by the preceding note. The minus case has zero free trace when paired with rational \(Q\). We consider nonrational \(Q\) below.

## All quadratic half fields for the 219-curve

Let \(P_1=(-144,1980), P_2=(8833/16,762047/64)\); their signs are immaterial in the following table. The rational rank is exactly two as established in the standing topic; the points are those of this session's R14 and the predecessor's 219 rank certificate. The columns list squareclasses of \(x,\ x-219,\ x+219\) on \(iP_1+jP_2+T\). Here \(T=O\) or its displayed abscissa with ordinate zero. At \(O\) the values are 1 and at \(x=e\) the vanished factor is replaced by \(\prod_{e'\ne e}(e-e')\), \(e'\in\{0,\pm219\}\). These are the ordinary two-descent representatives, with product one in squareclasses.

| i | j | T | x | x−219 | x+219 |
|---|---|---|---|---|---|
| 0 | 0 | O | 1 | 1 | 1 |
| 0 | 0 | 0 | -1 | -219 | 219 |
| 0 | 0 | 219 | 219 | 2 | 438 |
| 0 | 0 | -219 | -219 | -438 | 2 |
| 0 | 1 | O | 73 | 1 | 73 |
| 0 | 1 | 0 | -73 | -219 | 3 |
| 0 | 1 | 219 | 3 | 2 | 6 |
| 0 | 1 | -219 | -3 | -438 | 146 |
| 1 | 0 | O | -1 | -3 | 3 |
| 1 | 0 | 0 | 1 | 73 | 73 |
| 1 | 0 | 219 | -219 | -6 | 146 |
| 1 | 0 | -219 | 219 | 146 | 6 |
| 1 | 1 | O | -73 | -3 | 219 |
| 1 | 1 | 0 | 73 | 73 | 1 |
| 1 | 1 | 219 | -3 | -6 | 2 |
| 1 | 1 | -219 | 3 | 146 | 438 |

The table is reproducible without a search: take the product componentwise modulo squares of the four initial rows \(P_1,P_2,(0,0),(219,0)\), using their displayed abscissae and the two-torsion rule. The triples are pairwise distinct. Since \(\#E_{219}(\mathbf Q)/2=16\), from rank two and the rational two-torsion just proved, the displayed classes exhaust this quotient, independently of any possible odd index of the given point span. The full-rational-two-torsion halving criterion over fields of characteristic zero says a class admits a half over \(L\) precisely if the three representatives are all squares in \(L\). This also follows directly from the tangent-line square root and halving formulas recorded in the predecessor's two-branch verifier. For each nontrivial row admitting a half over a quadratic field the two nontrivial representatives must agree, since the kernel of \(\mathbf Q^\times/\mathbf Q^{\times2}\to L^\times/L^{\times2}\) has just one nonidentity element. The three such rows have nontrivial representative 73. The identity row has only rational halves, as the full two-torsion is rational. This proves that the only quadratic field that could occur for nonrational \(Q\) with torsion difference is \(L=\mathbf Q(\sqrt{73})\).

## The four genus-two curves over that field

The primes 3 and 137 split in \(L\): \(73\equiv1\bmod3\) and quadratic reciprocity uses \(137\equiv64\bmod73\). The prime 2 also splits since \(73\equiv1\bmod8\). The unique prime above 73 has ramification degree two. The ring of integers is a PID. The Minkowski bound for this real quadratic field is \(\sqrt{73}/2<4.28\); the prime ideals over 2 and 3 are principal by the norms \(N((9+\sqrt{73})/2)=2,\ N(17+2\sqrt{73})=-3\) and conjugation. Every ideal class is therefore principal. The unit \(1068+125\sqrt{73}\) has norm \(-1\). Hence a fundamental real unit has norm \(-1\) and every totally positive unit is a square.

Use the preceding proof's polynomial and maps, with the two independent rational two-torsion translations applied also to the quadratic point; they preserve the torsion-difference property. At infinity the leading squareclasses \(\pm146\) are nonsquares over \(L\) (neither 146 nor \(146/73\) is a rational square); the branch points with \(h=0\) have odd 137-adic valuation for \(t^2\). At a finite point choose \(t=m/n_0\) with coprime integers of \(L\) using the PID. The preceding split 3- and 137-adic tests apply separately at both primes over each rational prime. Thus \(411\mid n_0\), \(m\) is a unit at all those primes, and \(A=c\). Write \(n_0=411n\), and use
\[
 D_0=1233n^2,\quad X=146m^2+c411n^2,\quad
 B_0=(D_0-X)/2,\quad C_0=(D_0+X)/2 .
\]
These are integers of \(L\), their product \(XB_0C_0\) is a square in \(L\), and they are all positive at both real embeddings. Indeed \(C_0=73m^2+((3+c)/2)411n^2>0\) and \(B_0=(D_0-X)/2\); opposite signs would give a negative product.

As \(X+B_0=C_0\), a common prime ideal of any two terms divides all three. Outside \(2,3,73,137\) none can do so because \(B_0+C_0=D_0\) and \((m,n)=1\). At the primes over 2 the parity proof applies since they split. At the primes over 3 and 137 the residue of \(X\) is \(146m^2\ne0\). At the prime over 73, normalize its valuation \(v\) so that \(v(73)=2\). When \(v(n)=0\), \(D_0\) is a unit. When \(v(n)\ge2\), \(m\) is a unit and \(X,B_0,C_0\) all have exact valuation two. When \(v(n)=1\), all three terms are divisible by 73. After division by 73, their pairwise sum identities persist and \(D_0/73\) is a unit, so at most one of the three normalized terms is divisible by the prime. Their product is a square in \(L\), since \(73=(\sqrt{73})^2\). Any additional valuation is therefore even. In every case \((X)\) has even valuation everywhere. The PID property makes \(X\) a square times a unit, and total positivity makes that unit itself a square. This contradicts \(X\equiv2m^2\bmod\mathfrak p\) at either split prime over 3. Thus all four smooth curves have no \(L\)-rational point. The conclusion leaves quadratic points with nontorsion differences on both curves open.