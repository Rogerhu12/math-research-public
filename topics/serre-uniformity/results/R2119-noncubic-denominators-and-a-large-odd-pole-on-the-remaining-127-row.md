# Noncubic denominators and a large odd-order pole on the original remaining 127 comparison row

**Status.** Proved, including the two exact finite integer computations reproduced below. This treats only the remaining 127 comparison row and is not an absolute uniformity result.

Use the hypotheses and both alternatives of [the seven-field finite-ray theorem](R2119-eliminating-the-two-small-local-tests-for-an-original-unmarked-cm-comparison.md). Thus $E/\mathbf Q$ is non-CM, $J=A/B$ is reduced with $B>0$, $U(J)=1,\ V(J)\mid d$, and an attained $p>37$ has quadratic quotient of discriminant $-d=-7,-8,-11,-19,-43,-67,-163$. If the exact unmarked comparison in its first alternative fails, then **$A$ is a signed integer cube, and $B$ is a nonzero cube modulo each of the 172 primes common to the three lists below**. In particular $B=1,6\bmod 7$. The full list for the actual square character $f=6,326,489$ has respectively 201,201,174 primes. Failure of one common cubic test implies the entire first alternative, including the single rational CM curve and the claimed equivalences at every torsion modulus. More generally one can discard each $f$ individually at its own list.

To prove this, work on the remaining actual row $k=\mathbf Q(\sqrt{-163}),p=127,h=1$. At $2,3$ there is no pole and both primes are unramified in $k$ (indeed inert), so their geometric inertia lies in $G_k$. The finite angle $\nu=\lambda/\psi$ has fourth power one; the maximal-order CM character on this inertia takes values in the global units $\{\pm1\}$, since the coefficient prime is 127. The residual action on inertia therefore has order dividing four: its two Cartan eigencharacters are inverse by the unramified determinant. On the finite geometric inertia image at a potentially good place reduction modulo 127 is faithful, as its order is prime to 127. Consequently the geometric inertia order $e$ divides four. A totally ramified extension of index $e$ gives good reduction, or one can work over the maximal unramified completion. Comparing minimal discriminants there gives $12\mid e v_q(\Delta_{\min})$. Hence $3\mid v_q(J)=3v_q(c_4)-v_q(\Delta_{\min})$ at $q=2,3$. At all primes $q\ge5$ of positive $J$-valuation the same divisibility follows from $U=1$. Thus $A=C^3$ with $C\in\mathbf Z$. Globally for any rational Weierstrass model,

$$
                     [\Delta]=[B]\quad\text{in }\mathbf Q^\times/\mathbf Q^{\times3},

$$
since $\Delta=B(c_4/C)^3$. A local quadratic twist changes the discriminant only by a sixth power up to twelfth powers.

Here is the good-reduction calculation. At a prime $q\ge5,\ q=1\bmod3$, suppose a good quadratic twist of $E$ has trace divisible by three. Its Frobenius on the four lines of $E[3]$ has no fixed line and has projective order two: its characteristic polynomial modulo three is $X^2+1$. Thus it is a double transposition and fixes all three partitions of the four lines into two pairs. In a good short equation $Y^2=X^3+aX+b$, the four line coordinates are the roots of $X^4+2aX^2+4bX-a^2/3$. For each pairing put $s=x_1x_2+x_3x_4$. Expansion using the elementary symmetric functions gives

$$
                       (s-2a/3)^3=-\Delta/27.

$$
Frobenius fixes $s$, so the unit discriminant $\Delta$ is a cube in $\mathbf F_q^\times$. The original identity shows that $B$ is a cube modulo $q$ whenever $q\nmid B$. This calculation works even if a numerator invariant reduces to zero.

