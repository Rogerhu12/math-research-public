# The local three-cycle which removes every exceptional prime on the Eisenstein denominator family

For a non-CM elliptic curve over $\mathbf Q$ write $J=j(E)$ and put
$$
 U_3=\prod_{\substack{q\ge5\\v_qJ>0,\;3\nmid v_qJ}}q,\qquad
 V_4=\prod_{\substack{q\ge5\\v_q(J-1728)>0\ {\rm odd}}}q.
$$
Suppose
$$
       U_3=V_4=1,\qquad v_3J=3,\qquad v_3(J-1728)=4.                 \tag{1}
$$
Then $G_{\mathbf Q}\to{\rm GL}_2(\mathbf F_p)$ is surjective for **every** $p>37$. Neither the sign of the $3$-adic unit $(J-1728)/81$ nor the sign of the rational number $J$ is prescribed. The numerator of $J$ need not be a cube.

In particular this settles the whole two-parameter family
$$
                  J=\frac{1728X^6}{X^6+3Y^2},\qquad
                    (X,Y)=1,\quad 3\nmid XY,\quad X,Y>0,             \tag{2}
$$
whenever $E$ is non-CM. For opposite parity these are nonintegral and hence all non-CM. In fact replace $X^3$ in (2) by any $U>0$ with $3\nmid U$ whose prime factors outside $2,3$ have exponents divisible by three, and replace $Y$ by any positive $V$ prime to $3U$. The conclusion holds for every non-CM curve with that invariant. In (2) $X$ may be an arbitrary prime power prime to three, or have arbitrarily many prime factors.

The [earlier two Eisenstein residue constraints](R2119-a-compulsory-noncubic-two-at-an-original-eisenstein-pole.md) apply to the same actual family of opposite parity, proving existence of a genuine denominator prime with noncubic $2$ and leaving at most one possible coefficient $p=5\bmod9$ dividing $X$ on the negative Cartan residue side. Here the local $3$-cycle and the quotient field remove that last possibility and handle $p=1\bmod3$ as well. The previously established Gaussian cubic character removal and the seven-field CM comparison are inputs available independently of these pole constraints. We include a short fixed-prime computation for the second possible field, so the result can be verified without the subsequent exact-level classification. [Gaussian cubic difference removal](../results/R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md). [Twelfth-power comparison](../results/R21-twelfth-power-signature-and-cm-twists.md).

## 1. Inertia and the possible quadratic quotients

Suppose $p>37$ is exceptional. The original nonsplit-normalizer theorem gives a Cartan $C=\mathbf F_{p^2}^\times$ in whose normalizer the image lies. The quotient character has an imaginary quadratic field $K$, unramified and inert at $p$. The subgroup of determinant one in the normalizer has order $2(p+1)$. Any element in the exterior coset with determinant one squares to $-1$, since multiplication by $a$ followed by conjugation has determinant $-N(a)$ and square $N(a)$. We use this only away from the coefficient, where inertia indeed has determinant one. [Exact inertia at the coefficient](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md).

We first determine what the original curve does at three. Start from its rational invariants $c_4,c_6,\Delta$ and write $\delta=v_3\Delta$. The identities $c_4^3=J\Delta$ and $c_6^2=(J-1728)\Delta$ show that $6\mid\delta$. Make the rational quadratic twist by $3^{1-\delta/6}$, scaling the invariants by its square, cube and sixth power. The new discriminant has valuation six. In the corresponding short equation
$$
             y^2=x^3+Ax+B,\qquad A=-c_4/48,\quad B=-c_6/864,
$$
we have $v_3A=v_3B=2$. Quadratic twisting preserves the full two-division Galois set, the projective $p$ representation and its quotient field. The Newton polygon of $x^3+Ax+B$ consists of the single segment $(0,2)$ to $(3,0)$; the intermediate coefficient at $(1,2)$ lies strictly above it. Hence every root has valuation $2/3$. The ramification index of its field is divisible by three. The sign of the action on these three roots is the squareclass of $\Delta$, equivalently $J-1728$, which has even valuation at three. Thus its inertia image is exactly $A_3$.

For completeness the full potentially good inertia here is $C_3$ or $C_6$. It is finite on the $2$-adic module since $v_3J>0$. An element of its kernel on $E[2]$ squares to an element of $1+4M_2(\mathbf Z_2)$, which is torsion-free by the $2$-adic logarithm. A determinant-one matrix of order dividing two is $\pm1$ in characteristic zero. Consequently the kernel has order at most two and is central, and the quotient is the cyclic group of order three. All conclusions about the order-three subgroup hold for the original twist. Its action is faithful on $E[p]$ for $p>37$: after good reduction it acts by automorphisms of the special fibre, faithfully on its prime-to-three Tate modules, and the principal congruence kernel at $p$ is torsion-free. This also proves that arithmetic Frobenius centralizes or inverts that subgroup according to its action on the three roots; the reduction to $E[2]$ is injective on the order-three subgroup.

