# The two oriented contacts with the actual CM reference and their common norm conditions

Let \(E/\mathbf Q\) be non-CM and suppose that for an actual exceptional prime \(p>37\) one has
\[
 k=K_p=\mathbf Q(\sqrt{j(E)-1728})=\mathbf Q(\sqrt{-d}),\quad
 d=11,19,43,67,163,\qquad E[2p]\simeq A[2p]
\]
for a rational elliptic curve \(A\) with CM by \(\mathcal O_k\). The isomorphism concerns the actual linear representations. Use the fixed common quadratic twist with \(A\) good outside \(d\), with discriminant \(-d^3\), and \(E\) good outside \(d\) and its multiplicative poles. Write \(c_4,c_6,\Delta\) for invariants of the normalized minimal \(E\), and \(a,b\) for \(c_4(A),c_6(A)\) in this model. Both \(a,b\) are nonzero. The reference has neither \(j=0\) nor \(j=1728\).

There is at least one pole. Put \(n_q=-v_q(j(E))\) at the poles and
\[
 N=\gcd_{q\ {\rm pole}}n_q .
\]
We use [the exact simultaneous level](./R2119-the-exact-largest-simultaneous-cm-level-in-the-five-fields.md), including its first displayed theorem and §1. In this normalization \(E[N]\simeq A[N]\), every prime dividing \(N\) is inert in \(k\), and every odd \(r\mid N\) is distinct from \(d\) and is a good supersingular prime of both curves. This includes the assertion about 3 when \(3\mid N\). In the row \(d=11\), 3 splits and therefore does not divide \(N\). Also \(2p\mid N\).

Choose the original \(m=p\), or an assigned odd product of the original prime powers above 37 with \(2m\mid N\), and put
\[
 B=\prod_{q\ {\rm pole}}q^{n_q/(2m)},\quad
 \Delta=-d^{3+6h}B^{2m},\quad h\in\{0,1\},\quad
 w=d^{3h}B^m,\qquad D=d^h B.
\]
These are the invariant and normalization formulas of [the ramified character in the five fields](./R2119-the-ramified-character-of-the-actual-three-lines-in-the-five-fields.md). They also hold when \(B\) is a cube, directly by the minimal valuations 3 or 9 at \(d\), zero at other good primes and \(n_q\) at each multiplicative pole, with the given negative discriminant sign. Neither 2 nor 3 nor \(d\) divides \(B\). The integer \(w\) is positive and its rational squareclass is \(D\). In fact \(w=\sqrt{\Delta/\Delta_A}\) is independent of the choice of an assigned odd \(m\).

Form the two actual nonzero integers
\[
 C_\varepsilon=c_6-\varepsilon w b\quad(\varepsilon=+1,-1),\qquad
 U=C_+C_-=c_6^2-w^2b^2=c_4^3-w^2a^3.                                     \tag{1}
\]
Indeed the invariant identity on both curves gives the last equality. If either integer were zero this would give \(j(E)=j(A)\), contrary to non-CM. Define a rational Brauer class by the two indicated quaternion algebras, and let \(H\) denote its restriction to \(k\):
\[
 H_{\mathbf Q}=(C_+,D)+(C_-,-D)\in\operatorname{Br}(\mathbf Q)[2],\qquad
 H=\operatorname{res}_{k/\mathbf Q}H_{\mathbf Q}.                            \tag{2}
\]
These symbols are unchanged by square factors in their entries. Write \(b_2=v_2(N)\ge1\), and set
\[
             L=\begin{cases}N,&b_2\ge2,\\ N/2,&b_2=1.\end{cases}
\]
The factor at two in \(L\) uses the full linear comparison.

## The restriction at each oriented contact

Let \(s\ge5\) split in \(k\), with \(s\nmid dB\), and \(s\mid C_\varepsilon\). Then \(s\nmid ab\), it divides only one of \(C_+,C_-\), and the reductions of \(E,A\) at \(s\) are related by the quadratic twist of character \((\varepsilon D/s)\). In particular, if this symbol is negative then
\[
 a_s(A)=Lz\ne0,\qquad
 4s=L^2z^2+d v^2,\quad v\in\mathbf Z\setminus\{0\},\qquad
             \left(\frac{-s}r\right)=-1\quad\hbox{for every odd } r\mid N . \tag{3}
\]
Both terms in the indicated norm form belong to the one actual ordinary CM Frobenius. Consequently \(s>L^2/4\). When \(4\mid N\) one also has \(s\equiv3\bmod4\), and when \(8\mid N\) one has \(s\equiv3\bmod8\).