Use primes $q=1\bmod3,\ 4q<127^2,\ q\notin\{127,163\}$, and retain $q\not\equiv\chi_k(q)\bmod127$. These are nonpoles by the original Tate condition. They have a good quadratic twist because $q\nmid 6d$, $U=1,V\mid d$, as in [the original two-division test](R2119-an-odd-order-pole-in-a-fixed-real-quadratic-inert-class-on-the-remaining-127-row.md). If $q$ is inert, the trace lies in $0\bmod127$. If split write $4q=t^2+163y^2$ from a norm-$q$ generator. When $(f/q)=1$, the trace belongs to $\pm t\bmod127$; otherwise it belongs to $\pm6y\bmod127$, since $6^2=163\bmod127$. Both assertions are for the actual $E[127]$ and remain true under the good twist. Retain every probe at which **all** integers in the Hasse interval in the indicated residue classes are divisible by three. These define the three sets in the statement; their intersection begins $7,13,19,31,37,43,61,67,73,79,97,103,109$. The index of the common simultaneous cubic tests inside the product of their multiplicative residue groups is $3^{172}$ by the Chinese remainder theorem.

The following certificate uses exact integers (every multiplicative residue intermediate is less than $4033^2$).

```javascript
function primesUpTo(bound) {
  const composite = new Uint8Array(bound + 1), primes = [];
  for (let n = 2; n <= bound; n++) {
    if (composite[n]) continue;
    primes.push(n);
    for (let m = n*n; m <= bound; m += n) composite[m] = 1;
  }
  return primes;
}

function legendre(a, q) {
  let power = (a % q + q) % q, n = (q - 1)/2, value = 1;
  if (!power) return 0;
  while (n) {
    if (n % 2) value = value * power % q;
    power = power * power % q;
    n = Math.floor(n/2);
  }
  return value === 1 ? 1 : -1;
}

function generator(q) {
  for (let y = 1; 163*y*y <= 4*q; y++) {
    const t = Math.sqrt(4*q - 163*y*y);
    if (Number.isInteger(t)) return [t, y];
  }
  throw Error("Missing norm generator");
}

function probes(primes) {
  return primes.filter(q => 5 <= q && 4*q < 127**2 && q !== 127 && q !== 163 &&
    (q - legendre(-163, q)) % 127 !== 0);
}

function traces(q, f) {
  let residue = 0;
  if (legendre(-163, q) === 1) {
    const [t, y] = generator(q);
    residue = legendre(f, q) === 1 ? t : 6*y;
  }
  const limit = Math.floor(Math.sqrt(4*q)), candidates = [];
  for (let a = -limit; a <= limit; a++) {
    if ((a - residue) % 127 === 0 || (a + residue) % 127 === 0) candidates.push(a);
  }
  if (!candidates.length) throw Error("Empty Hasse list");
  return candidates;
}

const fields = [6, 326, 489];
const small = probes(primesUpTo(4032));
const lists = fields.map(f => small.filter(q =>
  q % 3 === 1 && traces(q, f).every(a => a % 3 === 0)));
const common = lists[0].filter(q => lists.every(list => list.includes(q)));
console.log(JSON.stringify([lists.map(list => list.length), common.length]));
```

For example the prospective denominator $B=761^{127}$ meets both previously required negative quadratic tests, $761$ is inert in $k$ and $761=-1\bmod127$, but $761=5\bmod7$ fails the present test. This compares necessary conditions on integers without claiming realization by a curve.

## A genuine pole of order prime to three

In fact $B$ cannot itself be a cube on the remaining row. Thus the seven-field theorem gives its full comparison whenever $B$ is a cube, in addition to the previous square-denominator result. If all orders were multiples of three, then $\Delta$ would be a rational cube. The preceding resolvent shows that the permutation action on the three pairings of the four lines factors through $\mathbf Q(\zeta_3)$: all three roots $2a/3-\sqrt[3]{\Delta}\,\zeta_3^i/3$ are in that field. They are distinct. Therefore the projective image on $E[3]$ is contained in the inverse image of an order-two subgroup under $S_4\to S_3$ (action on pairings), hence in a Sylow two-subgroup of $S_4$. Its full linear inverse image is conjugate to the nonsplit Cartan normalizer $N_3$, since that normalizer has order 16 and index 3 in $\mathrm{GL}_2(\mathbf F_3)$. Fix such a Cartan $C_3$ and let $\epsilon_3$ be the exterior quadratic character with kernel the inverse image of $C_3$. It is nontrivial and odd: complex conjugation has distinct rational eigenlines, so does not lie in the nonsplit Cartan. At all $q\ge5,\ q\ne163$, potentially good inertia acts by scalars on $E[3]$ by the support conditions. At a pole, the Tate inertia on $E[3]$ is scalar since the order is divisible by three and $q\ne3$. Thus $\epsilon_3$ has radicand among $-1,-2,-3,-6,-163,-326,-489,-978$.

