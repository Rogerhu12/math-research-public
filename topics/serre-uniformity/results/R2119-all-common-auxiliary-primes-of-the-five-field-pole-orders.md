# All common auxiliary prime divisors of the pole orders in the five simultaneous CM comparisons

Let \(E/\mathbf Q\) be non-CM with \(J=j(E)\). Fix an actual exceptional \(p>37\), its genuine nonsplit normalizer level \(P=p^h,\ h\ge1\), and assume the actual simultaneous comparison
\[
 K_p=\mathbf Q(\sqrt{J-1728})=k=\mathbf Q(\sqrt{-d}),\qquad
 E[2P]\simeq A[2P],\qquad d\in\{11,19,43,67,163\},
\]
where \(A/\mathbf Q\) has CM by \(\mathcal O_k\). All isomorphisms are linear and Galois-equivariant. There is at least one pole by the [five-field dyadic result](./R2118-dyadic-lifts-and-odd-class-numbers-for-the-five-CM-fields.md). Write \(n_q=-v_qJ\) at every pole, \(B=\prod_{q\mid\operatorname{den}(J)}q^{n_q/(2p)}\), and \(g=\gcd_{q\mid B}v_q(B)\).

**Theorem.** Every prime \(r\mid g\) is inert in \(k\), and the same \(A\) satisfies \(E[r]\simeq A[r]\). In particular \(d\nmid g\). This holds for every \(p>37\) in the hypotheses, including \(p\equiv2\bmod3\), and for every \(g\), with no upper or lower size assumption on its prime factors. For example \(B\) cannot be a fifth power for \(d=11,19\). In the five rows respectively it cannot be a third, fifth, eleventh, seventeenth, or forty-first power, because \((d+1)/4\) splits in \(k\).

If \(2^b\mid n_q\) at every pole, \(b\ge1\), put
\[
 \mathcal M=2^bP\prod_{\substack{r\mid g,\ r\ {\rm prime}\\r\nmid 2p}}r,
 \qquad L=\mathcal M/2.
\]
Then \(E[\mathcal M]\simeq A[\mathcal M]\). All true poles are prime to \(\mathcal M\). For every pole \(q\) inert in \(k\) one has \(q\equiv-1\bmod\mathcal M\). For every split pole \(q\) one has \(q\equiv1\bmod\mathcal M\), and, for the common normalization described below,
\[
 q=(s_q+Lx)^2+dL^2y^2\ \ge (d+1)L^2-2L+1,\qquad
 x\equiv y\bmod2,\quad y\ne0,
\]
where \(s_q\) is the actual unramified multiplicative twist sign.

[R1297](./R1297-original-all-auxiliary-exponents-and-Heegner-eleven-cube-exclusion.md) establishes the auxiliary-prime statement when \(p\equiv1\bmod3,\ p>5{,}000{,}001\), together with an all-\(p\) eleven-field cubic exclusion on its \(p\equiv1\bmod3\) line. Here the local comparison uses the two inverse inertia eigencharacters of exact order four at \(d\). Their type permits a comparison at *every cusp* of \(X(d)\) in the fixed range \(1\le n\le\lfloor d/6\rfloor\le27\). The residue characteristic \(r=d\) instead has prime-to-\(d\) conductor one and is disposed of by an independent computation on level one. The earlier level lowering and final CM norm calculation remain the same inputs. The cubical case also admits a separate elementary proof by the marked three-line quartic over the Eisenstein field.

## 1. Reduction, conductor and the short Fourier comparison

Apply the same quadratic twist to both curves as in the five-field theorem. The normalized \(A\) has discriminant \(-d^3\) and is good away from \(d\). The normalized \(E\) is good away from \(d\) and its genuine primes of multiplicative reduction \(q\mid B\). Its discriminant is \(-d^{3+6e}B^{2p}\) for \(e=0\) or \(1\); both curves have tame cyclic inertia of order four at \(d\) and conductor exponent two there. Thus \(N_E=d^2\operatorname{rad}(B)\). The original \(p\) is inert in \(k\), good for both, and distinct from \(d\). At the end one reverses this single common twist.