To check the fixed reference primes, a good ordinary reduction of \(A\) has endomorphism algebra \(k\). At \(s>3\) with \(s\mid a\) its reduced \(j=0\) would give the different embedded quadratic algebra \(\mathbf Q(\sqrt{-3})\). If \(s\mid b\) its \(j=1728\) gives \(\mathbf Q(i)\) instead. Neither is \(k\). Thus any \(s>3\), \(s\nmid d\) dividing \(ab\) is supersingular and inert in \(k\). This accounts for all primes of the fixed coefficients without enumerating individual factorizations. The difference \(C_--C_+=2wb\) proves that only one contact can occur at the stated split \(s\).

At such an \(s\), \(c_6=\varepsilon wb\bmod s\), whence
\[
             (c_4/a)^3=w^2\bmod s.
\]
In \(\mathbf F_s^\times\) take \(u=w/(c_4/a)\). Then \(u^2=c_4/a\), \(u^3=w\) exactly in that field. The ratio of the two \(c_6\)'s is \((\varepsilon u)^3\) and that of the two \(c_4\)'s is \((\varepsilon u)^2\). Short equations at \(s>3\) now identify the reduced \(E\) as the quadratic twist by \(\varepsilon u\) of the reduced \(A\). Since \(u^3=w\) and \(w\) has squareclass \(D\), this is the stated character. In particular any such \(s\) has a cube root of \(B\) in its residue field since \(3\nmid 2m\) and \(w^2=d^{6h}B^{2m}\) is a cube there.

When the sign is negative, the Frobenius matrix on \(A[N]\) is conjugate to its negative. Here \(s\nmid N\) since \(s\) splits in \(k\) whereas all prime divisors of \(N\) are inert. For odd \(r^a\Vert N\), comparing traces gives \(r^a\mid a_s(A)\). To treat two, assume \(b_2\ge2\). A trace comparison first makes the trace even. The ordinary CM Frobenius acts by an element of the unramified order \(\mathcal O_k\otimes\mathbf Z_2\) on \(T_2A\), free of rank one over that order. The only unit of its residue algebra \(\mathbf F_4\) of trace zero to \(\mathbf F_2\) is 1. Thus a matrix \(P\) of Frobenius has \(P=I+2Z\) for \(Z\) integral. A conjugacy \(P\sim-P\bmod2^{b_2}\) gives \(Z\sim-I-Z\bmod2^{b_2-1}\). Equality of determinants gives
\[
                1+\operatorname{tr}Z=0\bmod2^{b_2-1},
   \qquad \operatorname{tr}P=2(1+\operatorname{tr}Z)=0\bmod2^{b_2}.
\]
No such extra claim is needed at level two alone.

Write the ordinary Frobenius in the maximal order as \(\pi_s=(a_s(A)+v\sqrt{-d})/2\), with \(N_{k/\mathbf Q}\pi_s=s\). Its trace is nonzero because it is ordinary. Its coefficient \(v\) is nonzero since a rational algebraic integer cannot have norm a rational prime. At each odd \(r\mid N\) the element \(\pi_s\) modulo \(r\) is nonzero of trace zero in \(\mathbf F_{r^2}\). It satisfies \(\pi_s^2=-s\bmod r\) and is not in \(\mathbf F_r\), proving the last assertion of (3). If \(4\mid N\), write \(s=(a_s(A)/2)^2+d(v/2)^2\). The first squared argument is even and \(v/2\) is odd, hence \(s=d=3\bmod4\). For \(8\mid N\) the first squared argument is divisible by four and \(s=d=3\bmod8\). This proves (3) for the complete level.

## Ramification and the quadratic norm equations

Every ramified place of \(H/k\) is over a rational prime \(s\) satisfying the negative-sign case of (3). More exactly, at \(s\ge5\) split in \(k\) outside \(dB\), \(H\) is ramified at the two places above \(s\) precisely when \(s\) divides its one contact \(C_\varepsilon\) to odd order and \((\varepsilon D/s)=-1\). If \(s\) divides neither, both local symbols are trivial.

