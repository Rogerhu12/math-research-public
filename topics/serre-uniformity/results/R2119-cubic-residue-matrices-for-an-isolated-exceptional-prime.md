# R2119 — Cubic residue matrices forced to be singular by an isolated exceptional prime

The complete frozen source is Git blob `7c2e652fc24601fd06fc596302e7804ad157f7f7` (21,597 characters). Root and height independently reviewed the full proof; root independently executed the fixed arithmetic certificate. The two editorial changes are the Proposition 1.4 reference and the distinction between the original discriminant scaling and a general Mordell-model scaling.

Let \(E/\mathbf Q\) be non-CM, write \(J=j(E)\), and let \(p>37\) be one original prime with nonsplit-normalizer image. Suppose that \(p=5\bmod24\) and that the five-field simultaneous comparison holds at \(p\):
\[
 K_p=\mathbf Q(\sqrt{J-1728})=k=\mathbf Q(\sqrt{-d}),\qquad
 E[2p]\simeq A[2p],\qquad d\in\{11,19,43,67,163\}.
\]
Here \(A/\mathbf Q\) has CM by the full ring of \(k\), and the displayed isomorphism is linear and Galois equivariant. No second exceptional prime or depth above \(p\) is required. A pole below always means an actual negative valuation of the original \(J\).

Use the common twist of the two curves in [the five-field local calculation, §1](../notes/2026-12-08-the-dyadic-lifts-and-odd-class-numbers-of-five-simultaneous-cm-comparisons.md). It makes \(E\) good outside \(d\) and the actual poles, including good at \(2,3,p\); \(d\) is not a pole. At the poles there is multiplicative reduction, and at \(d\) the minimal discriminant valuation is \(3\) or \(9\). The sign of the discriminant is negative because its square class is \([J-1728]=[-d]\). The original Tate condition makes every pole order a multiple of \(p\), and every order is even by the same comparison. Thus the signed global minimal discriminant of this twist has the form
\[
 \Delta=-d^{3+6r}B^{2p},\quad
 B=\prod_{q\ {\rm pole}} q^{-v_q(J)/(2p)},\quad (B,6pd)=1,\quad r\in\{0,1\}.
 \tag{1}
\]
The exceptional prime is inert in \(k\). At each pole \(q\), the same Tate condition gives \(q\equiv\chi_k(q)\pmod p\). Since \(p=1\bmod4\), quadratic reciprocity gives \((p/q)=1\) in either case. Twisting both original curves preserves the hypotheses and \(J\).

Set
\[
 F_+=\mathbf Q(\sqrt{3pd}),\qquad F_-=\mathbf Q(\sqrt{-pd}),\qquad
 c=(3pd)^3 B^2,\qquad c'=-(pd)^3 B^2 .
\]
Assume \(3\nmid h(F_-)\) and that some unit of \(F_+\) has nonidentity image in \((\mathcal O_{F_+}/2)^\times=\mathbf F_4^\times\). Both tests involve only \(p,d\). Equivalently the second test can be made with any fundamental unit \(\epsilon\). Let \(T\) consist of the \(q\mid B\) for which \(3\nmid v_q(B)\). Orders divisible by \(6p\) have no restriction on their prime, size or multiplicity. Assume that no \(q\in T\) is simultaneously \(1\bmod3\) and split in \(k\). Put
\[
 A_0=\{q\in T:q=2\bmod3,\ \chi_k(q)=-1\},\qquad
 B_0=\{q\in T:q=2\bmod3,\ \chi_k(q)=1\},\qquad a=|A_0|,\ b=|B_0|.
\]
The remaining primes of \(T\) may be arbitrarily many inert primes of \(k\) congruent to one modulo three.

