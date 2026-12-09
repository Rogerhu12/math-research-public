# The denominator-five Mordell index classes are empty at every coefficient prime

Use the four fixed original curves, generators, signed denominators and actual reconstructed coefficient primes of the [rational-index fibre theorem](R2119-rational-index-classes-excluded-by-the-original-mordell-multiplication-fibres.md). The hypotheses called (2) below are exactly $[5r]\bar G=\pm\bar G$ and $D_{5r}=D_1=1\bmod p$, together with the original condition $D_r=1$. The polynomials $C,F,T$ and the four fixed resultants are those in §3 of that theorem. This proof removes its finite exceptional lists for all four values of $d$.

## The denominator-five progression is empty on all four curves at every coefficient prime

Take $j=5,v=1$. For all four $d$, (2) is incompatible with an actual $p>37$. Thus the supersingular multiplier classes with $5r\equiv\pm e\bmod p^2-1$ are empty at every qualifying $p$; the corresponding ordinary periodic classes are empty also. The proof uses the potential supersingularity of the original curve of invariant $(-4x([r]G)/d)^3$ at $p$.

The nonconstant parts of the four **fixed** resultants of the cited §3 factor as follows.

$$
\begin{array}{c|l}
19&7\cdot229\cdot379849189\cdot27711234587\\
43&13\cdot547\cdot1129\cdot2135182287730632998351339\\
67&19\cdot73\cdot853\cdot11418710533\cdot5843701174545998104007\\
163&17\cdot8893\cdot86423\cdot24527147\cdot237283027\cdot829825992436033\cdot7098589527832591 .
\end{array}

$$
Testing $s>37$ and $(s/d)=-1$ on these factors leaves exactly the last two in the $67$ row and $24527147,829825992436033$ in the $163$ row. Write $s$ for one of those four. The monic gcd of $F(w)$ and $wT(w)^3-a^3 C^6$ over $\mathbf F_s$ is linear, of the form $w+b$ in every case. Hence the original invariant is forced to reduce to $J=-1728w=1728b$, since $x([r]G)=3d x$ in the scaled model up to sign of the *point*, which leaves its abscissa unchanged. Each $J$ differs from $0,1728$ modulo $s$. Put $k=J/(1728-J)$ and $E_k:y^2=x^3+3kx+2k$ over $\mathbf F_s$. The following pairs $P,W$ obey $W=[s+1]P\ne O$.


$$
  s=11418710533,\quad b=5586292226,\quad
  P=(1,7535615059),\qquad W=(2022189846,7877358709).

$$

$$
  s=5843701174545998104007,\quad b=1437936569197077855762,\quad
  P=(2,5837844651546243300945),\qquad W=(1021269589338514232460,3044530401785489902940).

$$

$$
  s=24527147,\quad b=9617905,\quad
  P=(4,18757651),\qquad W=(14269657,13146569).

$$

$$
  s=829825992436033,\quad b=604557952548087,\quad
  P=(1,769079727445452),\qquad W=(404084889094926,46544965024323).

$$
A supersingular elliptic curve over $\mathbf F_s$ for $s>3$ has trace zero, hence $[s+1]$ kills all its rational points. This is a contradiction for every surviving factor. Supersingularity is geometric, so the chosen model is sufficient for every actual source with this reduced invariant.

Here is independent exact verification code in Sage. Primality is certified rather than inferred from probable-prime tests. The polynomial variables and the entries $C,F,T$ are as in §3; here they are re-created over each residue field. The point comparisons require only the rational chord-and-tangent group law.
~~~python
proof.arithmetic(True)
rows = {
19: (8,[7,229,379849189,27711234587]),
43: (80,[13,547,1129,2135182287730632998351339]),
67: (440,[19,73,853,11418710533,5843701174545998104007]),
163: (53360,[17,8893,86423,24527147,237283027,829825992436033,7098589527832591]),
}
C = ZZ(2)^8 * 3^6
def polynomials(w,a):
    F = 5*w^4 + 380*w^3 - 240*w^2 - 1600*w - 256 - C
    H = w^2 + 20*w - 8
    T = C^2 - 24*(w+4)*(w+1)*H*(C-4*H^2)
    return F, w*T^3 - a^3*C^6