Here are the other places. Any prime inert or ramified in \(k\) has even local extension degree over \(\mathbf Q\), so it kills the invariant of any rational quaternion product. In particular this treats 2, which is inert in all five rows, the ramified prime \(d\), and every prime dividing \(N\). There is no real place of \(k\). At a true pole \(q\mid B\), the normalized curve is multiplicative and \(q>3\), so \(c_6\) is a unit and \(C_+,C_-\) are the same unit \(c_6\) modulo \(q\). Locally
\[
 (C_+,D)+(C_-,-D)=(C_+C_-,D)+(C_-,-1)=0 .
\]
The first product has a square first entry by odd-residue Hensel lifting, and the second symbol has two unit entries. All denominators of the normalized comparison used to obtain (1) are covered by this pole calculation.

At 3 in the four rows \(d>11\), \(k\) is inert. In the row \(d=11\), both actual curves are good ordinary at 3 and their integer traces there agree. Indeed their \(p\)-torsion traces agree, and \(p>37\) exceeds the Hasse interval length. For a good integral equation over \(\mathbf F_3\) one has \(a_3\equiv b_2^{\rm W}\equiv-c_6\bmod3\), where \(b_2^{\rm W}=a_1^2+4a_2\) is the Weierstrass invariant. One can verify the trace formula by completing the square, writing \(y^2=f(x)=x^3+(b_2^{\rm W}/4)x^2+\cdots\) and summing \(f(x)\bmod3\) over the residue field. Thus \(c_6\equiv b\bmod3\) is nonzero. If \(3\mid C_\varepsilon\), its condition is \(\varepsilon w\equiv1\bmod3\). This makes \(\varepsilon D\) a local square since \(w/D\) is a square unit. The other contact is a unit and gives a trivial symbol. If neither vanishes both entries of each symbol are units. This completes the local analysis including 3. At every other odd place where both entries are units the Hilbert symbol is trivial.

The following conditions concern the rational primes under the ramification of \(H\).

* If an odd \(r\mid N\) satisfies \(r=1\bmod4\), every such \(s\) is inert in \(\mathbf Q(\sqrt r)\), so \(H\) splits over \(k(\sqrt r)\).
* If an odd \(r\mid N\) satisfies \(r=3\bmod4\), every such \(s\) splits in \(\mathbf Q(\sqrt{-r})\). More generally \(s\bmod r\) is a square, so its order in \((\mathbf Z/r^j)^\times\) is odd for every \(j\ge1\). Any nonzero local invariant of \(H\) survives at every place over it in \(k(\mu_{r^j})\).
* If \(4\mid N\), all such \(s\) are inert in \(\mathbf Q(i)\), so \(H\) splits over \(k(i)\). If \(8\mid N\), they are also inert in \(\mathbf Q(\sqrt2)\), and \(H\) splits over \(k(\sqrt2)\).

Indeed the first two claims follow by quadratic reciprocity or the description of the quadratic subfield of \(\mathbf Q(\mu_r)\). The last one follows from the last part of (3). Local invariants multiply by local extension degree. A global two-torsion class with all its local invariants zero is split by the Brauer local-global theorem. Conversely if several primes \(r=3\bmod4\) divide \(N\), the residue extensions of the ramified \(s\)'s at every finite level of their simultaneous cyclotomic tower are unramified with odd residue degrees. Thus \(H\) splits over that whole tower if and only if it already splits over \(k\). This last statement includes the possibility \(H=0\).