Define \(e=1\) when \(d=11,\ c'=5\bmod9\); otherwise \(e=0\). For \(\ell\in\{2\}\cup B_0\) choose either prime \(\mathfrak l\mid\ell\) of \(F_-\), put \(h=h(F_-)\), choose a generator \((\gamma_\ell)=\mathfrak l^h\), and set \(w_\ell=\gamma_\ell/\bar\gamma_\ell\). All these primes split in \(F_-\). The generators have norm one and valuations \(h,-h\) at their own pair, zero elsewhere. Define an \((a+e)\)-by-\((b+1)\) matrix \(M\) over \(\mathbf F_3\).

* Its columns are the \(w_\ell\). For \(q\in A_0\) the reduction is in \(\mathbf F_{q^2}\). Choose a primitive cubic root there, and take the discrete logarithm to this base of \(\bar w_\ell^{(q^2-1)/3}\). This is the \(q,\ell\) entry.
* In the case \(e=1\), the extra row is evaluated in \(F_{-,3}/\mathbf Q_3\), the unramified quadratic field. To a column \(w\) attach \((w^8-1)/3\bmod3\), in the trace-zero line of \(\mathbf F_9\). Choose any \(\mathbf F_3\)-linear identification of this line with \(\mathbf F_3\).

Changing primes, cube roots and line identifications changes the corresponding signs without affecting the rank. Unit ambiguity on \(\gamma_\ell\) cancels, since \(F_-\) has only the units \(\pm1\).

**Theorem.** The actual exceptional prime forces
\[
                         2\,\operatorname{rank} M\ \leq\ a+b+e.          \tag{2}
\]
In particular, when \(a+e=b+1\), the square matrix \(M\) must be singular, with no upper bound on its order. For \(d=11\), if every \(q\in T\) is inert in \(k\) and \(1\bmod3\), necessarily \(c'\ne5\bmod9\). For the other four fields, if the only active prime of residue two modulo three is a single \(q_0\) inert in \(k\), the norm-one \(w_2\) must be a cubic residue modulo \(q_0\). These obstructions apply at the bare dyadic depth one and to an isolated original \(p\).

## 1. The two rational descent maps on the actual neighbor

The [isolated-prime theorem, R2119, §7](../results/R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md) constructs a point of infinite order on \(y^2=x^3-1728p^3/\Delta\) for this very \(p\). A rational change of the original curve's Weierstrass model changes its discriminant by a twelfth power; hence the coefficient of the marked Mordell curve changes by a twelfth power, which is in particular a sixth power. From (1) its coefficient divided by \(c\) is
\[
                 \left(\frac{2}{d^{1+r}B^{(p+1)/3}}\right)^6 .
\]
So \(C_+:y^2=x^3+c\) has positive rational rank. The curve \(C_-:y^2=x^3+c'\) is its rational three-isogenous neighbor, since \(-27c=3^6c'\). Write \(L_\pm\) for the respective rational Kummer images on \(C_\pm\), given by \(O\mapsto1,\ (x,y)\mapsto y-\sqrt{c_\pm}\) modulo cubes in \(F_\pm^\times\), with \(c_+=c,\ c_-=c'\). Both rational radicands are nonsquares, so no rational point has \(x=0\); local points at \(x=0\) require the usual kernel convention only in split algebras. Changing the sign of the radical inverts the class, since the product is \(x^3\), and sixth-power model changes scale this value by a cube. Neither quadratic field is \(\mathbf Q\) or \(\mathbf Q(\sqrt{-3})\). Cohen–Pazuki, Definition 1.3, Proposition 1.4 and Proposition 2.2 therefore give
\[
           1\ \leq\ \operatorname{rank} C_+(\mathbf Q)
             =\dim_{\mathbf F_3}L_+ +\dim_{\mathbf F_3}L_-.             \tag{3}
\]
Only images of actual rational points are needed for this identity. [Authors' primary paper](https://arxiv.org/pdf/0903.4963)

The local symbols of \(F_-\) and \(F_+\) at a pole are \(\chi_k(q)\) and \(\chi_{-3}(q)\chi_k(q)\), respectively, because \((p/q)=1\). Both fields are inert at the leftover primes of \(T\); on \(A_0\) only \(F_+\) splits, and on \(B_0\) only \(F_-\) splits. At \(2\), \(3pd=5\bmod8\) and \(-pd=1\bmod8\). At \(3\), \(F_+\) is ramified and \(F_-\) is unramified quadratic for \(d=11\), split otherwise.

The ordinary class group of \(F_+\) also has order prime to three. Indeed Scholz's reflection theorem for real \(m=3pd\) gives \(\mathrm{rk}_3\mathrm{Cl}(\mathbf Q(\sqrt m))\leq\mathrm{rk}_3\mathrm{Cl}(\mathbf Q(\sqrt{-3m}))\); here the latter field is \(F_-\). Both squarefree radicands used for the fields are \(1\bmod4\) and give their full rings' discriminants. [Scholz, Crelle 166 (1932), 201–203](https://doi.org/10.1515/crll.1932.166.201)

## 2. The global valuation spaces and the special local images

At a nonsplit prime of a quadratic field the norm-cube identity implies its valuation is divisible by three: the residue degree is one or two. At a split odd prime where the coefficient is a unit, the two factors of \(x^3\) have unit difference if the coordinates are integral, so their valuations are multiples of three. For nonintegral coordinates the valuations of \(x,y\) are \(-2s,-3s\) and the two factors have valuation \(-3s\). The same unit-coefficient argument applies to \(F_-\) when three splits, since \(c'\) is a 3-adic unit. At inactive \(q\mid B\), divide \(c_\pm\) by \(q^{2v_q(B)}\), a sixth power, before applying this argument. Both \(p,d\) ramify in both fields. It follows that the valuations of a negative class are divisible by three away from the pairs over \(\{2\}\cup B_0\). At each pair their sum is zero modulo three. Each \(w_\ell\) has nonzero valuation modulo three at its own pair. Removing their powers leaves an element with cube ideal. The class number hypothesis makes that ideal the cube of a principal fractional ideal, and every imaginary unit is a cube. Consequently
\[
                 L_-\ \subset\ W=\langle w_\ell:\ell\in\{2\}\cup B_0\rangle,
                 \qquad \dim W=b+1.                                    \tag{4}
\]
Similarly, for \(L_+\) only the pairs above \(A_0\) can have valuations nonzero modulo three. In the kernel of these valuations a class is represented by a power of a real fundamental unit, by the reflected class-group result.

Every positive local class at two is a cube. Indeed \(c=5\bmod8\). An integral point has \(x\) odd (else the square \(y^2\) is \(5\bmod8\)) and \(y\) even. The radical is integral with reduction \(1\) in \(\mathbf F_4\), since its square reduces to one. Thus \(y-\sqrt c\) has residue one and is a cube by Hensel. For nonintegral \(x\), use
\[
                (y/x)^3=y(1+c/x^3).
 \tag{5}
\]
The quotient \((y-\sqrt c)/(y/x)^3\) belongs to \(1+2\mathcal O_{F_{+,2}}\); all its elements are cubes. The point at infinity contributes one. The tested unit \(\epsilon\) has nonidentity residue, hence neither \(\epsilon\) nor \(\epsilon^2\) is locally a cube. Taking one valuation at each split pair now gives an injection \(L_+\hookrightarrow\mathbf F_3^{A_0}\).

At any true active odd prime \(q\ne3\) where the relevant field is inert, the entire local Kummer image is trivial. To see this, divide out a local sixth power if desired and write \(c_\pm=q^{2t}u\) with \(3\nmid t\) and \(u\) a nonsquare unit. If \(3v_q(x)>2t\), comparison of leading residues would make \(u\) a square. Equality is impossible. If \(3v_q(x)<2t\), then \(2v_q(y)=3v_q(x)\) and both \(\sqrt{c_\pm}/y\) and \(c_\pm/x^3\) have positive valuation. Formula (5), with the appropriate coefficient, shows that the Kummer value divided by \((y/x)^3\) is a principal unit, hence a cube. No point with \(x=0\) or \(y=0\) is omitted here: the former would square the unit and the latter would require \(3v_q(x)=2t\). Thus the rows at \(A_0\) vanish on \(L_-\); at the primes of \(B_0\) each class of \(L_+\) is locally a cube.

For \(e=1\), every negative local class at three is also a cube. An integral point on \(C_-\) with \(c'=5\bmod9\) has \(y^2=4\bmod9\), by intersecting the squares \(0,1,4,7\) with \(5+\{0,1,-1\}\); thus \(y=\pm2\bmod9\). With \(t=\sqrt{c'}\) and \(\alpha=y-t\), one has \(\alpha^2=\mp4t,\ \alpha^4=-1,\ \alpha^8=1\bmod9\). In the unramified quadratic extension of \(\mathbf Q_3\), a unit \(z\) is a cube precisely when \(z^8=1\bmod9\): Teichmüller units have order dividing eight and the logarithm identifies cubes on \(1+3\mathcal O\) with \(1+9\mathcal O\). For a nonintegral point, (5) gives the quotient \(1\bmod27\), again a cube. These cases include all points other than the identity, since \(c'\) is nonsquare at three. On norm-one units \(w\), \((w^8-1)/3\bmod3\) is additive under multiplication, and has trace zero by \(N(w^8)=1\). This proves
\[
                         \dim L_-\leq b+1-\mathrm{rank}M.               \tag{6}
\]

## 3. Cubic reciprocity on the two quadratic fields

Put \(H=F_+F_-=F_-(\pi)\), \(\pi=\sqrt{-3}\), and choose a global primitive cubic root \(\zeta\in H\). Use the cubic Hilbert symbol with this choice at all places. We use the global product law, functoriality under field isomorphisms, and two elementary consequences of the local Artin map. At a place away from three, two units have trivial symbol, and for \(w\) a unit the exponent of \((z,w)\) is, up to the common convention on reciprocity, \(v(z)\) times the discrete logarithm of \(\bar w^{(Nv-1)/3}\). This follows by adjoining a cube root of a unit, an unramified Kummer extension, and applying Frobenius to its reduction. Also, if \(H_v(\sqrt[3]{u})/H_v\) is unramified and \(w\) a unit, then \((u,w)_v=1\). [Milne, Class Field Theory, III §4 and the reciprocity law and Hilbert product formula in V §5](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

Let \(W_0=W\) if there is no row at three, and otherwise let \(W_0\) be its kernel. For an actual positive class represented by \(\alpha=y-\sqrt c\) and any \(w\in W_0\), we claim that the symbol is trivial at each place of \(H\) over three. When \(e=1\) this follows since \(w\) is already a cube in \(F_{-,3}\). When \(e=0\) we first check the actual permitted coefficients. At \(d=11\), the possible residues of \(c'\) are \(2,5,8\bmod9\), and \(5\) is exactly the case with the extra row. For all other \(d\), three is inert in \(k\); good reduction and the original comparison force \(a_3(E)=a_3(A)=0\) (congruence modulo \(p>37\) and the Hasse bound). At three the original twist is therefore supersingular. On its integral minimal model, \(3\mid b_2\) because \(c_4=b_2^2-24b_4\) vanishes modulo three. The standard integral \(c_6\) formula gives \(27\mid c_6\). Hence
\[
       64\Delta=(c_4/3)^3-27(c_6/27)^2 \equiv \pm1\pmod9 .
\]
Together with (1) and \(d=1\bmod3\), this forces \(B^2=1\bmod9\): \(d^{3+6r}=1\bmod9\), \((B^2)^p\) belongs to the subgroup of order three, and \(p\ne3\). In particular \(c'=1\bmod9\). In all the actual cases with \(e=0\),
\[
                        c'+3\not\equiv 1,-1\pmod 9.                    \tag{7}
\]

At a place of \(H\) over three, the underlying completion of \(F_-\) is unramified or \(\mathbf Q_3\), and adjoining \(\pi\) is ramified quadratic. Choose the sign of the radical so that \(\sqrt c=\pi^3t\), \(t=\sqrt{c'}\in F_-\). If \(v_3(y)\leq0\), then \(\alpha/y\in 1+\pi^3\mathcal O\). If \(v_3(y)>0\), the equation gives \(3\mid x,\ 9\mid y\). Put \(x=3x_1,\ y=9y_1\); it reads \(x_1^3=c'+3y_1^2\). If \(3\nmid y_1\) this contradicts (7), so \(3\mid y_1\). Consequently \(\alpha/(-\pi^3t)\in1+\pi^3\mathcal O\). This latter computation applies to \(y=0\) as well. The cubic extension generated by a cube root of any \(1+\pi^3u\) is unramified or trivial, since after the substitution \(1+\pi Y\) its defining equation reduces to
\[
                   Y^3-\pi Y^2-Y=u.
\]
The residual polynomial is separable, and Hensel lifting over an unramified extension gives a root. As \(w\) is a unit at three, these factors pair trivially. Any \(z\in F_{-,v}^\times\) also pairs trivially with \(w\) in \(H_v\): the nontrivial local automorphism over \(F_{-,v}\) fixes both arguments and inverts \(\zeta\). Finally \(\pi^3\) is a cube. This proves the claim at three without extending a local point through a change of reduction type.

At two the actual class \(\alpha\) is a cube by §2. Over \(B_0\) it is a cube by the inert-pole calculation, regardless of the valuations of \(w\). Away from \(2,3,A_0,B_0\) every valuation of \(\alpha\) is a multiple of three and \(w\) is a unit, so all symbols there are trivial. The archimedean places are complex. It remains to compute the joint contribution of the two primes of \(H\) over each \(q\in A_0\). Choose one place \(v\) and read the corresponding valuation \(n_q=v(\alpha)\bmod3\) of \(F_+\); the extension from the latter completion is unramified. Its residue field in \(H\) is \(\mathbf F_{q^2}\). The automorphism fixing \(F_-\) and inverting \(\zeta\) exchanges \(v\) and the other place, takes \(\alpha\) to \(x^3/\alpha\), and fixes \(w\). It therefore gives the same global root of unity as the symbol at \(v\), with one inversion of the Kummer argument and one inversion of the value. In case \(x=0\) there is no rational positive point since \(c\) is nonsquare. Taking the row's cubic root in the residue field to be the reduction of \(\zeta\), the product formula implies
\[
                     \sum_{q\in A_0}n_q\,M_q(w)=0 \quad(w\in W_0).      \tag{8}
\]
The double occurrence of each symbol is invertible modulo three. Changing the initial choices of row signs simply changes the corresponding valuation coordinate sign.

Write \(r_3\) for the rank of the single row at three, zero when absent. The image of the \(A_0\) rows on \(W_0\) has dimension \(\operatorname{rank}M-r_3\), by projecting the image of the full matrix onto the last row. The injective valuation map of §2 and (8) now give
\[
                   \dim L_+\leq a-\operatorname{rank}M+r_3 .
\]
Combining this with (3) and (6) gives (2), even with \(r_3\) in place of \(e\).

In fact \(r_3=1\) whenever \(e=1\). Apply the same product law to the pair \((\epsilon,w_2)\). Outside two and three both are units. At two the field \(F_+\) is unramified quadratic and \(F_-\) splits, so there are two places in \(H\), each with residue field \(\mathbf F_4\). At each the tame symbol is nontrivial, because \(\epsilon\) has nontrivial residue and \(v(w_2)=\pm h\) is prime to three. The automorphism over \(F_+\) exchanges these places, inverts \(w_2\) and inverts \(\zeta\); their symbol values are equal. Their product is nontrivial, so at least one place above three has nontrivial symbol. In particular \(w_2\) is not a local cube at three and the stated row is nonzero. When \(a=b=0\), \(e=1\) would consequently give a nonsingular one-by-one matrix in contradiction to (2). For \(e=0,\ a=1,\ b=0\), (2) directly requires the sole cubic residue test to vanish.

## 4. Support parameters and independence of the tests

Here is a separate check that the matrix can impose a condition at arbitrarily many support primes. It constructs parameters satisfying the listed elementary residue and CM splitting conditions; it does not construct an exceptional elliptic curve.

Fix a qualifying pair \(d,p\), and take the branch \(e=0\). Given \(b\geq0\), choose \(b\) distinct primes of the type \(B_0\), all \(-1\bmod9\), splitting completely in the field generated by \(A[2p]\) for the chosen normalized CM reference. These simultaneous conditions are possible: the division field is Galois and unramified at three by good reduction, while every nontrivial subfield of \(\mathbf Q(\zeta_9)\) ramifies there. Complete splitting gives \(q=1\bmod p\) by the Weil pairing and splits \(k\) (already the quadratic subfield of the two-division field). Choose primes away from \(6pd\). These choices satisfy the genuine companion scalar restriction at the split CM poles.

Let \(L/H\) adjoin cube roots of all \(b+1\) of the \(w_\ell\) attached to these primes and to two. They are linearly independent even in \(H^\times/H^{\times3}\) by their disjoint pairs of nonzero valuations modulo three (the extension from \(F_-\) has degree at most two). Thus the Kummer group \(V=\mathrm{Gal}(L/H)\) has dimension \(b+1\). The field \(L\) is Galois over \(\mathbf Q\), since \(w_\ell\) is sent either to itself or its inverse and the roots of unity belong to \(H\). Conjugation on \(V\) by \(\mathrm{Gal}(H/\mathbf Q)\) is the product of the characters of \(F_-\) and \(\mathbf Q(\zeta_3)\), namely the character of \(F_+\); this follows by evaluating on each chosen radical. An element acting as minus one on \(V\) shows that the commutator subgroup contains \(V\), and \(H/\mathbf Q\) is abelian. Hence every abelian subfield of \(L/\mathbf Q\) is in \(H\).

Take an abelian compositum containing \(H,\mathbf Q(\zeta_{9pd})\). Prescribe a prime's congruences \(q=-1\bmod9p\) and a nonsquare residue modulo \(d\). By quadratic reciprocity \(\chi_k(q)=-1,\ (p/q)=1\); its action on \(H\) is complex conjugation \(j\) (nontrivial on both imaginary quadratic subfields). The restrictions are compatible, for instance one can take just \(\mathbf Q(\zeta_{9pd})\): it contains the two imaginary quadratic fields by their fundamental discriminants. Fix the complex-conjugation lift in \(\mathrm{Gal}(L/\mathbf Q)\). It centralizes \(V\), so lifts \(jv\) have squares \(v^2\) for arbitrary \(v\in V\). The two prescribed Frobenius actions can be combined because the intersection of the fields is \(H\). Chebotarev now supplies distinct rational primes of type \(A_0\) with any specified rows, up to a row sign: the Frobenius in the quadratic residue extension at such a prime acts on each cubic radical by its \((q^2-1)/3\) power residue symbol, and is the square of a rational Frobenius. Conjugacy changes all entries only by a common sign. Choose \(a=b+1\) rows forming a basis; the resulting \(M\) is nonsingular. With \(B\) the product of all these primes, \(B^2=1\bmod9\), so \(c'=1\bmod9\) for \(d\ne11\) and \(8\bmod9\) for \(d=11\), as required for \(e=0\). All active exponents \(v_q(B)\) in this check equal one.

For concreteness a pair meeting the field tests in this parameter construction is \(d=11,\ p=1613\). Trial division up to \(40\) proves primality, \(1613=5\bmod24\), and \((1613/11)=(7/11)=-1\). The element \((1615+7\sqrt{53229})/2\) has norm one since \(1615^2-49\cdot53229=4\); its odd radical coefficient makes the residue nonrational and nonidentity over two. The class number of discriminant \(-17743=-11\cdot1613\) is \(58\). The following exact enumeration counts reduced primitive positive binary quadratic forms, including the standard boundary convention to count inverse classes correctly:
```python
from math import gcd, isqrt

D = -17743
forms = []
for a in range(1, isqrt((-D) // 3) + 1):
    for b in range(-a, a + 1):
        n = b * b - D
        if n % (4 * a):
            continue
        c = n // (4 * a)
        if c < a or (b < 0 and (abs(b) == a or a == c)):
            continue
        if gcd(a, gcd(b, c)) == 1:
            forms.append((a, b, c))
assert len(forms) == 58
```
This is one certificate for the unit and ordinary-class hypotheses. The exclusion (2) concerns each original \(p\) and its entire actual contact support and is independent of the certificate. For \(d=11\), the local ordinary condition at three alone does not force \(B^2=1\bmod9\): good models \(y^2=x^3+x^2+s\) with \(s=2\bmod3\) have trace \(1\) at three and discriminant \(-16s(4+27s)\), whose reductions exhaust \(1,4,7\bmod9\). No claim of an original global curve follows from this local check.


## 5. Primary-source and arithmetic audit

The rank identity used in (3) is the case \(D\notin\{1,-3\}\) of Cohen–Pazuki, Proposition 2.2. Proposition 1.4 identifies the Kummer kernel and the two dual maps. These conditions hold for both \(F_\pm\) here; no extra factor from rational three-torsion is suppressed. The precise inequality \(r_3(F_+)\le r_3(F_-)\) used in the class-group step also has a primary proof in [Mantilla-Soler, *Integral trace forms associated to cubic extensions*, Corollary 6.9](https://arxiv.org/pdf/1104.4598). It applies to the positive fundamental discriminant \(3pd\); its mirror field is \(\mathbf Q(\sqrt{-9pd})=F_-\).

For the single arithmetic certificate of §4, root independently obtained
\[
 p=1613,\quad p\bmod24=5,\quad p\bmod11=7,\quad
 \{x^2\bmod11:x\ne0\}=\{1,3,4,5,9\},
\]
\[
 1615^2-49\cdot53229=4,\qquad h(-17743)=58.
\]
Writing \(\omega=(1+\sqrt{53229})/2\), the displayed unit is \(804+7\omega\). Since \(53229=5\bmod8\), its image modulo two is \(\omega\) in \(\mathbf F_4^\times\), different from one. Trial division through \(\lfloor\sqrt{1613}\rfloor=40\) and the complete reduced-form enumeration in §4 verify the remaining assertions. This certificate serves only to show that the field hypotheses are consistent; the theorem and its support quantifiers do not depend on enumerating exceptional primes.

The statement is deliberately a constraint on an actual original prime and its actual support. It does not infer an exceptional elliptic curve from the Chebotarev parameter construction, and does not assume that a three-isogeny class of an infinite-order point is automatically nonzero. Positive rank of the specified original neighbor, the exact rank identity, and the two simultaneous localization bounds are the three inputs to (2).