In particular $3\mid p+1$, excluding **all** $p=1\bmod3$. The inertia at three belongs to $C$ by the determinant-one exterior calculation, so $K$ is unramified at three. At a prime $q\ge5$ different from $p$, a pole has at most scalar sign as residual inertia: the Tate unipotent would have order $p$ in the prime-to-$p$ normalizer. At potentially good reduction the tame order is $12/\gcd(12,v_q\Delta_{\min})$. If it is four, then $v_q\Delta_{\min}=3,9\bmod12$ and $v_q(J-1728)$ is positive odd. Indeed $c_6^2=(J-1728)\Delta_{\min}$ gives odd parity, while both $J$ and $J-1728$ are integral. This is excluded by $V_4=1$. Every remaining inertia has order dividing six; hence it belongs to $C$. Thus $K$ is unramified outside two and its only possibilities are
$$
                      I=\mathbf Q(i),\qquad L=\mathbf Q(\sqrt{-2}).
$$
The action at three separates them if desired. In the case of (2) use $A=9U^2,\ B=18U^2V$ with $U=X^3$. The sign squareclass is $-(U^2+3V^2)$, a nonsquare unit at three. The Frobenius transposition inverts the genuine order-three subgroup and therefore is exterior at $p$. Thus three is inert in $K$, selecting $I$; three splits in $L$. In the other sign case one may simply handle both candidate fields as follows.

## 2. The cubic phase at three and the Gaussian input

For $k=I,L$ take a rational CM curve $A_k$ with full endomorphism ring $\mathcal O_k$, good away from two (the usual $j=1728$ and $j=8000$ curves). For example in the second case $y^2=x^3+4x^2+2x$ has $\Delta=512$, $j=8000$, the singular modulus for discriminant $-8$. Choose the oriented characters $\lambda$ of $E[p]$ and $\psi$ of $A_k[p]$ on $G_k$ so that $\nu=\lambda/\psi$ satisfies $\nu^{\gcd(12,p+1)}=1,\ \nu^c=\nu^{-1}$. This is exactly Theorem B of R21, with $k$ of class number one and $p$ inert and good for $A_k$. The character $\beta=\nu^4$ has order three: the original order-three inertia at three survives unchanged on restriction to the unramified local fields over three, while $A_k$ has good reduction there. Its conductor away from three is trivial on units:
* Outside $2,3,p$ the pole case has scalar inertia. In the potentially good case $3\mid v_q\Delta_{\min}$ by $U_3=1$ and $3v_q c_4=v_qJ+v_q\Delta_{\min}$. The tame inertia order thus divides four.
* At $p$ itself potential good supersingular reduction and R294, (294.4)–(294.5), compare with the matching good CM inertia. The finite correction has order dividing $12/\gcd(12,v_p\Delta_{\min})$, hence dividing four by $U_3=1$. This is the same local calculation as R1332 §1; the CM fields $I,L$ are both unramified inert at the coefficient and the corresponding CM curves both have good reduction there. The matching branch in R21 is unique since the twelfth powers of the two fundamental characters are distinct for $p>37$.
* At the unique prime over two the residue field is $\mathbf F_2$ in both $I,L$. Its entire local unit group is pro-two. Local reciprocity makes the abelian cubic character $\beta$ unramified, independently of the reduction of the original curve at two. This covers both parity choices in (2).

For $k=I$ this already contradicts the established R1332 theorem, which states that $\nu^4=1$ under $U_3=1$ for every original Gaussian $p>37$. Its argument can be seen directly on the only possible wild ray. At three, $1+9\mathcal O=(1+3\mathcal O)^3$ by the $3$-adic logarithm in the unramified local ring. The cubic character is thus a ray character modulo $9$. Its only possible nontrivial anticyclotomic part is the imaginary line on $(1+3\mathcal O)/(1+9\mathcal O)=\mathbf F_9$; the residue multiplicative group has order eight, the rational line is fixed by conjugation, and the class group has order one. For $\pi=2+i$ one has $\pi^8=-527-336i=4+6i\bmod9$, with nonzero imaginary principal-unit coefficient. Every such nontrivial character is nontrivial on the Frobenius of $(\pi)$, regardless of the inverse convention in reciprocity. The prime five cannot be a true pole since a pole $q$ satisfies $q\equiv\pm1\bmod p$ and $q\ge2p-1$. It is a place of good reduction up to quadratic twist: potential good inertia divides both a group of order four by $U_3=1$ and a group of order six by $V_4=1$. Choose a local twist that kills this scalar sign (at odd $q$ the tame inertia sign extends), obtaining a degree-one good Frobenius trace $t$ with $|t|\le4$; its sign can be absorbed in the fourth roots of unity. The CM eigenvalues are a Gaussian generator $a+bi$ of norm five and its conjugate, up to the same orientation. Absorb the $\mu_4$ part of $\nu$ in this generator. The nontrivial third-root phase then gives $p\mid(t+a)^2-3b^2$ with $\{|a|,|b|\}=\{1,2\}$. This is a nonzero integer of absolute value at most $33$, impossible.