In any displayed splitting field \(K\) the individual \(C_\varepsilon\) is a sum of two squares over \(K(\sqrt{-\varepsilon D})\), with the split quadratic algebra convention if \(i\) is already present. Indeed the opposite quaternion class dies over that field, while \(\varepsilon D\) acquires squareclass \(-1\). Over \(K(i)\), \(U\) is a norm from the quadratic algebra obtained by adjoining \(\sqrt D\), since the restriction of (2) becomes \((U,D)=0\). When \(4\mid N\), \(B\) is already a square because every \(n_q/(2m)\) is even. Thus \(D\) has the squareclass \((-1)^h\) over \(k\), and in fact
\[
                      H=(C_{-(-1)^h},-1)\quad\text{over }k.
\]
In this range the splitting over \(k(i)\) is automatic from the squareclass and gives no extra quadratic norm restriction. At \(8\mid N\), however, (3) rules out **every** prime \(s=7\bmod8\) split in \(k\) from dividing \(C_{-(-1)^h}\), including to even order. At a true pole this contact is a unit, and all other such primes are covered by the oriented twist calculation. The splitting over \(k(\sqrt2)\) gives a sum of two squares for \(C_{-(-1)^h}\) over this fixed field, which does not contain \(i\).

There is also a single cubic and quadratic norm for the same \(U\). If \(B\) is a noncube, \(W=\mathbf Q(t)\), \(t^3=B\), is cubic, and
\[
  U=N_{W/\mathbf Q}\big(c_4-d^{2h}t^{2m}a\big).
\]
This follows by taking the three conjugates and using \(3\nmid2m\). Each splitting field \(K\) displayed above can be taken quadratic over \(k\). Thus \(K(i)\) is a multiquadratic field over \(\mathbf Q\) and the cubic stays a field there. When \(D\) is nonsquare in \(K(i)\), let \(V=K(i,\sqrt D)\), let \(\beta\in V\) have norm \(U\) to \(K(i)\), and put \(\alpha=c_4-d^{2h}t^{2m}a\). The two field degrees two and three are coprime. Therefore
\[
 N_{VW/K(i)}(\beta/\alpha)=U^3/U^2=U .
\]
If \(D\) becomes a square, only the cubic norm is needed. In particular, when \(2\Vert N\) at least one true pole has odd valuation in \(B\), and that odd prime is distinct from \(d\) and every \(r\mid N\). It follows that \(D\) is nonsquare in \(k(i,\sqrt r)\), which is unramified at that pole. If also \(3\nmid N\), \(B\) is a noncube. Thus for any \(r=1\bmod4\) dividing this \(N\), the norm just obtained genuinely has degree six over \(k(i,\sqrt r)\). These norm conditions apply to the actual two original contacts. No class-number vanishing or nonvanishing of (2) is assumed, and these local and global constraints give no absolute bound for all original exceptional primes.

## The exact Frobenius at an oppositely twisted contact

The restriction in (3) has an integral class-field form. Keep \(L=N\) when \(4\mid N\) and \(L=N/2\) otherwise. Let
\[
 P_L=k(\mathbf P A[L])=k(\mathbf P E[L]),\qquad
 \tau=[\sqrt{-d}]\in
        (\mathcal O_k/L\mathcal O_k)^\times/(\mathbf Z/L)^\times .
\]
The projective fields mean the fixed fields of the kernel after quotient by **all unit scalars**. The two fields are equal because of the true linear comparison. The class \(\tau\) belongs to the Galois group of \(P_L/k\), has order exactly two, and is independent of the contact prime and the sign of the orientation. At either prime above every split \(s\) in the negative-sign case of (3) the Frobenius in \(P_L/k\) is exactly \(\tau\). This includes every order of divisibility of \(C_\varepsilon\) by \(s\).

