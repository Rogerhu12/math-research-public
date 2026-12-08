# A rational two-isogeny at every original pole and mandatory contacts in the residual conductor

**Status and scope.** Proven for the rational two-isogenous auxiliary curve constructed from each actual original five-field record. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC. Source 6146448d759a00845c3a6d2297951e241ca178da was read in full by root and independently by height; root directly checked Lemos Theorem 1.1 and the exact weight-two level-lowering formula in Bennett–Mihăilescu–Siksek Theorem 8. The five cubic identities were independently verified coefficient by coefficient. The fixed-support consequences state their dependence on the allowed residual-conductor primes explicitly.

Fix an original five-field record. Thus $d=11,19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, $\mathcal A=\mathcal A_d$ is the fixed rational CM curve of maximal order of $k$, and $E/\mathbf Q$ is the actual non-CM curve. We take the normalization and simultaneous comparison $E[N]\simeq\mathcal A[N]$ of the formal five-field papers, with $N$ the even gcd of all pole orders. We test any original exceptional $p>37$ with $p^h\mid N$. Write $P=p^h$ and $J=j(E)$, $j_d=j(\mathcal A)=(8A)^3$. Representatives of the original simultaneous quadratic twist can be chosen good outside $2,3,d$ and the true poles as in the bare-cubic reconstruction. Good reduction at the split primes below can alternatively be checked on that reconstructed representative. Let

$$

 U=AX+BZ,\quad Q=U^2+dZ^2,\quad c=\gcd(U-Z,2Z),\quad
 \xi=(U+Z\sqrt{-d})/c,\quad T=\operatorname{Tr}\xi,\quad
 I=2Z/c,\quad V=\operatorname N\xi=Q/c^2.

$$

Here $V=Q^*$ in the preceding sources. In the primitive $(X,Z)$ coordinates the original poles are the divisors of $|G_d(X,Z)|=Y^{N/2}>1$, the cubics and their coefficients being exactly those in [the bare-cubic converse](R2119-five-bare-binary-cubic-perfect-powers-and-the-original-cm-comparison-in-both-directions.md). In particular $N\ge82$, $r\equiv\chi_k(r)\bmod N$ for every original pole $r$, and no pole divides $6d$. [The index-factor normalization](R2119-coupled-power-residues-at-all-primes-of-the-original-quadratic-factor.md) shows that $V>1$ is odd, $d\nmid V$, $(I,V)=1$, $T\ne0$, and

$$

                              T^2+dI^2=4V .

$$

The same assertions have elementary proofs in [the signature-equation supplement](R2119-a-nondivisible-valuation-on-two-mandatory-contact-factors.md).

Define a single rational curve from this original pair,

$$

                   B_\xi:\ y^2=x^3-Tx^2+Vx.

$$

Define the squarefree *odd* integer

$$

                D_m=\prod_{\substack{\ell\ {\rm odd}\\
                       m\nmid v_\ell(dI^2 V^2)}}\ell
                \qquad(m=p\text{ or }P).

$$

A valuation of zero never contributes. Thus at $d$ the tested exponent is $1+2v_d(I)$, at another odd divisor of $I$ or $V$ it is twice its actual exponent, and no prime outside those sets occurs. The conclusion concerns a primality test on multiplicities, with no condition on the number or total size of primes of divisible multiplicity.

1. At every original pole $r$ the curve $B_\xi$ has good reduction and

$$

                         v_r(j(B_\xi)-j_d)=v_r(G_d(X,Z)).
                                                                    \tag{1}

$$

At an inert pole $a_r(B_\xi)=0$. At a split pole the actual Frobenius on $B_\xi[P]$ is $+1$ or $-1$ as a matrix. The residual image on $B_\xi[p]$ is the entire ${\rm GL}_2(\mathbf F_p)$, for every $p>37$.

2. Put $q_d=(d+9)/4$, in order $5,7,13,19,43$. This particular prime always divides $IV$. If $q_d\nmid D_p$, then, with $L=256D_p$,

$$

                  p \le (q_d+1+2\sqrt{q_d})^{\max(1,\dim S_2(\Gamma_0(L)))}
                                                                    \tag{2}

$$

whenever $p\nmid D_p$. When $p\mid D_p$ one already has $p\le D_p$. Consequently for all the original records,

$$

 q_d\mid D_p\quad\text{or}\quad
          \log p \ll D_p\prod_{\ell\mid D_p}(1+\ell^{-1}),             \tag{3}

$$

with an effective absolute constant. More generally the same single eigenform and coefficient prime in the proof test every odd ordinary split $q>3$ with $4q=t^2+d$, $t$ odd, $4\sqrt q<p$, $q\ne d$. Each such $q$ divides $IV$; unless it divides $D_p$, it gives (2) with that $q$. For the multi-prime statement it is enough to take $p\nmid D_p$. In fact $q\ne p$ automatically since $p$ is inert in $k$.