The primes \(2,p\) are already handled by hypothesis. Fix an odd \(r\mid g,\ r\ne p\). The two-dimensional \(E[r]\) is absolutely irreducible. A rational invariant line gives a rational cyclic isogeny, which [Lemos, Theorem 1.3](https://doi.org/10.1007/s00209-018-2189-8) excludes for this \(E,p\). If a two-dimensional irreducible representation over \(\mathbf F_r\) were reducible over its algebraic closure, its image would be contained in a nonsplit Cartan. Complex conjugation has distinct rational eigenvalues \(1,-1\), which cannot occur there.

Assume first \(r\ne d\). Apply weight-two, trivial-character level lowering as in R1297. Each \(q\parallel N_E,\ q\mid B\), has \(r\mid v_q(\Delta_{\min})\). When \(q=r\), the Tate parameter, after the unramified splitting twist, has \(r\)-divisible valuation and its class mod \(r\)th powers has a unit representative, the finite-flat condition. Thus \(E[r]\), after extending coefficients, arises from a normalized weight-two newform \(f\) of trivial character and level dividing \(d^2\). See Bennett–Mihăilescu–Siksek, [*The generalized Fermat equation*, Theorem 8 and (25), p. 20](https://personal.math.ubc.ca/~bennett/BeMuSi-Springer-2016.pdf#page=20). Let \(a\) denote the normalized form of \(A\) and choose a coefficient prime \(\lambda\mid r\) of \(f\), extended to any common coefficient field needed below.

Set \(H=\lfloor d/6\rfloor\), respectively \(1,3,7,11,27\). For every rational prime \(v\le H\) the two elliptic curves are good: \(v<d,p,2p-1\), while each pole is at least \(2p-1\). The given mod-\(p\) comparison and \(4\sqrt{27}<37\) make their traces equal as integers. For \(v\ne r\), the residual representation gives \(a_v(f)\equiv a_v(a)\bmod\lambda\). At \(v=r\le H\) the same statement follows from the Deligne–Fontaine local description of a weight-two form of level prime to \(r\), including \(r=3\). In the nonordinary case its local mod-\(r\) representation is irreducible and the residual Hecke eigenvalue is zero. In the ordinary case its semisimplification has a unique unramified character, on whose arithmetic Frobenius the value is the reduction of \(a_r\); the other character has cyclotomic inertia, nontrivial because \(r\ge3\). Thus the same local residual representation of \(f\) and the weight-two form of \(E\) determines the same \(a_r\bmod\lambda\), which equals the reduction of \(a_r(A)\) by the preceding true-trace comparison. See Edixhoven, [*The weight in Serre's conjectures on modular forms*, Theorems 2.5–2.6](https://doi.org/10.1007/BF01232041), and the weight-range statements of [Deligne–Fontaine reproduced as Theorems 2.3–2.4](https://citeseerx.ist.psu.edu/document?doi=f99df9c7696ee800464fe5f6b8e3d904c02d2b6a&repid=rep1&type=pdf#page=4). The standard Hecke recurrence at prime powers and multiplicativity give
\[
                      a_n(f)\equiv a_n(a)\pmod\lambda
                         \quad(1\le n\le H).                       \tag{1}
\]

## 2. Matching the full cusp expansions in characteristic different from \(d\)

We give the details allowing the number of cusps to be used in (1). At \(d\), inertia on \(E[r]\) has two distinct inverse characters of order four. In the integral action on a Tate module away from \(d\), a generator has square \(-I\); since \(r\) is odd these eigencharacters survive with their exact order. They are exchanged by arithmetic Frobenius as \(d\equiv3\bmod4\). The same unordered pair occurs on \(A[r]\): tame inertia is procyclic and its quotient of order four has exactly those two faithful characters. The \(r\)-adic lift of \(f\) has no inertia invariants (an integral primitive invariant would survive reduction). Its conductor exponent, at most two, is therefore exactly two with zero Swan conductor. Nonzero Weil–Deligne monodromy would have an inertia-scalar semisimplification: the finite inertia action commutes with a nonzero rank-one nilpotent and is semisimple, hence scalar. This contradicts the two distinct reduced characters. The resulting finite tame inertia characters are conjugate by Frobenius, since their reductions are exchanged; write them \(\eta_f,\eta_f^d\), and use the same notation for \(a\). On inertia their product is one. Therefore \(\eta_f^d=\eta_f^{-1}\), and their orders divide \(d+1\). The actual characteristic-zero characters may have extra \(r\)-power order; only their reductions are being identified.

With the same local reciprocity convention these tame types correspond to characters \(\theta_f,\theta_a\) of \(\mathbf F_{d^2}^{\times}/\mathbf F_d^\times\), uniquely up to \(d\)-power conjugation. They may be chosen so \(\theta_f\equiv\theta_a\bmod\lambda\). The finite \(\mathrm{GL}_2(\mathbf F_d)\) representation of type \(f\) is the cuspidal representation \(V_{\theta_f}\), and similarly for \(a\). The local-global comparison for \(r\ne d\) is Carayol's theorem, stated in [Loeffler–Weinstein, §1, pp. 1–2](https://math.stanford.edu/~conrad/JLseminar/refs/LW.pdf#page=2). The tame inertial local Langlands description in [Caraiani–Emerton–Gee–Savitt, §1.4 (author version), Inertial local Langlands](https://www.ma.imperial.ac.uk/~tsg/Index_files/cegsC.pdf#page=6) identifies the restriction to units under reciprocity with the character of the displayed finite cuspidal type. In particular no unramified choice in the Weil representation can change this finite character. Concretely the type is inflated to \(\mathrm{GL}_2(\mathbf Z_d)\), hence consists of vectors fixed by the principal level-\(d\) subgroup. Its split diagonal invariant line, after the change of variable \(z\mapsto z/d\), gives the newvector of level \(d^2\). This follows also from the one-dimensional split torus invariants in the finite type, the unique newvector line at the exact conductor \(d^2\), and the conjugation of the split diagonal subgroup into the level-\(d^2\) subgroup. Consequently the global orbit at principal level \(d\) is the stated type, as in [Mercuri–Schoof, §§4–6 and Proposition 5.2](https://reneschoof.github.io/mcom3503.pdf).

Here is the integral comparison for arbitrary translates, including when \(r\mid d^2-1\). In the Mercuri–Schoof model, \(V_\theta\) is the space of functions on \(\mathbf F_d\) modulo constants, with symbols \(e_u\) of indicator functions and relation \(\sum_u e_u=0\). The upper triangular group acts by affine permutations on this quotient. For the Weyl element \(w\) the action is
\[
 w=-d^{-1}\sum_{y\in\mathbf F_{d^2}^{\times}}\theta(y)
       \begin{pmatrix}N(y)&\operatorname{Tr}(y)\\0&1\end{pmatrix}.
\]
Thus all Bruhat translates of \(e_0\) are finite linear combinations of the \(e_u\), with integral coefficients at \(r\) that reduce identically for the two choices of \(\theta\). One can use the displayed expression and the same Bruhat word for both forms, without choosing a semisimple lattice mod \(r\). The vector \(e_0\) spans split diagonal invariants. Normalize its image to the actual form \(g_f(z)=f(z/d)\) in classical coordinates; this absorbs the constant normalization of the weight-two slash operator. The image of each unipotent translate \(e_u\) then has \(q_d=e^{2\pi iz/d}\)-expansion \(\sum_{n\ge1}a_n(f)\zeta_d^{-un}q_d^n\) in the convention of Mercuri–Schoof §6. The same normalization applies to \(a\). Formula (1) and the integral Bruhat formula show that for each \(\gamma\in\mathrm{SL}_2(\mathbf F_d)\) the first \(H\) coefficients of the classical \(\gamma\)-translates of \(g_f,g_a\) agree mod \(\lambda\); all their coefficients are integral there. This argument also gives the result if the two choices of \(\theta\) initially differ by the field involution, which preserves norm and trace in the Weyl formula.

On the component of \(X(d)\) over the chosen \(\zeta_d\), consider the differential of \(g_f-g_a\) with scalar normalization given by its \(q_d\)-expansion times \(dq_d/q_d\). Since \(r\ne d\), the compactified full-level curve has smooth proper geometrically connected good reduction over the coefficient valuation ring, with disjoint cusps and uniformizers \(q_d\) up to units. Good reduction and the \(q\)-expansion principle make the differential integral. Explicitly its horizontal polar divisor is empty and its only possible remaining pole divisor is vertical; on the smooth connected special fiber it is excluded by the integral cusp expansion. Every geometric cusp is an \(\mathrm{SL}_2(\mathbf F_d)\) translate of infinity. The reduced differential has order at least \(H\) there, by the vanishing of the coefficients through \(q_d^H\) *before* multiplying by \(dq_d/q_d\). There are \(c=(d^2-1)/2\) cusps of width \(d\), the projective principal group has index \(cd\) and no elliptic stabilizers. Thus
\[
              2g(X(d))-2=cd/6-c=c(d/6-1)<cH .
\]
It follows that the differential is identically zero modulo \(\lambda\), so all coefficients of \(f\) and \(a\) agree mod \(\lambda\). Chebotarev and the common determinant identify the degree-two characteristic polynomials of the residual Galois actions. Brauer–Nesbitt gives equality of semisimplifications, hence an actual isomorphism \(E[r]\simeq A[r]\) by the absolute irreducibility of \(E[r]\). It descends to \(\mathbf F_r\) since the linear intertwiner equations have a one-dimensional solution space after scalar extension and every nonzero solution is invertible. This concludes the case \(r\ne d\).

## 3. The auxiliary characteristic equal to the bad prime

Suppose now that \(d\mid g\). The absolutely irreducible odd \(E[d]\) is unramified at every finite place different from \(d\). Indeed it is unramified at all good places away from \(d\); at a genuine pole its Tate parameter has \(d\)-divisible valuation and is a \(d\)th power over the maximal unramified extension, as the pole is prime to \(d\). Its prime-to-\(d\) Serre conductor is consequently one. The proven level and weight part of Serre modularity gives a level-one mod-\(d\) Hecke eigenpacket, and the Ash–Stevens weight-bound theorem for twists of eigensystems supplies a cyclotomic twist \(E[d]\otimes\omega^j\) appearing in weight \(k\le d+1\) at the same level. Here \(\omega\) is the mod-\(d\) cyclotomic character. The twists are of the away-from-\(d\) Hecke eigensystem. See [Khare–Wintenberger, *Serre's modularity conjecture (I)*](https://www.math.ucla.edu/~shekhar/papers/results.pdf#page=2), and Citro–Ghitza, [*Computing level one Hecke eigensystems (mod p)*, §§2.1, 2.5, the weight-bound theorem on p. 250](https://arxiv.org/abs/1102.3321). The latter paper, p. 247 n. 1, explains the equality of the reduced classical and Katz spaces at level one for \(d\ge5\). The form is cuspidal because a nonzero constant term of a simultaneous Hecke eigenform would give every eigenvalue \(1+v^{k-1}\) at \(v\ne d\), implying a reducible representation. Level one has no odd-weight forms in these odd characteristics, and weight zero is excluded by irreducibility. We must therefore test the classical cusp spaces reduced modulo \(d\) for even \(2\le k\le d+1\).

Equality of determinants gives \(2j\equiv k-2\bmod d-1\). At \(v=2,3,5\), all strictly below \(d,p,2p-1\), the actual integer traces satisfy \(a_v(E)=a_v(A)\) by the mod-\(p\) isomorphism and Hasse. The two possible \(j\bmod d-1\) differ by \((d-1)/2\); the corresponding factor at \(v\) is \((v/d)=\chi_k(v)\), and \(a_v(A)=0\) when this is \(-1\). Accordingly the necessary eigenvalues at these three primes are unambiguous:
\[
                 T_v=v^{(k-2)/2}a_v(A)\pmod d,\qquad v=2,3,5.      \tag{2}
\]
None of the spaces has a nonzero common eigenvector with the three indicated eigenvalues. The surviving weights after the first one or two operators, and the input traces on the normalized models, are shown below; empty entries are written \(\varnothing\).

| \(d\) | \((a_2(A),a_3(A),a_5(A))\) | after \(T_2\) | after \(T_2,T_3\) | after all three |
|---|---|---|---|---|
| 11 | \((0,-1,-3)\) | \(\varnothing\) | \(\varnothing\) | \(\varnothing\) |
| 19 | \((0,0,-1)\) | \(20\) | \(\varnothing\) | \(\varnothing\) |
| 43 | \((0,0,0)\) | \(\varnothing\) | \(\varnothing\) | \(\varnothing\) |
| 67 | \((0,0,0)\) | \(\varnothing\) | \(\varnothing\) | \(\varnothing\) |
| 163 | \((0,0,0)\) | \(80,164\) | \(164\) | \(\varnothing\) |

Here is a complete JavaScript certificate. In weight \(k\) the integral cusp basis used is \(\Delta^i E_4^a E_6^b\), where \(i\ge1,\ b\in\{0,1\},\ 12i+4a+6b=k,\ a\ge0\). These forms of distinct leading exponent \(i\) form a basis over \(\mathbf Z[1/6]\), directly from \(E_6^2=E_4^3-1728\Delta\) and the level-one polynomial ring. In the code, a column is one basis element. The rows impose the vanishing of the indicated coefficients of \((T_v-v^{(k-2)/2}a_v(A))f\). Full column rank of the stacked rows excludes a solution also over the algebraic closure, without diagonalizing operators or assuming that their algebra is semisimple.

```javascript
const models = [
  [11, -1, -7, 10], [19, 0, -38, 90], [43, 0, -860, 9707],
  [67, 0, -7370, 243528], [163, 0, -2174420, 1234136692]
];
const expected = [
  [[], [], []], [[20], [], []], [[], [], []],
  [[], [], []], [[80, 164], [164], []]
];

function runRow(d, a2, a4, a6) {
  const mod = t => ((t % d) + d) % d;
  function power(x, n) {
    let result = 1;
    while (n > 0) {
      if (n % 2 === 1) result = mod(result * x);
      x = mod(x * x);
      n = Math.floor(n / 2);
    }
    return result;
  }
  const primes = [2, 3, 5];
  function trace(q) {
    let points = 1;
    for (let x = 0; x < q; x++) {
      for (let y = 0; y < q; y++) {
        if ((y*y+y-x*x*x-a2*x*x-a4*x-a6) % q === 0) points++;
      }
    }
    return q + 1 - points;
  }
  const traces = primes.map(trace);
  const last = 5 * Math.floor((d + 1) / 12);
  const one = Array(last + 1).fill(0);
  one[0] = 1;
  function multiply(f, h) {
    const out = Array(last + 1).fill(0);
    for (let i = 0; i <= last; i++) {
      if (f[i] === 0) continue;
      for (let j = 0; i + j <= last; j++) {
        out[i+j] = mod(out[i+j] + f[i] * h[j]);
      }
    }
    return out;
  }
  const E4 = one.slice(), E6 = one.slice();
  for (let s = 1; s <= last; s++) {
    for (let n = s; n <= last; n += s) {
      E4[n] = mod(E4[n] + 240 * power(s, 3));
      E6[n] = mod(E6[n] - 504 * power(s, 5));
    }
  }
  const cubed = multiply(multiply(E4, E4), E4);
  const squared = multiply(E6, E6);
  const inverse1728 = power(mod(1728), d-2);
  const Delta = cubed.map((v, i) => mod((v - squared[i]) * inverse1728));
  function powers(g, upto) {
    const result = [one];
    for (let i = 1; i <= upto; i++) result.push(multiply(result[i-1], g));
    return result;
  }
  const deltaPowers = powers(Delta, Math.floor((d+1)/12));
  const e4Powers = powers(E4, Math.floor((d+1)/4));
  function rank(rows, width) {
    const matrix = rows.map(row => row.slice());
    let used = 0;
    for (let col = 0; col < width; col++) {
      let pivot = used;
      while (pivot < matrix.length && !matrix[pivot][col]) pivot++;
      if (pivot === matrix.length) continue;
      [matrix[pivot], matrix[used]] = [matrix[used], matrix[pivot]];
      const inv = power(matrix[used][col], d-2);
      for (let i = used+1; i < matrix.length; i++) {
        const ratio = mod(matrix[i][col] * inv);
        for (let j = col; j < width; j++) {
          matrix[i][j] = mod(matrix[i][j] - ratio * matrix[used][j]);
        }
      }
      used++;
    }
    return used;
  }
  const survivors = [[], [], []];
  for (let k = 2; k <= d+1; k += 2) {
    const basis = [], leading = [];
    for (let i = 1; 12*i <= k; i++) {
      const rest = k-12*i, b = rest % 4 === 2 ? 1 : 0;
      const a = (rest-6*b)/4;
      if (a < 0) continue;
      let form = multiply(deltaPowers[i], e4Powers[a]);
      if (b) form = multiply(form, E6);
      basis.push(form);
      leading.push(i);
    }
    if (basis.length === 0) continue;
    const rows = [];
    for (let step = 0; step < primes.length; step++) {
      const q = primes[step], target = mod(power(q, (k-2)/2)*traces[step]);
      for (const n of leading) {
        rows.push(basis.map(f => {
          const correction = n % q === 0 ? power(q, k-1)*f[n/q] : 0;
          return mod(f[q*n] + correction - target*f[n]);
        }));
      }
      if (rank(rows, basis.length) === basis.length) break;
      survivors[step].push(k);
    }
  }
  return survivors;
}
for (let i = 0; i < models.length; i++) {
  const actual = runRow(...models[i]);
  if (JSON.stringify(actual) !== JSON.stringify(expected[i])) {
    throw Error("kernel mismatch at " + models[i][0]);
  }
}
```

## 4. Inertness and simultaneous signs

This computation excludes \(r=d\). For \(r\ne d,\ r\mid g\), the module isomorphism of §2 shows that \(r\) cannot split in \(k\). Indeed if it split, the two distinct CM eigenlines of \(A[r]\), both defined as lines over \(\mathbf F_r\), would form a \(G_{\mathbf Q}\)-stable pair. The normalizer of a split Cartan is incompatible with the original non-CM exceptional \(p>37\) by Lemos, Theorem 1.4. This allows all \(r\) that divide \(g\) to vary simultaneously. The original \(2,p\) are already inert. The example of \(r=(d+1)/4\) follows from its norm representation \((1+\sqrt{-d})/2\); for \(d=11,19\), \(-d=4,1\bmod5\) respectively, so 5 splits in both.

Combining (2) of the five-field dyadic theorem at its actual \(2^bP\) level and the distinct residual comparisons of §2 gives the stated isomorphism at \(\mathcal M\). No higher power of an auxiliary odd \(r\ne p\) is asserted here. No true pole can equal a newly added \(r\). The reference is good there and \(r\) is inert, hence \(A\) is supersingular there. Its residual inertia over \(\mathbf Q_r\) has the two conjugate level-two fundamental characters, whereas a multiplicative elliptic curve has a rational residual line and the inertia semisimplification \(1\oplus\omega\). This excludes equality; \(2,3,p\) have already been excluded as poles. This argument is only needed for the new primes \(r\ge5\).

At a pole \(q\), a Frobenius lift acts on the Tate quotient of \(E[\mathcal M]\) by the single sign \(s_q\), with total trace \(s_q(1+q)\). At a \(k\)-inert \(q\), \(a_q(A)=0\) makes \(q=-1\bmod\mathcal M\). At a split \(q\), let \(\pi\in\mathcal O_k\) be its ordinary CM Frobenius. For \(\ell^e\parallel\mathcal M\) the \(\ell\)-primary comparison gives a surjective \(\mathbf Z/\ell^e\)-linear functional on the free rank-one \(\mathcal O_k/\ell^e\)-module \(A[\ell^e]\) killing \((\pi-s_q)A[\ell^e]\). Since \(\ell\) is inert, if \(v_\ell(\pi-s_q)=c<e\) that image is the whole \(\ell^c A[\ell^e]\) and its functional image is nonzero. Thus \(\pi=s_q\bmod\mathcal M\mathcal O_k\). Write \(\pi=s_q+\mathcal M(x+y\sqrt{-d})/2\). Integrality gives \(x\equiv y\bmod2\), and \(y\ne0\) since the prime norm is not a square. Taking norms gives \(q\equiv1\bmod\mathcal M\) and the displayed equality. If \(y\) is odd, so is \(x\), giving \(|s_q+Lx|\ge L-1\). For even nonzero \(y\), the term \(dL^2 y^2\) suffices. All conclusions concern the given \(B\) and the same identified \(A\); when \(g=1\) the auxiliary comparison gives no extra modulus.


## 5. Independent coefficient certificate and precise scope

The root review recomputed the complete table in §3 using the independent product
\[
                 \Delta=q\prod_{n\ge1}(1-q^n)^{24}
\]
rather than the identity used in that section's certificate. It imposed every coefficient through \(\lfloor k/12\rfloor\), with a separate reduced-row elimination implementation. The following complete code returns the input traces, the largest coefficient needed, the number of nonzero cusp spaces tested, and the three lists of surviving weights. Its output is respectively
\[
([],[],[]),\quad([20],[],[]),\quad([],[],[]),\quad([],[],[]),
\quad([80,164],[164],[]).
\]
All arithmetic is in the indicated prime field; the largest products are far below the exact-integer range of JavaScript numbers. The finite computation treats only the five stated level-one spaces in the auxiliary characteristic \(d\). The original exceptional \(p\) is not bounded or enumerated.

```javascript
(() => {
const models=[[11,-1,-7,10],[19,0,-38,90],[43,0,-860,9707],[67,0,-7370,243528],[163,0,-2174420,1234136692]];
return models.map(([d,a2,a4,a6])=>{
 const mod=x=>(x%d+d)%d;
 const pow=(a,e)=>{let t=1; for(;e;e=Math.floor(e/2),a=mod(a*a))if(e%2)t=mod(t*a);return t;};
 const N=5*Math.floor((d+1)/12),one=Array(N+1).fill(0);one[0]=1;
 const mul=(a,b)=>{const c=Array(N+1).fill(0);for(let i=0;i<=N;i++)for(let j=0;j+i<=N;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);return c;};
 const E4=one.slice(),E6=one.slice();
 for(let n=1;n<=N;n++)for(let j=n;j<=N;j+=n){E4[j]=mod(E4[j]+240*pow(n,3));E6[j]=mod(E6[j]-504*pow(n,5));}
 const eta=one.slice();
 for(let n=1;n<=N;n++)for(let rep=0;rep<24;rep++)for(let j=N;j>=n;j--)eta[j]=mod(eta[j]-eta[j-n]);
 const Delta=[0,...eta.slice(0,N)],dp=[one],ep=[one];
 for(let i=1;i<=Math.floor((d+1)/12);i++)dp.push(mul(dp[i-1],Delta));
 for(let i=1;i<=Math.floor((d+1)/4);i++)ep.push(mul(ep[i-1],E4));
 const qs=[2,3,5],traces=qs.map(q=>{let points=1;for(let x=0;x<q;x++)for(let y=0;y<q;y++)if((y*y+y-x*x*x-a2*x*x-a4*x-a6)%q===0)points++;return q+1-points;});
 function rank(rows,w){const m=rows.map(x=>x.slice());let rank=0;for(let j=0;j<w;j++){const at=m.findIndex((row,i)=>i>=rank&&row[j]);if(at<0)continue;[m[at],m[rank]]=[m[rank],m[at]];const iv=pow(m[rank][j],d-2);m[rank]=m[rank].map(x=>mod(x*iv));for(let i=0;i<m.length;i++)if(i!==rank){const a=m[i][j];for(let k=j;k<w;k++)m[i][k]=mod(m[i][k]-a*m[rank][k]);}rank++;}return rank;}
 const survive=[[],[],[]];let weights=0;
 for(let k=2;k<=d+1;k+=2){const basis=[];for(let i=1;12*i<=k;i++)for(let b=0;b<=1;b++){const rem=k-12*i-6*b;if(rem>=0&&rem%4===0)basis.push(mul(mul(dp[i],ep[rem/4]),b?E6:one));}if(!basis.length)continue;weights++;const rows=[];for(let s=0;s<3;s++){const q=qs[s],target=mod(pow(q,(k-2)/2)*traces[s]);for(let n=1;n<=Math.floor(k/12);n++)rows.push(basis.map(f=>mod(f[q*n]+(n%q===0?pow(q,k-1)*f[n/q]:0)-target*f[n])));if(rank(rows,basis.length)<basis.length)survive[s].push(k);}}
 return {d,traces,N,weights,survive};
});
})()
```

For the nonordinary weight-two local assertion in §1, an additional directly checked primary reference is [Berger, *La correspondance de Langlands locale p-adique pour GL2(Qp)*, §5.2, Theorem 5.2.1(1)](https://perso.ens-lyon.fr/laurent.berger/articles/article17.pdf#page=19). It includes \(2\le k\le r+1\), hence \(k=2,r=3\); the induced niveau-two representation has distinct inertia eigencharacters exchanged by Frobenius. In the ordinary case the unramified character is uniquely specified by the nontrivial cyclotomic character on the other constituent. These assertions use level prime to the auxiliary characteristic, already checked for \(r\ne d\).

The new quantifier in this result is every prime factor of the actual common pole exponent, for every original \(p>37\) in the five-field hypotheses. The already registered cubical comparison is the case \(r=3\); it is not counted again. Prime powers of the added auxiliary primes are not claimed here. In particular, when \(g=1\), this result supplies no new modulus and does not itself give an absolute bound on \(p\).