For the group identification, the class number of \(k\) is one, the endomorphism order is maximal and \(\mathcal O_k^\times=\{\pm1\}\). Bourdon and Clark, [*Torsion points and Galois representations on CM elliptic curves*, Theorem 4.1(b)](https://arxiv.org/pdf/1612.03229#page=10), identify the projective field over the ring class field of the endomorphism order with the ring class field of conductor \(L\) in this case. The standard ideal sequence for the order \(\mathbf Z+L\mathcal O_k\) gives its class group as the indicated quotient of residue units: every ideal prime to \(L\) extends to a principal ideal of \(\mathcal O_k\), and its generator represents zero exactly when it is congruent to a rational unit modulo \(L\), up to a unit of \(\mathcal O_k\). These units are rational. Equivalently the projective action is a subgroup of that same finite quotient because \(A[L]\) is free of rank one over \(\mathcal O_k/L\mathcal O_k\), and the equality of the degrees just proved gives the whole quotient, without choosing generators of ray class groups. In particular
\[
        [P_L:k]=L\prod_{\ell\mid L}(1+1/\ell).
\]
This follows by taking the quotient of the unit cardinalities for each inert \(\ell^a\Vert L\), including 2 when it occurs. The class \(\tau\) has square one and is nontrivial modulo the original odd \(p\mid L\) since \(p\) is inert in \(k\).

Write the ordinary Frobenius at \(s\) as \(\pi=(a_s+v\sqrt{-d})/2\). For every odd \(\ell^a\Vert L\), (3) shows that \(\pi\) is a unit scalar times \(\sqrt{-d}\bmod\ell^a\). When \(2^b\Vert L\) one has \(b\ge2\), \(2^b\mid a_s\), and \(v/2\) is odd. Because \(\sqrt{-d}\equiv1\bmod2\mathcal O_k\) on the basis \(1,(1+\sqrt{-d})/2\), one has
\[
       \pi\equiv (a_s/2+v/2)\sqrt{-d}\pmod{2^b\mathcal O_k}.
\]
The coefficient is odd. The Chinese remainder theorem yields a single unit scalar modulo \(L\). Complex conjugation takes this projective class to itself, so the two primes above \(s\) give the same Frobenius. The conclusion holds with either geometric or arithmetic Frobenius convention because the class is an involution.

It follows for every intermediate field \(k\subseteq F\subseteq P_L\) that, if \(H\ne0\),
\[
             H|_F=0 \quad\Longleftrightarrow\quad
                        \tau\notin\operatorname{Gal}(P_L/F).               \tag{4}
\]
Indeed every ramified place of \(H\) is unramified in \(P_L/k\) and has this very Frobenius. All these places split completely in \(F\) when the image of \(\tau\) is trivial. Otherwise all their residue degrees in \(F/k\) are two. Local invariants and the global Brauer theorem give (4). In particular \(H\) retains every one of its nonzero invariants over \(P_L^{\langle\tau\rangle}\), while the last quadratic step to \(P_L\) kills all of them.

For instance in the cube subfamily with \(3\mid N\), \(d\ne11\) and \(P_3=k(\mathbf P A[3])\) is a **fixed** cyclic quartic extension of \(k\), independent of the original \(p\). Its cyclic group is \(\mathbf F_9^\times/\mathbf F_3^\times\). Its quadratic subfield is \(k(\sqrt{-3})\) because the nontrivial determinant modulo three factors through this projective group. At every ramified place of \(H\) the image in \(P_3/k\) is the unique involution, by the same calculation modulo three. Hence \(H\) persists over \(k(\sqrt{-3})\) if nonzero and vanishes over \(P_3\). Now \(U\) is a norm from \(P_3(i,\sqrt D)\) to the fixed \(P_3(i)\), even when every original exceptional prime is \(3\bmod4\). If \(2\Vert N\) this quadratic extension is genuine: some true pole has odd exponent in \(B\), and is unramified in \(P_3(i)\), which ramifies over \(\mathbf Q\) only at \(2,3,d\). This fixed-three conclusion is a consequence of an actual three-module comparison and, in particular, applies already to the earlier four rank-one families reconstructed with their true level-six markings. It does not eliminate those marked families. The full conductor \(L\) and its one specified Frobenius in (4) use the original large-prime level as well.


## Verification record

The final 17706-character source is immutable Git blob `91dfb1cbd02eb73077487f7aacd5800b85b5cf71`; its first 12831 characters equal the preceding corrected source `a2165400ceaae1ffb2f70b6af33afab489b8f063`. Root and height independently read the oriented local comparison, the full factor at two, all exceptional places of the rational quaternion product, and the projective Frobenius extension. Root directly checked Bourdon–Clark, arXiv:1612.03229v4, Theorem 4.1(b) and its degree comparison; the hypotheses are maximal order, class number one, and discriminant different from $-3,-4$. The automatic split algebra at $4\mid N$ is stated explicitly, while the $8\mid N$ condition and the indicated genuine quadratic/sixth-degree norms retain their stated content. The assertion about a nonzero Brauer class and every intermediate projective field includes its nonzero hypothesis. The fixed level-three conclusion already applies to genuinely marked level-six families and is not used to claim their elimination.