At the actual nonpole probes $5,11,41,47$, quadratic twisting preserves $\epsilon_3$. A good trace nonzero modulo three forces $\epsilon_3(q)=+1$, since every exterior matrix has trace zero. If the trace is zero modulo three and $q=2\bmod3$, the matrix has two distinct rational eigenvalues and hence $\epsilon_3(q)=-1$. At 5 and 11 the actual trace is zero (inert in $k$). Hence $\epsilon_3(5)=\epsilon_3(11)=-1$; only $-3,-163$ survive these two tests. The good absolute traces at $41,47$ are respectively $6,5$ for $f=6$, $1,6$ for $f=326$, and $6,6$ for $f=489$. Indeed $t,y=(1,1),(5,1)$ up to signs and the previous exact trace argument applies. Both probes are $2\bmod3$ and split in $k$. Their tests eliminate $-163$ in every row and eliminate $-3$ in the first two rows.

In the last row a surviving $\epsilon_3=\chi_{-3}$ is the determinant modulo three. We give the group argument so this last possibility is fully decided. In $N_3$, identify $C_3=\mathbf F_9^\times$ and its norm-one subgroup with $\{1,-1,i,-i\}$, $i^2=-1$. The actual complex conjugation $c$ normalizes $C_3$ by $z\mapsto z^3$. Every image element with determinant one is in that norm-one group; every other is an element of that group times $c$. In particular the full image preserves the unordered pair of eigenspaces of $c$, since $ci=-ic$. This puts the actual mod-three image in a split Cartan normalizer. Pedro Lemos, *Some cases of Serre's uniformity problem*, Math. Z. 292 (2019), [Theorem 1.4](https://doi.org/10.1007/s00209-018-2189-8), then gives surjectivity of the original representation at every prime greater than 37, contradicting the attained 127. This rules out a cube denominator for all three rows. Equivalently at least one pole order is prime to three. This pole need not be the pole of odd order or the pole of exact 127-adic order.

## An odd-order pole with residue characteristic greater than 500000

There must also be a true odd-order pole of residue characteristic greater than 500000. The threshold concerns the prime, irrespective of the magnitudes of the pole orders. Let $\delta=[J-1728]=[\Delta]$ now in **square** classes. The actual two-division sign satisfies $\delta=eB$, with $e\in\langle-1,2,3,163\rangle$, as in the cited two-division theorem. Use all odd primes $5\le q<127^2/4$, other than $127,163$, with $q\not\equiv\chi_k(q)\bmod127$. They are nonpoles, admit a good quadratic twist, and their possible good traces $a$ are precisely the necessary Hasse lists already described (we only use necessity). An odd $a$ forces Frobenius sign $+1$ on the three nonzero two-division points. An even $a$ with $q+1-a=2\bmod4$ forces sign $-1$, because exactly one rational nonzero two-torsion point exists. Otherwise label a trace undetermined. Retain a row $(q,s)$ only if all candidate traces force the same nonzero sign $s$.

Suppose all odd-order poles have prime $r\le500000$. To be a pole requires $r=-1\bmod127$ if $r$ is inert, or $r=1\bmod127$ if split. The places $2,3,127,163$ cannot be poles (Tate, own reduction, or ramified quotient). At a split pole let $4r=t^2+163y^2$; the actual Tate Frobenius has both eigenvalues equal to a sign modulo 127. If $(f/r)=+1$, the finite CM angle has order at most two, so the reduction of $(t+y\sqrt{-163})/2$ is a sign. Hence $127\mid y$. If $(f/r)=-1$, that reduction has square $-1$, trace zero over $\mathbf F_{127}$, and $127\mid t$. These conditions are necessary under either choice of generator or conjugate CM type.