For a finite set $S$ of odd primes missing even one of these fixed probes, this gives an effective bound depending only on $d$ and $S$ for the original $p for which *all multiplicities outside $S$ in $dI^2V^2$ are divisible by $p$*. For a general fixed $q$ as above the finitely many $p$ with $p\le4\sqrt q$ can simply be included in the resulting bound. Primes of $I,V$ outside $S$ may occur in unbounded number, with unbounded norm and unbounded multiplicity. The condition $D_p\mid\prod_{\ell\in S}\ell$ imposes no restriction on the support of the original $Y$.

3. Even before elimination, the same $B_\xi[p]$ belongs to a fixed finite list of cuspidal weight-two residual representations once the container for $D_p$ is given and $p$ omitted from it. The underlying characteristic-zero newforms form a finite list depending only on that container, independent of $p,X,Z,Y$. For large $p$ relative to the container it can be replaced by a finite list of non-CM rational elliptic curves with rational two-torsion. Whichever residual representation occurs must satisfy all the conditions in (1) at once. All the actual $P$-power representations $B_\xi[P]$ also lie in a finite effective list for specified $P,D_P$ by a separate argument, without invoking level lowering modulo $P$.

## 1. Discriminant and the complementary cubic

The roots besides zero in this rational model are $\xi,\bar\xi$. Its rational point $(0,0)$ has order two, and

$$

 \Delta_B=-16d I^2 V^2,\qquad c_{4,B}=16(T^2-3V),\qquad
 j(B_\xi)=-64\,\frac{(U^2-3dZ^2)^3}{dZ^2Q^2}.

$$

