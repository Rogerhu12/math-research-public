# R2119 — The full third-division module for cubical pole factors in the five CM comparisons

Complete frozen source: blob `4e7c5f20fbb38f2dd3721cb2d5c35229c517e11c`, 14,266 characters. Root read the entire proof, checked the actual four-line squareclasses and the scalar character separately, and independently reran the four trace computations together with their discriminants. The comparison with R1297 below records exactly which earlier cases were already known.

Let \(E/\mathbf Q\) be non-CM, \(J=j(E)\), \(p>37\) an original exceptional prime and \(P=p^h\) a genuine nonsplit Cartan normalizer depth, \(h\ge1\). Suppose that for one CM elliptic curve \(A/\mathbf Q\) with endomorphism ring \(\mathcal O_k\) the actual hypotheses are
\[
 k=K_p=\mathbf Q(\sqrt{J-1728})=\mathbf Q(\sqrt{-d}),\qquad
 E[2P]\simeq A[2P],\qquad d=11,19,43,67,163.                       \tag{1}
\]
The isomorphisms in this note are linear over the indicated residue rings and equivariant for \(G_{\mathbf Q}\). For every pole put \(n_q=-v_qJ\) and put \(B=\prod_{q\mid\mathrm{den}(J)}q^{n_q/(2p)}\). This integer is defined by (1). Assume \(B\) is a cube. In fact only \(3\mid n_q\) at every pole is needed, since \(2p\mid n_q\) and \((2p,3)=1\).

**Theorem.** The row \(d=11\) is impossible. In each of the other four rows the *same* \(A\) satisfies \(E[3]\simeq A[3]\). Thus if \(2^b\mid n_q\) for every pole, \(b\ge1\), there is a simultaneous isomorphism
\[
                    E[3\cdot2^bP]\simeq A[3\cdot2^bP].             \tag{2}
\]
No size condition beyond \(p>37\) and no congruence condition on \(p\bmod 3\) or \(p\bmod 4\) enters here. At every pole \(q\), splitting in \(k\) implies \(q\equiv1\bmod 3P\), and inertia in \(k\) implies \(q\equiv-1\bmod 3P\). In particular *all* poles split in \(\mathbf Q(\sqrt{3d})\). At a split pole its projective three-Frobenius is the identity. More precisely, write \(m=3\cdot2^bP\) and \(L=m/2\). Then the sign conditions hold modulo \(m\), and at a split pole the ordinary CM Frobenius of the normalized reference satisfies
\[
 \pi=s_q+m\alpha,\quad \alpha\in\mathcal O_k,\quad
 s_q\in\{1,-1\}.
                                                                    \tag{3}
\]
In particular
\[
             q=(s_q+L x)^2+dL^2y^2
             \ \ge\ (d+1)L^2-2L+1,\quad
             x,y\in\mathbf Z,\quad x\equiv y\bmod2,\quad y\ne0.    \tag{4}
\]
Here \(s_q\) is the one unramified Tate twist sign of the normalized \(E\), shared by all the levels. If there are no poles, the five-field dyadic theorem already excludes (1) by its level-sixteen consequence.

[R1297](./R1297-original-all-auxiliary-exponents-and-Heegner-eleven-cube-exclusion.md) already excludes \(d=11\) for \(p\equiv1\bmod3\) in its normalization and obtains the odd auxiliary module comparisons for \(p>5{,}000{,}001\) there. Its split-pole norm argument is used again only after proving the same \(3\)-module without that threshold. [R2004](./R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md) and [R1320](./R1320-original-three-Cartan-quotient-and-entangled-discriminant.md) already identify the mod-three Cartan *quadratic quotient* of a genuine cube. The [five-field dyadic theorem](./R2119-the-original-dyadic-three-line-and-a-complete-single-prime-class-test.md) fixes the normalized curves and lifts the common two-module. This note determines all four three-lines simultaneously, restores the scalar linear character, and gives (2) in the full range of (1).

## 1. Square roots for the four actual lines