wZ = PolynomialRing(ZZ,"w").gen()
cert = {
    11418710533: (5586292226,(1,7535615059),(2022189846,7877358709)),
    5843701174545998104007: (1437936569197077855762,(2,5837844651546243300945),(1021269589338514232460,3044530401785489902940)),
    24527147: (9617905,(4,18757651),(14269657,13146569)),
    829825992436033: (604557952548087,(1,769079727445452),(404084889094926,46544965024323)),
}
seen = set()
for d,(a,primes) in rows.items():
    F,U = polynomials(wZ,a)
    assert abs(F.resultant(U)) == 2^201 * 3^151 * 5^25 * prod(primes)
    for s in primes:
        assert ZZ(s).is_prime(proof=True)
        if s <= 37 or kronecker(s,d) == 1:
            continue
        seen.add(s)
        b,P,W = cert[s]
        K = GF(s)
        w = PolynomialRing(K,"w").gen()
        f,u = polynomials(w,K(a))
        assert f.gcd(u).monic() == w+K(b)
        J = K(1728*b)
        assert J not in (K(0),K(1728))
        k = J/(1728-J)
        E = EllipticCurve(K,[3*k,2*k])
        assert (s+1)*E(P[0],P[1]) == E(W[0],W[1])
assert seen == set(cert)
~~~
This calculation factors four prime-independent integers attached to $[5]^{-1}(G)$. It requires no search over the primes of the original uniformity problem.

## Independent exact checks and primality certificates

The four Sylvester resultants were independently verified before the preceding theorem was submitted. For the present extension all factorizations, residue symbols, four polynomial gcds, and all four displayed point multiplications were independently recomputed with exact integers and modular arithmetic. In particular no probable-prime claim is required. The following Lucas certificates recursively certify every factor at least $10^6$; every smaller prime appearing as a terminal factor was checked by trial division through its integer square root. In each row, the listed factors multiply to $n-1$, the witness $a$ satisfies $a^{n-1}=1\bmod n$, and $\gcd(a^{(n-1)/q}-1,n)=1$ for every distinct listed prime $q$.

| $n$ | $a$ | Prime factors of $n-1$, with multiplicity |
|---|---|---|
| 7992223 | 3 | 2 · 3 · 7 · 37 · 37 · 139 |
| 13593703 | 3 | 2 · 3 · 19 · 119243 |
| 24527147 | 2 | 2 · 7 · 7 · 709 · 353 |
| 31654099 | 2 | 2 · 3 · 3 · 3 · 7 · 7 · 7 · 1709 |
| 222548129 | 6 | 2 · 2 · 2 · 2 · 2 · 11 · 157 · 4027 |
| 237283027 | 2 | 2 · 3 · 8893 · 4447 |
| 379849189 | 2 | 2 · 2 · 3 · 31654099 |
| 951559211 | 6 | 2 · 5 · 7 · 13593703 |
| 27711234587 | 2 | 2 · 7 · 12659 · 156361 |
| 2135182287730632998351339 | 2 | 2 · 13 · 1103 · 1493 · 3931 · 12685957326737 |
| 12685957326737 | 3 | 2 · 2 · 2 · 2 · 23 · 107 · 3181 · 101281 |
| 11418710533 | 2 | 2 · 2 · 3 · 951559211 |
| 5843701174545998104007 | 5 | 2 · 1753 · 11483 · 145151230888897 |
| 145151230888897 | 5 | 2 · 2 · 2 · 2 · 2 · 2 · 3 · 43 · 79 · 222548129 |
| 829825992436033 | 5 | 2 · 2 · 2 · 2 · 2 · 2 · 3 · 3 · 180259 · 7992223 |
| 7098589527832591 | 3 | 2 · 3 · 5 · 1049 · 225566874097 |
| 225566874097 | 7 | 2 · 2 · 2 · 2 · 3 · 14759 · 318403 |
