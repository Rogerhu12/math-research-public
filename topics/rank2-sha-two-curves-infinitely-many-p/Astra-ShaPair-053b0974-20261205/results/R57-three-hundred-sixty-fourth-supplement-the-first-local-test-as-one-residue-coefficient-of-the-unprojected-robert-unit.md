# The first local test is one residue coefficient of the unprojected Robert unit

R57 Supplement 364. Put \(k=\mathbf F_{p^2},\ N=p^2-1\), for any sufficiently large inert study prime and either original packet of R363. Work in its single field \(L=L_1=F_1D_1\), of ramification index \(pN\). Use \(u_s=u_{s,1}\), the norm of the actual primitive second-division Robert unit to \(L\). Fix \(\sigma\) on the degree-\(p\) wild line projecting to \(\gamma\bmod\Gamma^p\). Choose a uniformizer \(z\) of \(L\) on which \(\delta\in\Delta\) acts by \(\omega(\delta)^p\).

Use the canonical isomorphism after this choice of uniformizer
\(\mathcal O_L/p=k[z]/z^{pN}\). For a unit \(u\) let
\[
 A_r(u)=[z^r]\, z\,\frac{d}{dz}\log u
             =[z^r]\frac{z u'(z)}{u(z)}\in k,\qquad 0<r<pN.
\]
The notation means a logarithmic derivative in characteristic \(p\), not a choice of logarithm. Put
\[
 c=[z^N](\sigma z/z-1),\qquad R=p+2N.
\]
Then \(c\ne0\) and the scalar \(q_{d,1}\) of R363 satisfies
\[
             A_R(u_d)=2c^2\,A_1(u_b)^p\,q_{d,1},
             \qquad A_1(u_b)\ne0.                                  \tag{1}
\]
In particular,
\[
 A_R(u_d)\ne0\quad\Longleftrightarrow\quad
         \nu_d=0\ \text{ and }\ \mathrm{Sha}(E_d/\mathbf Q)[p]=0 .
\]
For both original curves one can use the same \(z,\sigma\). Formula (1) uses a coefficient of the **unprojected** norm, and only its reduction through degree \(2p^2+p-2\). Multiplication by a residue root of unity has no effect.

## The tame coordinate and the wild break

Take a primitive second Lubin–Tate division parameter \(x\) in \(F_2\). It is a uniformizer, and may be chosen so the tame action on it is \(\omega\) (or project the coordinate to this character by the tame average, which preserves the linear term). Then \(z=N_{F_2/L}x\) is a uniformizer with the desired tame action. For every nonidentity element \(g\) of \(\operatorname{Gal}(F_2/F_1)\), \(v_{F_2}(gx-x)=p^2\) in the integral valuation: the formal displacement is a primitive first-division point, with that valuation, and passing to the ordinary difference multiplies by a unit. This also holds after the change of parameter.

For clarity the usual different formula gives the break in the quotient without choosing a lift of \(\sigma\). The different exponents of \(F_2/F_1\) and \(F_2/L\) are respectively \((p^2-1)p^2\) and \((p-1)p^2\): in a totally ramified Galois extension the minimal polynomial of a uniformizer has derivative the product of its differences from distinct conjugates. Transitivity yields different exponent \((p-1)p^2\) for \(L/F_1\). All its nonidentity automorphisms have the same break since they generate the same subgroup. Thus \(v_L(\sigma z-z)=p^2\). As \(\sigma\) commutes with \(\Delta\), modulo \(p\)
\[
                   \sigma z=z(1+c z^N+\cdots),\qquad c\in k^\times ,
\]
with all further relative exponents multiples of \(N\). We need this only below degree \(pN-1\). The truncated polynomial description of \(\mathcal O_L/p\) follows from total ramification and the Eisenstein equation of \(z\).

## Two jumps in the differential

Each \(A_r\) is additive on products and annihilates \(p\)-th powers. For the tensor extension from principal units modulo \(p\) to coefficients in \(k\) use the \(k\)-linear map \(\lambda\otimes u\mapsto \lambda A_r(u)\). For \(r\equiv p\bmod N\), one has \(A_r(\delta u)=\omega(\delta)^{pr}A_r(u)=\omega(\delta)A_r(u)\). Thus for these indices \(A_r(e_\omega u)=A_r(u)\).

Write \(D=\sigma-1\), acting additively on units. On formal logarithmic differentials \(z^s dz/z\), substitution by \(z'=z(1+c z^N+\cdots)\) and subtraction give
\[
  (z')^s\,dz'/z'-z^s\,dz/z
       =\big((s+N)c z^{s+N}+\text{higher terms}\big)\,dz/z.
\]
All increments are positive multiples of \(N\). The operator \(z\,d/dz\) is defined on the truncated ring and the chain rule gives exactly this substitution on \(d\log u\). At index \(R\), since \(p<N\), the only term able to contribute after two differences is the one at \(s=p\), with two minimal increments. Three differences give zero there. Consequently
\[
                A_R(D^2 u)=(p+N)(p+2N)c^2 A_p(u)=2c^2 A_p(u),
                \qquad A_R(D^3 u)=0.
\]
On an actual single unit \(A_p(u)=A_1(u)^p\). Indeed factor its nonconstant part successively as \(\prod_{j\ge1}(1-b_j z^j)\) through degree \(p\); the only indices dividing \(p\) are 1 and \(p\), and the latter derivative is zero. We apply this before extending scalars.

At \(n=1\) the evaluation in R363 is simply reduction of the free \(k[\langle\sigma\rangle]\)-module modulo \(D^3\), with \(D\mapsto T\): the wild Tate character is trivial modulo \(p\). Hence
\[
                e_\omega u_d=q_{d,1}D^2 e_\omega u_b
                          \pmod{D^3 e_\omega(k\otimes U(L))}.
\]
Applying \(A_R\) proves the equality in (1).

## The reference coefficient

The actual norm \(N_{L/F_1}u_b\) is the principal part of the old Robert function at the primitive first-division point by R306. Write \(u_b=1+Bz+O(z^2)\), using a Teichmüller representative for \(B\). All conjugates under \(\operatorname{Gal}(L/F_1)\) agree with \(u_b\) modulo \(z^{p^2}\), by the break just computed. Therefore this norm equals
\[
                       1+B^p z^p \pmod{z^{p+1}}.
\]
On the other hand its difference from one has valuation exactly one in \(F_1\), hence \(p\) in \(L\). In detail the logarithmic derivative at the identity of the fixed marked function, in its Néron parameter, is
\[
         \frac{f_b(c_b^2-c_b)}{\Omega_b}L(\bar\psi_b,1).
\]
This is the old-only calculation of R306 (2): set the moving argument equal to zero, sum over \(b'\in\ker\varepsilon_b\bmod f_b\), and use \(x=b'+f_b k\) instead of the two-modulus reindexing. The two Kronecker rows give \(c_b^2-c_b\), since \(c_b=1\bmod f_b\). There is no Euler depletion at \(p\). This is a fixed nonzero algebraic number for the rank-zero reference \(b=1,3\), hence a unit for all sufficiently large \(p\). The fixed function is a unit at the origin and has integral expansion outside a fixed finite set. Removing its constant residue root of unity leaves constant term congruent to one modulo \(p\), while the primitive first-division parameter is a uniformizer of \(F_1\). This proves the asserted valuation and \(A_1(u_b)=B\ne0\). Now R363 gives the equivalence. We have not bounded the number of primes at which either of the two target residue coefficients is nonzero.