All of these identities use the displayed integral model. At any odd $\ell\mid V$, $T$ is a unit by $T^2+dI^2=4V$ and the coprimalities. At an odd $\ell\mid dI$, $T^2-3V\equiv V\not\equiv0\bmod\ell$. Thus the model is minimal and multiplicative at all odd divisors of $dIV$, with the indicated discriminant valuation, including at three; it is good at all other odd primes. Any odd divisor of $V>1$ gives a pole of $j(B_\xi)$, so $B_\xi$ is non-CM, since CM invariants are algebraic integers. At two we use the universal conductor exponent bound $v_2(N_B)\le8$ for elliptic curves over $\mathbf Q$. Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Theorem 1.1, now gives full image on $B_\xi[p]$ for every $p>37$. [Lemos, arXiv:1702.01985v2, pp. 1–2](https://arxiv.org/pdf/1702.01985).

Write $D_0=4aA-3B$ with $a=-1,0,0,0,0$, and $M=U(U^2+9dZ^2)$. The explicit cubic identity in [the pole-unit theorem](R2119-fixed-cubic-units-and-full-power-residue-tests-at-every-original-pole.md) and the five coefficients give

$$

 A^3G=M+D_0ZQ,\quad A^3\widetilde G=M-D_0ZQ,\quad
 D_0^2=d(27-8A^3).

$$

The complementary form $\widetilde G$ is rational homogeneous of degree three. Multiplying the two identities and using

$$

        U^2(U^2+9dZ^2)^2-(U^2-3dZ^2)^3=27d Z^2Q^2

$$

gives the exact rational equality

$$

             j(B_\xi)-j_d=\frac{-64 A^6G\widetilde G}{dZ^2Q^2}.       \tag{4}

$$

For completeness the factorizations of $A,D_0$ are as follows, with negative signs suppressed.

$$

\begin{array}{c|cc}
d&|A|&|D_0|\\\hline
11&2^2&7\cdot11\\
19&2^2\cdot3&3^3\cdot19\\
43&2^3\cdot3\cdot5&3^4\cdot7\cdot43\\
67&2^2\cdot3\cdot5\cdot11&3^3\cdot7\cdot31\cdot67\\
163&2^3\cdot3\cdot5\cdot23\cdot29&
3^3\cdot7\cdot11\cdot19\cdot127\cdot163 .
\end{array}

$$

A true $r$ exceeds $31$ and differs from $d$; $127$ also cannot occur since both $126$ and $128$ have no prime divisor $>37$, whereas $p\mid r-\chi_k(r)$. Therefore $r\nmid 2dAD_0$. Also $r\nmid Z$ since $G$ is monic in $X$ and $(X,Z)=1$. If $r\mid Q$ then $U^2=-dZ^2\ne0$ there and $M=8dUZ^2\ne0$, contradicting $r\mid G$. Thus $r\nmid ZQ$, and $\widetilde G-G=-2D_0ZQ/A^3$ is an $r$-unit. Formula (4) proves (1), and the integral discriminant proves good reduction at every such $r$.

For inert $r$ the common reduced geometric invariant is supersingular by CM reduction, independent of whether the special invariant has extra automorphisms. A supersingular elliptic curve over $\mathbf F_r,\ r\ge5$ has trace divisible by $r$, hence zero by Hasse. The determinant is $r\equiv-1\bmod P$; its Frobenius on $B_\xi[P]$ is conjugate to ${\rm diag}(1,-1)$. Indeed the characteristic polynomial has these distinct roots modulo $p$, and the two projectors over $\mathbf Z/P$ split the rank-two module into two free lines. For split $r$ the reduction is ordinary and its rational endomorphism algebra over the algebraic closure is $k$. Thus its geometric invariant is neither zero nor 1728: otherwise the automorphisms would embed $\mathbf Q(\sqrt{-3})$ or $\mathbf Q(i)$ in this distinct quadratic field. The two $\mathbf F_r$-models of this common geometric invariant differ by at most a quadratic twist. On $\mathcal A[P]$ the true split-pole Frobenius is a scalar $\pm1$ from the simultaneous original Tate comparison (as already used in the pole-unit theorem). Equivalently, in the original $E[P]$ its eigenvalue pair is $\{\epsilon r,\epsilon\}$ in Tate coordinates with $r\equiv1\bmod N$; inside the unramified CM Cartan the original Tate primitive eigenline furnishes a primitive eigenvector of that eigenvalue. A primitive vector in the unramified quadratic ring modulo $P$ is a unit, so a Cartan multiplication with that primitive eigenvector equals the scalar, including its full depth. On $B_\xi[P]$ the sign can change under the quadratic twist and the scalar conclusion persists.

## 2. A specific necessary bad prime of the two-isogenous curve

We use the elementary reverse ordinary contact in a situation where the Frobenius order is already maximal. For any of the $q$'s of statement 2, let $\pi=(t+\sqrt{-d})/2$, so that $\pi\bar\pi=q$ and $\mathbf Z[\pi]=\mathcal O_k$. The generator ambiguity is sign and conjugation, since the field has class number one and has units $\{\pm1\}$. In particular the reduction of $\mathcal A$ is ordinary with Frobenius equal to $\pm\pi$ or $\pm\bar\pi$. Its trace is nonzero. The original $E$ has good reduction at $q$ in the common normalization: it has no bad prime outside $2,3,d$ and the true poles, while a split true pole has $q\ge(N-1)^2$ by the genuine CM norm bound, incompatible with $4\sqrt q<p$. The original exceptional prime $p$ is inert, so $q\ne p$ and the good comparison $E[p]\simeq\mathcal A[p]$ suffices at this point. The Hasse bound and $4\sqrt q<p$ make the traces on $E,\mathcal A$ equal as integers. Consequently the absolute endomorphism algebra of $\bar E_q$ is $k$, and its order contains $\mathbf Z[\pi]=\mathcal O_k$. It is the maximal order. The ordinary ideal-class description of this isogeny class yields its unique geometric $j$-invariant $j_d\bmod q$, since $h(k)=1$. This argument makes no assumption on prime values of any polynomial. The specific five $q_d$'s are prime by inspection and $4\sqrt{q_d}<p$.

We verify which factors vanish on that fibre. Write $\theta_i=2x_i$ for the three nontrivial two-torsion abscissas on $\mathcal A$, and $s=\sum_i\theta_i$. From the bare-cubic theorem the corresponding three coordinates on $E$, up to common translation, are the conjugates of

$$

 (X-2sZ)\theta+2Z\theta^2.

$$

Their differences identify the projective pencil $[X:Z]$ with the plane of three root values modulo a common translation and scalar. Over the algebraic closure of the residue field of any present $q$, the three $\theta_i$ are distinct: their polynomial has discriminant $-4d^3$. Interpolation in $1,\theta,\theta^2$, together with the invertible coordinate change $(X,Z)\mapsto(X-2sZ,2Z)$, proves that this identification remains bijective after reduction. Since $j_d\ne0,1728\bmod q$, the six permutations of the original three roots give six distinct projective directions. Indeed equality of two directions would give a nonidentity affine transformation permuting the original roots; it would lift over the algebraic closure to an automorphism of the elliptic curve having nontrivial action on its two-torsion, impossible for this $j$. They are exactly the fibre, since equality of the $j$'s means an affine change identifies the two unordered triples in odd characteristic $q>3$. The Galois action on the six permutations is conjugation by its action on the roots. In characteristic zero the identity gives the single factor $Z=0$; the unique quadratic orbit comprises the two 3-cycles and gives $Q=0$, from the factorization $J-j_d=4096d\,Z(Q/4)C_3/G^2$ in [the exact three-contact-factor theorem](R2119-the-real-place-and-all-three-original-cm-contact-supports.md). The three other directions form the transposition orbit $C_3=0$. These labels specialize: each direction is obtained by interpolation in the three $\theta_i$ with unit difference denominators at $q$, and all six reductions are distinct as just proved. The form $Q$ specializes to a quadratic with distinct roots since $q\nmid 2dA$; if $q\mid A$ the ordinary nonspecial $j_d$ would vanish. The two specialized 3-cycle directions are therefore exactly its two zeros. Since $\pi\bmod2$ has norm one and trace $1$ in $\mathbf F_4$, it has order three; here the trace of $\pi$ is $t$, which is odd, and $\mathcal O_k/2=\mathbf F_4$. Its centralizer contains only the identity and the two 3-cycles. No transposition line is rational at $q$. The actual $[X:Z]\in\mathbf P^1(\mathbf F_q)$ therefore lies on $ZQ=0$. Since $c$ divides $2A$ (immediate from its definition and $(X,Z)=1$), $q\nmid c$. We obtain $q\mid IV$ as claimed. In particular $B_\xi$ has actual multiplicative reduction there.

## 3. The residual level and the integer obstruction

Apply rational elliptic level lowering to $B_\xi$. In the notation of its minimal discriminant and conductor, the weight-two level can be taken to be

$$

 N(B_\xi)\bigg/\prod_{\ell\parallel N(B_\xi),\ p\mid v_\ell(\Delta_{\min})}\ell .
                                                                    \tag{5}

$$

For reference see Bennett–Mihăilescu–Siksek, *The generalized Fermat equation*, §3.5, Theorem 8, formula (25), or the Ribet theorem there. The hypotheses are modularity over $\mathbf Q$ and irreducibility modulo $p$, both satisfied here. [Theorem 8, p. 20](https://personal.math.ubc.ca/~bennett/BeMuSi-Springer-2016.pdf#page=20). The possibility $\ell=p$ in (5) is harmless here: good reduction is finite flat; in the multiplicative case $p\mid v_p(\Delta_{\min})$ makes the Tate Kummer class, modulo $p$-th powers, a unit. The extension of $\mathbf Z/p$ by $\mu_p$ attached to that unit has a finite flat model over $\mathbf Z_p$ (take the Kummer $p$-division torsors for its powers), and the unramified splitting sign twist preserves finite flatness. The elliptic weight-two level-lowering theorem then supplies weight two at prime-to-$p$ level when $p\nmid D_p$. If $p\mid D_p$ the separate $p\le D_p$ option already suffices for (3).

All odd valuations and minimality in (5) were determined in §1. The exponent at two is at most 8. Thus the level divides $L=256D_p$. Let $f$ be the resulting normalized newform, of some level dividing $L$ and trivial character, and choose one prime of its coefficient field over $p$ realizing the isomorphism $B_\xi[p]\simeq\bar\rho_{f,\mathfrak p}$. At every probe $q\nmid D_p$ of §2, the residual representation of $B_\xi$ is unramified, and local Tate uniformization gives

$$

                        a_q(f)\equiv \epsilon_q(q+1)\pmod{\mathfrak p},
               \qquad \epsilon_q\in\{\pm1\}.                         \tag{6}

$$

Here the sign is the genuine split/non-split multiplicative sign of $B_\xi/\mathbf Q_q$. There is no ambiguity from $q=p$, since the probes are split in $k$ and the original $p$ is inert. Every conjugate of $a_q(f)$ has absolute value at most $2\sqrt q$ by the weight-two Ramanujan bound. Therefore $q+1-\epsilon_q a_q(f)$ is a nonzero algebraic integer, its rational norm is divisible by $p$, and bounds on its conjugates yield (2). The degree of the coefficient field of $f$ is at most $\dim S_2(\Gamma_0(L))$, by the independence of its conjugate normalized newforms. The elementary estimate $1+\dim S_2(\Gamma_0(L))\ll 1+L\prod_{\ell\mid L}(1+1/\ell)$, for instance the genus formula for $X_0(L)$, proves (3). The same $f,\mathfrak p$ occur at every tested prime. In particular one can take the gcd of the resulting rational norms over all the probes missing from $D_p$, allowing their true signs separately. Whenever the finite support container is used, $p$ greater than every prime in it suffices for the prime-to-$p$ assertion.

At a true pole $r$ of $E$, $B_\xi$ has good reduction and $r\not\mid 2pD_p$; at $p=r$ the original curve cannot have a pole, by the original local comparison. Formula (1) then gives $\operatorname{tr}(\bar\rho_{f,\mathfrak p}({\rm Frob}_r))=0$ if $r$ is inert, versus a *scalar matrix* $\pm1$ if $r$ splits. These are simultaneous tests of the same member of the finite list. They do not assert a meromorphic equality between $B_\xi$ and the original $E$.

For completeness, with a fixed container $S$ and $p$ sufficiently large relative to it, the finite list can be chosen among actual rational curves. Work with all normalized newforms of the divisor levels of $256\prod_{r\in S}r$. A nonrational newform has some nonrational eigenvalue $a_s(f)\notin\mathbf Q$ at a good prime $s$ outside $2S$: otherwise its conjugates would agree at almost every prime and hence agree by strong multiplicity one. Choose such an $s$ effectively by computing newforms and testing good primes. The finite set of possible reductions of the trace of $B_\xi[p]$ at $s\ne p$ consists of the integers in the Hasse interval and $\pm(s+1)$ from removable multiplicative primes. The norm of the product of $a_s(f)-u$ over this finite set of integers $u$ is nonzero. Once $p$ exceeds all these finitely many nonzero norms in absolute value and the chosen primes, the nonrational forms are excluded. A rational newform corresponds by Eichler–Shimura to an actual elliptic curve $F/\mathbf Q$. If its isogeny class lacks rational two-torsion then its mod-two image contains an element of order three (any subgroup of $S_3$ without a fixed letter does). There is a good odd prime $s\notin S$ with odd trace, found effectively by enumerating primes or by Chebotarev. For large $p$ the comparison forces $a_s(F)$ to be a true good trace of $B_\xi$: the removable multiplicative alternative $\pm(s+1)$ cannot equal $a_s(F)$ by Hasse, once its absolute difference is $<p$. A true good trace of $B_\xi$ here is even, a contradiction. There are only finitely many candidate curves. CM curves are excluded by their solvable mod-$p$ image for $p>37$ and $\bar\rho_{B_\xi,p}$ surjective. This proves the stronger finite-list assertion; no such effectiveness threshold is needed for (2).

At any specified full $P$, the actual representation on $B_\xi[P]$ has full image and determinant the cyclotomic character. It is unramified outside $2pD_P$: at an odd multiplicative prime $r\ne p$ local inertia is unipotent with off-diagonal subgroup generated by $v_r(\Delta_{\min})$ modulo $P$. This also proves that the odd actual ramification set away from $p$ is exactly the support of $D_P$ away from $p$. For full image, the closed commutator subgroup reduces onto ${\rm SL}_2(\mathbf F_p)$. Such a subgroup in ${\rm SL}_2(\mathbf Z/p^h)$ is the whole group when $p\ge5$: the $p$-th power of a lift of the upper transvection is $1+p e_{12}\bmod p^2$, since varying the lift changes the first correction by the sum of a polynomial in the conjugation index of degree at most two modulo $p$. The conjugates of $e_{12}$ span the trace-zero matrices over $\mathbf F_p$ (use also the lower transvection and a third line). Successive $p$-th powers pass each full trace-zero layer to the next. This proves the claim by induction and determinant surjectivity gives ${\rm GL}_2(\mathbf Z/P)$. The case $h=1$ is Lemos directly. For given $P,D_P$, all possible division fields and identifications of their finite Galois groups with this matrix group can then be effectively enumerated by Hermite–Minkowski, since the degree and ramification set are fixed. One can bound field discriminants through the local different bound for fixed degree, enumerate number fields by their bounded discriminant, and enumerate the finite group identifications with the given determinant. The resulting finite list may contain representations that are never realized by any $B_\xi$, but every original divisor $r\mid Y$ passes the Frobenius tests of §1 for a single common member. This last conclusion uses full powers without asserting a weight-two characteristic-zero congruence to modulus $P$ at lowered level.
s for which *all multiplicities outside $S$ in $dI^2V^2$ are divisible by $p$*. For a general fixed $q$ as above the finitely many $p$ with $p\le4\sqrt q$ can simply be included in the resulting bound. Primes of $I,V$ outside $S$ may occur in unbounded number, with unbounded norm and unbounded multiplicity. The condition $D_p\mid\prod_{\ell\in S}\ell$ imposes no restriction on the support of the original $Y$.

3. Even before elimination, the same $B_\xi[p]$ belongs to a fixed finite list of cuspidal weight-two residual representations once the container for $D_p$ is given and $p$ omitted from it. The underlying characteristic-zero newforms form a finite list depending only on that container, independent of $p,X,Z,Y$. For large $p$ relative to the container it can be replaced by a finite list of non-CM rational elliptic curves with rational two-torsion. Whichever residual representation occurs must satisfy all the conditions in (1) at once. All the actual $P$-power representations $B_\xi[P]$ also lie in a finite effective list for specified $P,D_P$ by a separate argument, without invoking level lowering modulo $P$.

## 1. Discriminant and the complementary cubic

The roots besides zero in this rational model are $\xi,\bar\xi$. Its rational point $(0,0)$ has order two, and

$$

 \Delta_B=-16d I^2 V^2,\qquad c_{4,B}=16(T^2-3V),\qquad
 j(B_\xi)=-64\,\frac{(U^2-3dZ^2)^3}{dZ^2Q^2}.

$$

All of these identities use the displayed integral model. At any odd $\ell\mid V$, $T$ is a unit by $T^2+dI^2=4V$ and the coprimalities. At an odd $\ell\mid dI$, $T^2-3V\equiv V\not\equiv0\bmod\ell$. Thus the model is minimal and multiplicative at all odd divisors of $dIV$, with the indicated discriminant valuation, including at three; it is good at all other odd primes. Any odd divisor of $V>1$ gives a pole of $j(B_\xi)$, so $B_\xi$ is non-CM, since CM invariants are algebraic integers. At two we use the universal conductor exponent bound $v_2(N_B)\le8$ for elliptic curves over $\mathbf Q$. Lemos, *Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Theorem 1.1, now gives full image on $B_\xi[p]$ for every $p>37$. [Lemos, arXiv:1702.01985v2, pp. 1–2](https://arxiv.org/pdf/1702.01985).

Write $D_0=4aA-3B$ with $a=-1,0,0,0,0$, and $M=U(U^2+9dZ^2)$. The explicit cubic identity in the pole-unit theorem, formal 8ac668f8, and the five coefficients give

$$

 A^3G=M+D_0ZQ,\quad A^3\widetilde G=M-D_0ZQ,\quad
 D_0^2=d(27-8A^3).

$$

The complementary form $\widetilde G$ is rational homogeneous of degree three. Multiplying the two identities and using

$$

        U^2(U^2+9dZ^2)^2-(U^2-3dZ^2)^3=27d Z^2Q^2

$$

gives the exact rational equality

$$

             j(B_\xi)-j_d=\frac{-64 A^6G\widetilde G}{dZ^2Q^2}.       \tag{4}

$$

For completeness the factorizations of $A,D_0$ are as follows, with negative signs suppressed.

$$

\begin{array}{c|cc}
d&|A|&|D_0|\\\hline
11&2^2&7\cdot11\\
19&2^2\cdot3&3^3\cdot19\\
43&2^3\cdot3\cdot5&3^4\cdot7\cdot43\\
67&2^2\cdot3\cdot5\cdot11&3^3\cdot7\cdot31\cdot67\\
163&2^3\cdot3\cdot5\cdot23\cdot29&
3^3\cdot7\cdot11\cdot19\cdot127\cdot163 .
\end{array}

$$

A true $r$ exceeds $31$ and differs from $d$; $127$ also cannot occur since both $126$ and $128$ have no prime divisor $>37$, whereas $p\mid r-\chi_k(r)$. Therefore $r\nmid 2dAD_0$. Also $r\nmid Z$ since $G$ is monic in $X$ and $(X,Z)=1$. If $r\mid Q$ then $U^2=-dZ^2\ne0$ there and $M=8dUZ^2\ne0$, contradicting $r\mid G$. Thus $r\nmid ZQ$, and $\widetilde G-G=-2D_0ZQ/A^3$ is an $r$-unit. Formula (4) proves (1), and the integral discriminant proves good reduction at every such $r$.

For inert $r$ the common reduced geometric invariant is supersingular by CM reduction, independent of whether the special invariant has extra automorphisms. A supersingular elliptic curve over $\mathbf F_r,\ r\ge5$ has trace divisible by $r$, hence zero by Hasse. The determinant is $r\equiv-1\bmod P$; its Frobenius on $B_\xi[P]$ is conjugate to ${\rm diag}(1,-1)$. Indeed the characteristic polynomial has these distinct roots modulo $p$, and the two projectors over $\mathbf Z/P$ split the rank-two module into two free lines. For split $r$ the reduction is ordinary and its rational endomorphism algebra over the algebraic closure is $k$. Thus its geometric invariant is neither zero nor 1728: otherwise the automorphisms would embed $\mathbf Q(\sqrt{-3})$ or $\mathbf Q(i)$ in this distinct quadratic field. The two $\mathbf F_r$-models of this common geometric invariant differ by at most a quadratic twist. On $\mathcal A[P]$ the true split-pole Frobenius is a scalar $\pm1$ from the simultaneous original Tate comparison (as already used in the pole-unit theorem). Equivalently, in the original $E[P]$ its eigenvalue pair is $\{\epsilon r,\epsilon\}$ in Tate coordinates with $r\equiv1\bmod N$; inside the unramified CM Cartan the original Tate primitive eigenline furnishes a primitive eigenvector of that eigenvalue. A primitive vector in the unramified quadratic ring modulo $P$ is a unit, so a Cartan multiplication with that primitive eigenvector equals the scalar, including its full depth. On $B_\xi[P]$ the sign can change under the quadratic twist and the scalar conclusion persists.

## 2. A specific necessary bad prime of the two-isogenous curve

We use the elementary reverse ordinary contact in a situation where the Frobenius order is already maximal. For any of the $q$'s of statement 2, let $\pi=(t+\sqrt{-d})/2$, so that $\pi\bar\pi=q$ and $\mathbf Z[\pi]=\mathcal O_k$. The generator ambiguity is sign and conjugation, since the field has class number one and has units $\{\pm1\}$. In particular the reduction of $\mathcal A$ is ordinary with Frobenius equal to $\pm\pi$ or $\pm\bar\pi$. Its trace is nonzero. The original $E$ has good reduction at $q$ in the common normalization: it has no bad prime outside $2,3,d$ and the true poles, while a split true pole has $q\ge(N-1)^2$ by the genuine CM norm bound, incompatible with $4\sqrt q<p$. The original exceptional prime $p$ is inert, so $q\ne p$ and the good comparison $E[p]\simeq\mathcal A[p]$ suffices at this point. The Hasse bound and $4\sqrt q<p$ make the traces on $E,\mathcal A$ equal as integers. Consequently the absolute endomorphism algebra of $\bar E_q$ is $k$, and its order contains $\mathbf Z[\pi]=\mathcal O_k$. It is the maximal order. The ordinary ideal-class description of this isogeny class yields its unique geometric $j$-invariant $j_d\bmod q$, since $h(k)=1$. This argument makes no assumption on prime values of any polynomial. The specific five $q_d$'s are prime by inspection and $4\sqrt{q_d}<p$.

We verify which factors vanish on that fibre. Write $\theta_i=2x_i$ for the three nontrivial two-torsion abscissas on $\mathcal A$, and $s=\sum_i\theta_i$. From the bare-cubic theorem the corresponding three coordinates on $E$, up to common translation, are the conjugates of

$$

 (X-2sZ)\theta+2Z\theta^2.

$$

Their differences identify the projective pencil $[X:Z]$ with the plane of three root values modulo a common translation and scalar. Over the algebraic closure of the residue field of any present $q$, the three $\theta_i$ are distinct: their polynomial has discriminant $-4d^3$. Interpolation in $1,\theta,\theta^2$, together with the invertible coordinate change $(X,Z)\mapsto(X-2sZ,2Z)$, proves that this identification remains bijective after reduction. Since $j_d\ne0,1728\bmod q$, the six permutations of the original three roots give six distinct projective directions. Indeed equality of two directions would give a nonidentity affine transformation permuting the original roots; it would lift over the algebraic closure to an automorphism of the elliptic curve having nontrivial action on its two-torsion, impossible for this $j$. They are exactly the fibre, since equality of the $j$'s means an affine change identifies the two unordered triples in odd characteristic $q>3$. The Galois action on the six permutations is conjugation by its action on the roots. In characteristic zero the identity gives the single factor $Z=0$; the unique quadratic orbit comprises the two 3-cycles and gives $Q=0$, from the factorization $J-j_d=4096d\,Z(Q/4)C_3/G^2$ in the target-factor paper. The three other directions form the transposition orbit $C_3=0$. These labels specialize: each direction is obtained by interpolation in the three $\theta_i$ with unit difference denominators at $q$, and all six reductions are distinct as just proved. The form $Q$ specializes to a quadratic with distinct roots since $q\nmid 2dA$; if $q\mid A$ the ordinary nonspecial $j_d$ would vanish. The two specialized 3-cycle directions are therefore exactly its two zeros. Since $\pi\bmod2$ has norm one and trace $1$ in $\mathbf F_4$, it has order three; here the trace of $\pi$ is $t$, which is odd, and $\mathcal O_k/2=\mathbf F_4$. Its centralizer contains only the identity and the two 3-cycles. No transposition line is rational at $q$. The actual $[X:Z]\in\mathbf P^1(\mathbf F_q)$ therefore lies on $ZQ=0$. Since $c$ divides $2A$ (immediate from its definition and $(X,Z)=1$), $q\nmid c$. We obtain $q\mid IV$ as claimed. In particular $B_\xi$ has actual multiplicative reduction there.

## 3. The residual level and the integer obstruction

Apply rational elliptic level lowering to $B_\xi$. In the notation of its minimal discriminant and conductor, the weight-two level can be taken to be

$$

 N(B_\xi)\bigg/\prod_{\ell\parallel N(B_\xi),\ p\mid v_\ell(\Delta_{\min})}\ell .
                                                                    \tag{5}

$$

For reference see Bennett–Mihăilescu–Siksek, *The generalized Fermat equation*, §3.5, Theorem 8, formula (25), or the Ribet theorem there. The hypotheses are modularity over $\mathbf Q$ and irreducibility modulo $p$, both satisfied here. [Theorem 8, p. 20](https://personal.math.ubc.ca/~bennett/BeMuSi-Springer-2016.pdf#page=20). The possibility $\ell=p$ in (5) is harmless here: good reduction is finite flat; in the multiplicative case $p\mid v_p(\Delta_{\min})$ makes the Tate Kummer class, modulo $p$-th powers, a unit. The extension of $\mathbf Z/p$ by $\mu_p$ attached to that unit has a finite flat model over $\mathbf Z_p$ (take the Kummer $p$-division torsors for its powers), and the unramified splitting sign twist preserves finite flatness. The elliptic weight-two level-lowering theorem then supplies weight two at prime-to-$p$ level when $p\nmid D_p$. If $p\mid D_p$ the separate $p\le D_p$ option already suffices for (3).

All odd valuations and minimality in (5) were determined in §1. The exponent at two is at most 8. Thus the level divides $L=256D_p$. Let $f$ be the resulting normalized newform, of some level dividing $L$ and trivial character, and choose one prime of its coefficient field over $p$ realizing the isomorphism $B_\xi[p]\simeq\bar\rho_{f,\mathfrak p}$. At every probe $q\nmid D_p$ of §2, the residual representation of $B_\xi$ is unramified, and local Tate uniformization gives

$$

                        a_q(f)\equiv \epsilon_q(q+1)\pmod{\mathfrak p},
               \qquad \epsilon_q\in\{\pm1\}.                         \tag{6}

$$

Here the sign is the genuine split/non-split multiplicative sign of $B_\xi/\mathbf Q_q$. There is no ambiguity from $q=p$, since the probes are split in $k$ and the original $p$ is inert. Every conjugate of $a_q(f)$ has absolute value at most $2\sqrt q$ by the weight-two Ramanujan bound. Therefore $q+1-\epsilon_q a_q(f)$ is a nonzero algebraic integer, its rational norm is divisible by $p$, and bounds on its conjugates yield (2). The degree of the coefficient field of $f$ is at most $\dim S_2(\Gamma_0(L))$, by the independence of its conjugate normalized newforms. The elementary estimate $1+\dim S_2(\Gamma_0(L))\ll 1+L\prod_{\ell\mid L}(1+1/\ell)$, for instance the genus formula for $X_0(L)$, proves (3). The same $f,\mathfrak p$ occur at every tested prime. In particular one can take the gcd of the resulting rational norms over all the probes missing from $D_p$, allowing their true signs separately. Whenever the finite support container is used, $p$ greater than every prime in it suffices for the prime-to-$p$ assertion.

At a true pole $r$ of $E$, $B_\xi$ has good reduction and $r\not\mid 2pD_p$; at $p=r$ the original curve cannot have a pole, by the original local comparison. Formula (1) then gives $\operatorname{tr}(\bar\rho_{f,\mathfrak p}({\rm Frob}_r))=0$ if $r$ is inert, versus a *scalar matrix* $\pm1$ if $r$ splits. These are simultaneous tests of the same member of the finite list. They do not assert a meromorphic equality between $B_\xi$ and the original $E$.

For completeness, with a fixed container $S$ and $p$ sufficiently large relative to it, the finite list can be chosen among actual rational curves. Work with all normalized newforms of the divisor levels of $256\prod_{r\in S}r$. A nonrational newform has some nonrational eigenvalue $a_s(f)\notin\mathbf Q$ at a good prime $s$ outside $2S$: otherwise its conjugates would agree at almost every prime and hence agree by strong multiplicity one. Choose such an $s$ effectively by computing newforms and testing good primes. The finite set of possible reductions of the trace of $B_\xi[p]$ at $s\ne p$ consists of the integers in the Hasse interval and $\pm(s+1)$ from removable multiplicative primes. The norm of the product of $a_s(f)-u$ over this finite set of integers $u$ is nonzero. Once $p$ exceeds all these finitely many nonzero norms in absolute value and the chosen primes, the nonrational forms are excluded. A rational newform corresponds by Eichler–Shimura to an actual elliptic curve $F/\mathbf Q$. If its isogeny class lacks rational two-torsion then its mod-two image contains an element of order three (any subgroup of $S_3$ without a fixed letter does). There is a good odd prime $s\notin S$ with odd trace, found effectively by enumerating primes or by Chebotarev. For large $p$ the comparison forces $a_s(F)$ to be a true good trace of $B_\xi$: the removable multiplicative alternative $\pm(s+1)$ cannot equal $a_s(F)$ by Hasse, once its absolute difference is $<p$. A true good trace of $B_\xi$ here is even, a contradiction. There are only finitely many candidate curves. CM curves are excluded by their solvable mod-$p$ image for $p>37$ and $\bar\rho_{B_\xi,p}$ surjective. This proves the stronger finite-list assertion; no such effectiveness threshold is needed for (2).

At any specified full $P$, the actual representation on $B_\xi[P]$ has full image and determinant the cyclotomic character. It is unramified outside $2pD_P$: at an odd multiplicative prime $r\ne p$ local inertia is unipotent with off-diagonal subgroup generated by $v_r(\Delta_{\min})$ modulo $P$. This also proves that the odd actual ramification set away from $p$ is exactly the support of $D_P$ away from $p$. For full image, the closed commutator subgroup reduces onto ${\rm SL}_2(\mathbf F_p)$. Such a subgroup in ${\rm SL}_2(\mathbf Z/p^h)$ is the whole group when $p\ge5$: the $p$-th power of a lift of the upper transvection is $1+p e_{12}\bmod p^2$, since varying the lift changes the first correction by the sum of a polynomial in the conjugation index of degree at most two modulo $p$. The conjugates of $e_{12}$ span the trace-zero matrices over $\mathbf F_p$ (use also the lower transvection and a third line). Successive $p$-th powers pass each full trace-zero layer to the next. This proves the claim by induction and determinant surjectivity gives ${\rm GL}_2(\mathbf Z/P)$. The case $h=1$ is Lemos directly. For given $P,D_P$, all possible division fields and identifications of their finite Galois groups with this matrix group can then be effectively enumerated by Hermite–Minkowski, since the degree and ramification set are fixed. One can bound field discriminants through the local different bound for fixed degree, enumerate number fields by their bounded discriminant, and enumerate the finite group identifications with the given determinant. The resulting finite list may contain representations that are never realized by any $B_\xi$, but every original divisor $r\mid Y$ passes the Frobenius tests of §1 for a single common member. This last conclusion uses full powers without asserting a weight-two characteristic-zero congruence to modulus $P$ at lowered level.


## Original-input and effectivity checks

Every equation in §§1–2 is evaluated on the same original primitive pair $(X,Z)$ and its primitive quadratic generator $\xi$. The fixed probes are $(d,q_d)=(11,5),(19,7),(43,13),(67,19),(163,43)$; they all satisfy $4\sqrt{q_d}<37$ and have maximal Frobenius order with trace odd modulo two. In §3 the level container is supplied by the **actual** valuations of $dI^2V^2$ modulo $p$, and the same eigenform and coefficient prime must pass every ordinary probe and every original pole simultaneously. The finite-support bound may depend on that container. No bound for the container for arbitrary original curves has been proved here, and no density calculation is used to force an actual pole to occur.