Twist \(E,A\) together as in the five-field theorem. The table there has \(\Delta_A=-d^3\), good reduction away from \(d\), and \(t_A=\sqrt[3]{j(A)}=-32,-96,-960,-5280,-640320\) in order. The corresponding \(E\) is good outside \(d\) and the poles (including good reduction at \(2,3,p\)), and multiplicative at each pole, which is coprime to \(6dp\). Its minimal discriminant is
\[
                 \Delta=-d^{3+6r}B^{2p},\qquad r=0\ \hbox{or}\ 1.  \tag{5}
\]
Indeed its minimal valuation at \(d\) is 3 or 9 by the odd positive \(1728\)-contact there and the other good or multiplicative reductions. The sign follows from (1). Therefore \(\lambda=\sqrt[3]{\Delta}\) and \(t=c_4/\lambda=\sqrt[3]{J}\) are rational, with \([\lambda]=[-d]\bmod\mathbf Q^{\times2}\), \(t<12\). Use a rational short model \(y^2=x^3+ax+b_0\); scaling to this model multiplies \(\lambda\) by a rational fourth power. The four distinct roots \(z_i\) of
\[
 X^4+2aX^2+4b_0X-a^2/3
\]
are the \(x\)-coordinates of its four 3-lines. Their sum is zero. The three unordered partitions into two pairs have invariants \((z_i+z_j)^2\), identical for complementary pairs. As in R1320, they are the roots of
\[
             (y+4a/3)^3=-\Delta/27.
\]
Consequently their square roots over \(M=\mathbf Q(\zeta_3)\), up to the common rational factor \(1/6\), are
\[
        \sqrt{u},\quad \sqrt{\beta},\quad\sqrt{\bar\beta},
        \qquad u=\lambda(t-12),\qquad\beta=\lambda(t-12\zeta_3).
                                                                    \tag{6}
\]
These sums determine the entire splitting field \(V_E\) of the 3-lines. Indeed it contains \(M\) since the cubic values are distinct and have splitting field \(M\); with one sign choice for each of three pair sums through \(z_i\), twice \(z_i\) is their sum. Conversely all the square roots in (6) are in \(V_E\). The rational quadratic character of \(\sqrt u\) exchanges the two pairs of the rational partition. Also \([u]=[t^2+12t+144]\), since \(J-1728=(t-12)(t^2+12t+144)\) has class \([-d]\).

At every prime \(q\ge5\) away from \(d\), \(v_q(u)\) is even. A pole has \(v_q(t)=-n_q/3\) even. At a finite \(t\) only \(t\equiv12\bmod q\) requires attention, and then \(t^2+12t+144\equiv432\bmod q\) is a unit, so \(v_q(t-12)=v_q(J-1728)\) is even. At \(d\), \(v_d(J-1728)\) is positive and odd. In the row \(d=11\), cubing permutes \(\mathbf F_{11}\), whence \(t\equiv12\bmod11\) and \(v_{11}(u)\) is even also. Good reduction at 2 implies \(V_E\), hence \(\mathbf Q(\sqrt u)\), is unramified there. Because \(u>0\), its positive squarefree representative is odd and \(1\bmod4\). The odd support can only consist of 3 and \(d\). Thus
\[
 [u]=1\ \ (d=11),\qquad [u]\in\{1,3d\}\ \ (d=19,43,67,163).       \tag{7}
\]