Form a list of columns consisting of $-1,2,3,163$ and all eligible $r$ in the range. Each row prescribes the product of the Legendre symbols of the columns used in $\delta$. The binary elimination below finds a subset of rows whose signs multiply to $-1$ but whose symbols on **each** column multiply to $+1$. These two identities are independently rechecked on the extracted subset; they are incompatible with an actual $\delta$ supported on these columns. In order $f=6,326,489$, the numbers of rows, candidate pole columns and selected witness rows are $(222,178,95),(233,177,93),(226,177,88)$. There is no comparison of traces between different local quadratic twists in this argument.

Extend the preceding JavaScript program with the following. All products in modular exponentiation are less than $500000^2<2^{53}$; the binary linear algebra uses arbitrary-precision integers.

```javascript
function squareRows(f) {
  const rows = [];
  for (const q of small) {
    const signs = traces(q, f).map(a => {
      if (a % 2) return 1;
      return (q + 1 - a) % 4 === 2 ? -1 : 0;
    });
    if (signs[0] && signs.every(s => s === signs[0])) rows.push([q, signs[0]]);
  }
  return rows;
}

function permittedColumns(primes, f) {
  const cols = [-1, 2, 3, 163];
  for (const r of primes) {
    if (r < 5 || r === 127 || r === 163) continue;
    if (r % 127 === 126 && legendre(-163, r) === -1) cols.push(r);
    if (r % 127 !== 1 || legendre(-163, r) !== 1) continue;
    const [t, y] = generator(r);
    if ((legendre(f, r) === 1 ? y : t) % 127 === 0) cols.push(r);
  }
  return cols;
}

function witness(f, primes) {
  const rows = squareRows(f), cols = permittedColumns(primes, f);
  const pivots = new Map();
  for (let i = 0; i < rows.length; i++) {
    const [q, sign] = rows[i];
    let mask = 0n, rhs = Number(sign < 0), selected = 1n << BigInt(i);
    for (let j = 0; j < cols.length; j++) {
      if (legendre(cols[j], q) < 0) mask |= 1n << BigInt(j);
    }
    while (mask) {
      const bit = mask & -mask;
      if (!pivots.has(bit)) {
        pivots.set(bit, [mask, rhs, selected]);
        break;
      }
      const [left, right, indices] = pivots.get(bit);
      mask ^= left;
      rhs ^= right;
      selected ^= indices;
    }
    if (mask || !rhs) continue;
    const proof = rows.filter((row, j) => (selected >> BigInt(j)) & 1n);
    for (const col of cols) {
      if (proof.reduce((v, [prime]) => v * legendre(col, prime), 1) !== 1)
        throw Error("Candidate column survives");
    }
    if (proof.reduce((v, [prime, s]) => v*s, 1) !== -1) throw Error("Wrong sign");
    return [rows.length, cols.length - 4, proof.length];
  }
  throw Error("No certificate");
}

const primes = primesUpTo(500000);
for (const f of fields) console.log(JSON.stringify([f, witness(f, primes)]));
```

The cubic and quadratic obstructions together leave denominators with unrestricted large prime support and do not decide the existence of the remaining 127 row. They do not give the absolute uniform bound for general $E/\mathbf Q$.

## Reproduce both certificates

From the topic directory with the proof path as `proof`, run the following. The fixed parameters in the two JavaScript blocks are (p=127), (4q<127^2) and the pole bound 500000. The recorded inline V8 run was performed on 2026-12-09 at 22:42 UTC, directly extracting the two JavaScript blocks from the final Markdown; its run label here is `serre-127-inline-v8-20261209-2242` (not a GitHub Actions run). The recorded output was `[[201,201,174],172]`, `[6,[222,178,95]]`, `[326,[233,177,93]]`, `[489,[226,177,88]]`, one JSON value per line. The four JSON lines including their final newline have SHA-256 `e83ce74da01ba20475da2534d8e6b0d037a61b917f33a430f87140faa22c646a`.

```sh
proof=results/R2119-noncubic-denominators-and-a-large-odd-pole-on-the-remaining-127-row.md
python3 -c 'import re,sys; print("\n".join(re.findall(r"```javascript\n(.*?)\n```",open(sys.argv[1]).read(),re.S)))' "$proof" | node > /tmp/serre-127-certificate.out
sha256sum /tmp/serre-127-certificate.out
```