## 3. The split-at-three field under (1)

In $L$ the completion at each prime over three is $\mathbf Q_3$. The same logarithm shows that $\beta$ factors through the modulus $9\mathcal O_L$. The class group and the only global units $\{\pm1\}$ contribute no cubic character. The anti-invariant cubic quotient of
$$
             (\mathcal O_L/9)^\times=(\mathbf Z/9)^\times
                                      \times(\mathbf Z/9)^\times
$$
is measured by the ratio of the two components modulo cubes. In fact the cubic part of each factor has order three, conjugation exchanges the factors, and its minus eigenspace has dimension one. Write $\eta=\sqrt{-2}$; modulo nine its two values are $4,-4$. The elements
$$
  3+\eta,\quad 3+2\eta,\quad 1+3\eta
$$
have distinct prime norms $11,17,19$, respectively. The two components are $(7,8),(2,4),(4,7)$; in each case their ratio is not $1$ or $-1\bmod9$, the only cubic unit residues. Thus the same nontrivial $\beta$ is nontrivial at all three indicated prime ideals. This uses the actual single ray character. Even allowing its inverse separately at the three tests below suffices.

None of the three rational primes can be a genuine pole or the coefficient. At each of them the good-up-to-quadratic-twist argument above gives an integer trace $t$, $|t|\le2\sqrt q$. The ordinary CM generator is, up to its sign and complex conjugation, $a+b\sqrt{-2}$ with $(a,b)=(3,1),(3,2),(1,3)$ respectively: Frobenius is a CM integer of norm $q$ at a split prime, and these are the generators of the two factors. Its product with the scalar character $\nu$ has phase a nontrivial cube root times one of $1,-1,i,-i$ in the residual cyclic Cartan, where the last two are allowed only if present. Expressing its trace and its conjugate, the first two fourth-root choices give
$$
                  (t\pm a)^2=6b^2\bmod p .
$$
The last two give $t=\pm a\sqrt3\pm b\sqrt2$ at the chosen residue embedding, so
$$
               (t^2-3a^2-2b^2)^2=24a^2b^2\bmod p .
$$
These are polynomial identities in cyclotomic integers before reduction; allowing independent signs only enlarges the possibilities. A rational quadratic twist changes only the sign of the trace.

Here is the complete integer check. For each of the three norms form the product over the indicated Hasse interval of both quadratic factors and the quartic factor. Sign symmetry permits the nonnegative half interval. Compute the gcd of the three products. Its exact prime factorization is $2^{15}3^65^8\cdot19\cdot23$, so no $p>37$ survives. This is a calculation on three fixed small good-residue characteristics, independent of any range for the varying $p$.

~~~javascript
function gcd(a,b) {
  while (b!==0n) [a,b]=[b,a%b];
  return a<0n ? -a : a;
}
let common=0n;
for (const [q,a,b] of [[11,3n,1n],[17,3n,2n],[19,1n,3n]]) {
  let product=1n;
  for (let t=0n; t*t<=4n*BigInt(q); ++t) {
    product*=((t+a)**2n-6n*b*b)*((t-a)**2n-6n*b*b)
             *((t*t-3n*a*a-2n*b*b)**2n-24n*a*a*b*b);
  }
  common=gcd(common,product);
}
if (common!==2n**15n*3n**6n*5n**8n*19n*23n) throw Error("Hasse gcd");
~~~

This eliminates $L$ and completes (1). For $J=1728U^2/(U^2+3V^2)$ one has
$$
        J-1728=-5184V^2/(U^2+3V^2).
$$
At any prime $q\ge5$ dividing $U$ or $V$, the denominator is a unit. All other positive original and shifted valuations at such primes are impossible. Thus the two radicals in (1) are one under the stated hypotheses, and $3\nmid UV$ gives precisely the required valuations at three. Opposite parity makes the denominator in (2) odd and prime to three and $X$, hence prime to $1728X^6$; it exceeds one. This produces genuine unbounded families of rational nonintegral invariants, including arbitrary prime-power $X$ and arbitrary coprime $Y$ in that parity branch.

## 原任务边界

以上给出假设(1)下所有p>37的完整满射结论，包含所述无界参数族。一般曲线的U₃、V₄可以非平凡，3处赋值也可以不同；这些量词没有在本文消去，全部Serre一致性仍须继续。