When \(u\) is a rational square, each of the two pairs in the rational partition is invariant as a *set*; the sums have opposite nonzero rational values. Stabilizing a pair of distinct \(\mathbf F_3\)-lines places the full residual representation in the normalizer of a split Cartan. By [Lemos, *Some cases of Serre's uniformity problem*, Theorem 1.4, printed p. 740](https://doi.org/10.1007/s00209-018-2189-8), this is impossible for a non-CM \(E/\mathbf Q\) with the specified \(p>37\). This uses neither individual rational 3-lines nor individual rational points of order three. The CM reference in the \(d=11\) row itself has square \(u_A=(-11)(-32-12)=484\). This proves the exclusion and determines \(u=3d\bmod\mathbf Q^{\times2}\) in the four remaining rows.

## 2. The ramified square classes over the Eisenstein field

In those rows \(d\equiv1\bmod3,\ d\equiv3\bmod4\). In \(M\) the two primes \(\mathfrak d,\bar{\mathfrak d}\) over \(d\) are distinct. Since \([u]=3d\) and \([\lambda]=-d\), \(v_d(t-12)\) is even; because \(v_d(J-1728)>0\) is odd, \(t\not\equiv12\bmod d\) (that congruence would give an odd valuation). Thus \(t/12\) is one of the two nontrivial cube roots of unity in \(\mathbf F_d\). Of \(t-12\zeta_3,t-12\bar\zeta_3\) exactly one has positive valuation at a specified prime over \(d\); that valuation is the odd \(v_d(J-1728)\). Since \(v_d(\lambda)\) is odd, the valuations of \(\beta\) are odd at precisely one of \(\mathfrak d,\bar{\mathfrak d}\).

Write \(\mathfrak t=(1-\zeta_3)\) for the prime of \(M\) over three. The identity \(\operatorname{Norm}(\beta)=\lambda^2(t^2+12t+144)\) gives \(v_{\mathfrak t}(\beta)\equiv v_3(u)=1\bmod2\), because the residue degree is one. Away from \(2,3,d\) the valuations of \(\beta\) are even: at a pole this follows from even \(v_q(t)\), and at a positive \(1728\)-contact only one of the three distinct factors of \(t^3-12^3\) modulo the prime can vanish; its valuation is even. At the dyadic prime \(\beta\) has even valuation because \(V_E/\mathbf Q\) is unramified at 2. Thus the odd ideal support of \(\beta\) is exactly \(\{\mathfrak t,\mathfrak d\}\) up to conjugation.

For \(A\), \(u_A=(-d)(t_A-12)\) has class \(3d\) in all four rows, since \(12-t_A=3s^2\) with \(s=6,18,42,462\) respectively. The same argument, using good reduction at 2 and \([j(A)-1728]=-d\), gives the same ideal squareclasses for \(\beta_A\) after possibly interchanging \(\beta_A,\bar\beta_A\). As \(\mathbf Z[\zeta_3]\) has class number one and units \(\mu_6\), the ratio of the aligned elements is a square times \(1\) or \(-1\). Both square-root fields are unramified over \(M\) at 2. Their compositum cannot contain \(\sqrt{-1}\): \(M_2/\mathbf Q_2\) is unramified quadratic, whereas \(\mathbf Q_2(i)\) is ramified. Therefore the ratio is square. Formula (6) gives
\[
                 V_E=V_A .
\]

The Galois group is \(D_8\) on either set of four lines. For \(E\) this is the cube argument of R1320 §1 (which only needs Lemos at this step). More explicitly the chosen rational partition gives a subgroup of \(D_8\), and (6) gives degree eight: over \(M\), the rational radicand \(3d\) is odd at both \(d\)-primes while \(\beta\) is odd at exactly one, so the two are independent. Their product determines the third radical, as the product of the three pair sums through one root is rational, or directly from \([\beta\bar\beta]=[u]\). The same field calculation applies to \(A\). To recover the marked projective representation, identify the two \(D_8\) partition stabilizers by a labeling. Their determinant characters are both the sign on \(S_4=\mathrm{PGL}_2(\mathbf F_3)\) and both equal to the same mod-three cyclotomic character. Any automorphism of \(D_8=\langle r,f:r^4=f^2=1,\ frf=r^{-1}\rangle\), with \(r\) a four-cycle, takes \(r\) to \(r^{\pm1}\) and \(f\) to \(r^if\). Preserving sign forces \(i\) even. All such automorphisms are inner. This proves conjugacy of the two projective maps inside \(\mathrm{PGL}_2(\mathbf F_3)\), including the line action.

## 3. The scalar character and actual poles

Lifting the projective conjugation to \(\mathrm{GL}_2(\mathbf F_3)\) gives \(\rho_{E,3}=\chi\rho_{A,3}\) in compatible bases, for a genuine rational quadratic character \(\chi\), possibly trivial. Outside \(3,d\) it is unramified. This follows at good primes by good reduction, and at multiplicative poles by \(3\mid n_q\): over the unramified Tate twist a cube root of the local Tate parameter is obtained in an unramified extension when its valuation is divisible by three and \(q\ne3\). Thus both residual modules are unramified there. In particular \(\chi\) is unramified at 2. Quadratic field discriminants now leave just \(1,\chi_{-3},\chi_{-d},\chi_{3d}\).

For each \(d\) take \(s=(d+1)/4\); these are respectively \(5,11,17,41\), all primes \(2\bmod3\) split in \(k\) (the element \((1+\sqrt{-d})/2\) has norm \(s\)). Therefore \(s\ne p\). The primes are strictly below \(2p-1\), hence good for \(E\) and \(A\). On the displayed normalized model of \(A\), the exact traces \(a_s(A)\) are all \(-1\). The original mod-\(p\) isomorphism and \(4\sqrt{41}<37<p\) force the equality of the integer traces of \(E,A\). In particular \(\chi(s)=1\) modulo three. This rules out \(\chi_{-3},\chi_{3d}\) since \(\chi_k(s)=1\) and \(s\equiv2\bmod3\). The remaining \(\chi_k\) is a self-twist of \(A[3]\). Indeed \(3\) is inert in \(k\), so multiplications by \(\mathbf F_9\) commute with \(G_k\) on \(A[3]\); any element of \(G_{\mathbf Q}\setminus G_k\) acts on these multiplications by the nontrivial field involution. Conjugating by multiplication by a nonzero trace-zero element gives exactly the twist by \(\chi_k\). This proves the linear isomorphism for the normalized pair; undoing their common twist gives it for the given pair. Combining the already identified original \(P\) and dyadic levels by CRT proves (2).

Here is a complete small integer certificate for the four traces. The coefficients are those of the fixed normalized models \(y^2+y=x^3+a_4x+a_6\).

```javascript
const rows = [
  [19, -38, 90], [43, -860, 9707],
  [67, -7370, 243528], [163, -2174420, 1234136692]
];
for (const [d, a4, a6] of rows) {
  const q = (d + 1) / 4;
  let points = 1;
  for (let x = 0; x < q; x++) {
    for (let y = 0; y < q; y++) {
      if ((y * y + y - x * x * x - a4 * x - a6) % q === 0) points++;
    }
  }
  if (q + 1 - points !== -1) throw Error("wrong trace for " + d);
}
```

For (3), apply the same normalization and fix a true pole \(q\), the order of which is divisible by \(m\). The unramified Tate twist gives a single rank-one quotient \(E[m]\twoheadrightarrow\mathbf Z/m\) on which Frobenius acts by \(s_q\). The trace is \(s_q(1+q)\). At an inert \(q\), the fixed CM curve has trace zero, giving \(m\mid q+1\). At a split \(q\), Frobenius acts on \(A[m]\) by multiplication by \(\pi\in\mathcal O_k\) with norm \(q\). For each \(\ell^e\parallel m\) the relevant primes \(\ell=2,3,p\) are inert in \(k\). Thus the module is free of rank one over the unramified quadratic ring \(\mathcal O_k/\ell^e\). Transport the surjective Tate functional to this ring. It annihilates \((\pi-s_q)(\mathcal O_k/\ell^e)\). If \(\pi-s_q\) has valuation \(c<e\), this ideal is the entire \(\ell^c(\mathcal O_k/\ell^e)\); its image under a surjective \(\mathbf Z/\ell^e\)-linear functional is \(\ell^c\mathbf Z/\ell^e\ne0\). This proves \(\pi\equiv s_q\bmod\ell^e\), hence (3) including the full two-part. Reducing the norm gives \(q\equiv1\bmod m\). Moreover the determinant and Cartan character give \(q\equiv1\bmod3\) in the split case and \(q\equiv-1\bmod3\) in the inert case, so the product character of \(k\) and \(M\) is trivial on every pole. This is the assertion about \(\mathbf Q(\sqrt{3d})\).

Finally write \(\alpha=(x+y\sqrt{-d})/2\), where \(x,y\in\mathbf Z\) have the same parity. The imaginary part cannot vanish since an integral rational \(\pi\) would have square norm \(q\). If \(y\) is odd then \(x\) is odd, \(|s_q+Lx|\ge L-1\), and if \(y\) is nonzero and even the second norm term alone is at least \(4dL^2\). These are the claimed lower bounds for the same prime \(q\), with no restrictions on the number of poles or the size of their orders. The proof establishes no contradiction for every configuration in the remaining four fields.


## Independent arithmetic and representation checks

The normalized equations in the certificate have invariants
\[
 b_4=2a_4,\qquad b_6=1+4a_6,\qquad
 \Delta=-8b_4^3-27b_6^2,\qquad c_4=-24b_4.
\]
Direct integer arithmetic gives the following values.

| \(d\) | \(q=(d+1)/4\) | \(\#A(\mathbf F_q)\) | \(a_q(A)\) | \(\Delta_A\) | \(\sqrt[3]{j(A)}\) |
|---:|---:|---:|---:|---:|---:|
| 19 | 5 | 7 | \(-1\) | \(-6859\) | \(-96\) |
| 43 | 11 | 13 | \(-1\) | \(-79507\) | \(-960\) |
| 67 | 17 | 19 | \(-1\) | \(-300763\) | \(-5280\) |
| 163 | 41 | 43 | \(-1\) | \(-4330747\) | \(-640320\) |

The discriminant computations used exact integers, including the largest row. These four fixed reference traces distinguish the two remaining quadratic characters; they are not a scan of possible original exceptional primes.

The projective comparison first aligns the radicands over \(M\). It then uses the shared sign character to eliminate the outer automorphisms of the four-line dihedral action. Equality of the splitting fields alone would not justify equality of the marked projective representations. The subsequent scalar character is eliminated by the same actual mod-\(p\) comparison at the displayed good primes, together with the CM quadratic self-twist. Thus the resulting module at three belongs to the same normalized pair that supplies \(2^bP\).

At a split pole the proof uses a surjective Tate quotient over each full ring \(\mathbf Z/\ell^e\), rather than only an eigenvalue over its residue field. This is what forces the whole congruence \(\pi\equiv s_q\bmod 3\cdot2^bP\) and preserves the common sign in the norm bound. The \(d=11\) exclusion applies to the additional congruence and normalization branches beyond R1297. The proof leaves the four other fields and noncubical pole factors available for further work.
