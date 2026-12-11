# A genuine auxiliary unipotent Mordell–Weil direction for every newform at a pole

**Proved.** Let $p>37$ be an attained prime of a non-CM elliptic curve $E/\mathbf Q$, and $q$ a true pole of $J=j(E)$. Put $m=-v_q(J)$. The original nonsplit marking gives $q\ne p$ and $M=m/p\in\mathbf Z_{\ge1}$. Indeed potentially multiplicative reduction at the own prime would give a stabilized rational line and projective cyclotomic ratio $p-1$ in its stabilizer, impossible in the nonsplit normalizer. At a different prime a Tate parameter of valuation prime to $p$ gives projective unipotent $p$-inertia, likewise impossible. Let $d\ge5$ be a prime different from $p,q$ with full projective residual image. Assume
$$
                             1+d<q^M.                         \tag{1}
$$
The original field $\mathbf Q(E[p])$ is solvable. The $d$-image contains $\mathrm{SL}_2(\mathbf F_d)$ even after adjoining the original marking and $\zeta_d$. Indeed its commutator maps onto $\mathrm{PSL}_2(\mathbf F_d)$ and sits in $\mathrm{SL}_2(\mathbf F_d)$; an index-two complement would contradict perfectness. The same perfect subgroup survives base change by a solvable Galois field.

Let $f$ be any normalized weight-two newform of level dividing $p^2d^2$ and trivial nebentypus, and $A_f$ its modular abelian variety. Write $K_f$ for the Hecke field. Put $L=\mathbf Q(E[p],\zeta_d)$ and $D=L(E[d])$. Then $A_f(D)\otimes\mathbf Q$, restricted to the subgroup of order $d$ fixing the multiplicative direction of the local $d$-marking at $q$, contains a nontrivial rational summand. More quantitatively,
$$
 \operatorname {rank} A_f(D)-\operatorname {rank} A_f(D^{U_d})
                     \ \ge\ [K_f(\zeta_d):\mathbf Q],          \tag{2}
$$
where $U_d\subset\operatorname {Gal}(D/L)$ is that conjugate of the standard unipotent subgroup. The assertion concerns actual rational points and does not require complex multiplication, a root-number sign, or a Selmer parity theorem.

## Proof

Put $n=pd$. On $X(n)$ there is a componentwise modular map to $A_f$ pulling an eigen-differential back, up to constant scaling, to the differential with series $\sum_{j\ge1} a_j t^j\,dt/t$, $t=e^{2\pi iz/n}$, at the standard cusp. Here $a_j=a_j(f)$ are algebraic integers and $a_1=1$. To see the map, conjugate by $z\mapsto z/n$, which sends $\Gamma(n)$ into $\Gamma_0(n^2)$, use the level-forgetting map to the conductor of $f$, then the Abel–Jacobi and eigenquotient maps. Equivalently a full marking specifies the intermediate cyclic isogeny for this conjugation. The map and the cusp base point are defined over the cyclotomic field of the component, contained in $L$. One can translate it by a deck matrix over that field to use any chosen geometric cusp.

Choose an embedding into $\overline{\mathbf Q}_q$ and a global $p,d$-basis adapted to a Tate period $Q$ of $E$ there. A possible quadratic twist does not affect the local geometric identification. The fully marked point $x$ is defined over $D$. The pure translations at $d$ are realized by the actual Galois subgroup $U_d$. At the chosen cusp their $d$ translates only change the labeling of the $d$-division points. They preserve the cusp and replace a parameter $t$ with $\zeta_d^j t$, up to relabeling, with $t^n=Q$ up to a root of unity. This can be read on the Tate basis or from the deck action of $T^p$, $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$, on $e^{2\pi iz/n}$. In particular $v_q(t^d)=M$.

If $U_d$ acted trivially on the rational span of this point's images, the differences of their images in $A_f(D)$ would be torsion. They specialize to the same cusp image. Apply the formal abelian logarithm, which kills torsion, and pull back the indicated differential. Fourier projection onto the additive mode of exponent one gives
$$
                 0=1+\sum_{r\ge1}
                        \frac{a_{1+rd}}{1+rd}(t^d)^r .
$$
Indeed the logarithmic primitive is $\sum_{j\ge1}a_jt^j/j$ with a common base value; it converges throughout the open residue disk. By (1),
$1+rd\le(1+d)^r<q^{Mr}$ for $r\ge1$. All nonconstant terms belong to the maximal ideal, a contradiction. The nontrivial rational representation of the prime-order $U_d$ is $\mathbf Q(\zeta_d)$. Its isotypic summand in $A_f(D)\otimes\mathbf Q$ also admits the commuting rational Hecke action of $K_f$. Every simple factor of $K_f\otimes_{\mathbf Q}\mathbf Q(\zeta_d)$ has rational dimension $[K_f(\zeta_d):\mathbf Q]$, since the cyclotomic extension is Galois. The nonzero summand therefore gives (2).

More generally, in a projected subspace consider an integral cusp differential $\sum b_jt^j\,dt/t$. If the above branch logarithms are constant, then
$$
 b_a\equiv0\pmod{\mathfrak q}
 \quad(1\le a<d,\ q\nmid a,\ a+d<q^M).
$$
Use the $a$-th Fourier mode and $a+rd\le(a+d)^r$. Thus absence forces congruences on multiple coefficients in the same fixed $q$-adic embedding.

## Ring-class application

For $p\equiv3\bmod4$, keep $k=\mathbf Q(\sqrt{-p})$ fixed. Twist a canonical Gross Hecke character by any ring-class character of the order of conductor $d$. The latter is trivial on rational ideles and its conductor divides $d\mathcal O_k$; hence its automorphic induction is a weight-two form of trivial central character and conductor dividing $p^2d^2$. This includes every ordinary class twist. If the local ring character on $(\mathcal O_k/d)^\times/\mathbf F_d^\times$ has order $>2$, the finite auxiliary principal-congruence type is the irreducible finite principal series when $d$ splits in $k$, or the irreducible finite discrete series when $d$ is inert. In the split case the two residual inducing characters are distinct inverses. In the inert case the regular residual character and its Frobenius conjugate are distinct inverses. In either case (2) applies to the associated modular quotient. This yields actual auxiliary variation for each such form without isolating individual ring classes. The argument uses a complete original level; prescribing a separate original angle also requires nonvanishing after that projection.

For a pure translation $u_x$ at $p$, its compatible lift in the global cusp is $T^{d(d^{-1}x\bmod p)}$. Its action on the coefficient of $t$ has frequency $r=d^{-1}\bmod p$ with the standard Tate choice of $\zeta_p$. Similarly the pure $d$-frequency of the same coefficient is $p^{-1}\bmod d$. Changing the initial coordinate rescales the frequencies consistently. Thus the first coefficient at a projected original type can be tested against a specified additive character of $\mathbf F_p$, in the chosen embedding.
