# R1289. The original second cubic coefficient as the norm of an unsquared quaternionic first moment

Use $K=\mathbf Q(\sqrt{-3})$, $s=\sqrt[3]{3}$, $A=E_{-72}$, $B=E_{-8}$, $E=E_{-648}$ and the finite character $\eta$ with $\varphi_E=\varphi_A\eta^{-1}$, $\varphi_B=\varphi_A\eta$. All natural identifications, periods and generators in $R=\mathscr L_E/\mathscr L_B$ are those of the [real quotient](../notes/2026-12-07-the-real-quotient-of-two-genuine-cubic-cups.md). In particular $R$ is integral at all sufficiently large inert primes and $t^2\mid R$, where $t=\gamma-1$. Below $d$ is the fixed cubic Kummer exponent in that result. We construct two bounded integral theta elements $Q_A,Q_B$ at the same group variable. For a single positive rational $c$, independent of $p$, the ratio $P=Q_A/Q_B$ satisfies
$$
 s^{-d}R=c\,P\,\sigma_\Phi\iota(P),\quad P(1)=0,\qquad
 s^{-d}[t^2]R=-c\,N_{\Phi/\mathbf Q_p}\big(P'(1)\big).
 \tag{1}
$$
Here $Q(1)$ means evaluation of the group variable $X=\gamma$ at $1$, $Q'(1)$ is differentiation in $X$, $\sigma_\Phi$ acts on the coefficients and $\iota X=X^{-1}$. The equality uses the actual central values of both twists and a fixed old test vector for each of the two quaternion representations.

## Coherent quaternion algebra and its fixed test vectors

Use $\xi_A=\eta^{-1}$ and $\xi_B=1$ as the two tame torus characters (one may conjugate all characters and choose the inverse anticyclotomic generator throughout). The relevant central products at a nontrivial wild $\theta$ are
$$
 L(A/K,\xi_A\theta,1)= L(\varphi_E\theta,1)L(\varphi_B\theta^{-1},1),\qquad
 L(B/K,\theta,1)= L(\varphi_B\theta,1)L(\varphi_B\theta^{-1},1).
 \tag{2}
$$
Their signs at $\theta=1$ are both positive. For the first product the two root numbers are those of $E$ and $B$, both $+1$. For the second they are those of $B$ twice. At infinity both holomorphic forms have weight two and the torus character is trivial on the compact real torus. Its occurrence is on the definite Jacquet–Langlands transfer (the weight two representation there is trivial). At $2$, $K_2/\mathbf Q_2$ is unramified quadratic, $\xi_i$ is trivial there, and both $\pi_{A,2}$ and $\pi_{B,2}$ have conductor exponent six. Indeed $\sqrt[3]{3}\in\mathbf Q_2$ by Hensel, so the local twists are isomorphic. Independently, the Tate calculations for both conductors give the same exponent. In the Rankin normalization of Cai–Shu–Tian §2, (2-1), the epsilon factor over $\mathbf Q_2$ of $\pi_{i,2}\otimes \mathrm{AI}_{K_2}1$ is the product of the root numbers of $\pi_{i,2}$ and its unramified quadratic twist, hence $(-1)^6\epsilon(\pi_{i,2})^2=1$. The quadratic field character at $-1$ is also $1$. Thus the local algebra at $2$ is split, by the Tunnell–Saito sign criterion. All other finite places except $3$ are unramified for the original data. Their local algebras are split. By the global root number and coherence, the one remaining place $3$ is ramified for each pair. This uses the same Rankin convention at $3$: the induction rule for the factor computed over $K_v$ contributes $\lambda(K_v/\mathbf Q_v)^2=\eta_{K,v}(-1)$ over $\mathbf Q_v$. For the varying good inert $p$ the split local choice continues to work with all the wild characters, as the explicit test calculation below shows.

These tests therefore use the same fixed quaternion algebra $\mathcal B$ of discriminant three, independently for the two forms. At three the torus character for $B$ is trivial, whereas that for $A$ is $\eta^{-1}$ on $K_3^\times/\mathbf Q_3^\times$. For instance the local supercuspidal representation of $B$ is induced from the character of $K_3^\times$ of conductor one: its restriction at $-1$ is the nontrivial ramified quadratic character, so its two conjugates differ on $\sqrt{-3}$. This agrees with the division-algebra choice just deduced. The nonzero local functional in each of these two distinct characters is supplied by the sign criterion. At a compact torus modulo center, averaging the representation with the required character gives its nonzero eigenspace. This separately produces local test vectors with nonzero local period in both cases. This includes $2$ and $3$. With spherical vectors at every other finite place and the weight two line at infinity, fix a common sufficiently small tame level for the two vectors.

The vectors can be chosen to have values in $K$. Indeed at the fixed finite level the quaternionic weight-two forms are functions on a finite set, and the unramified-away-from-level Hecke operators have rational matrices. The simultaneous eigenspaces for the rational Hecke systems of $A,B$ have rational forms; strong multiplicity one identifies the corresponding automorphic representations. The finite torus averages at the bad primes use coefficients in $K$ and yield the nonzero spaces just described. Rational functions extended to $K$ span these spaces, so take a nonzero $K$-rational vector there and clear its fixed denominators. At the old compact tori the selected vectors transform under their specified characters, so a nonzero vector in this joint projected space is a toric test vector (one can first choose tensor-product rational local projected lines or use the positive Hermitian period on their isotypic subspace). The character at the two old primes receives no additional contribution from any of the varying $\theta$: it is unramified there, and the prime ideals at $2$ and $3$ have rational or square-rational generators in the anticyclotomic quotient. All remaining unramified test vectors have normalized local toric factor one. We use the general Waldspurger formula and its local variation, as in Cai–Shu–Tian, §1C, especially their sign condition (1-4) in that section and normalized local integrals. The calculation below uses the ratio of its constants, not a choice of a universal Petersson period.

## The full finite toric sums and their norm relation

At $p$ put $T=K_p^\times/\mathbf Q_p^\times$, which is compact, and let $x_0$ be the vertex of the Bruhat–Tits tree fixed by $T$. Fix a ray $x_m$ starting there. For $m\ge1$ the stabilizer $H_m$ of $x_m$ in $T$ has index $(p+1)p^{m-1}$ and $T/H_m$ is precisely the whole sphere of radius $m$. Indeed the vertices at distance $m$ correspond to primitive lines in $(\mathbf Z/p^m)^2$, on which multiplication by $\mathcal O_{K_p}^\times$ is transitive with stabilizer $\mathbf Z_p^\times(1+p^m\mathcal O_{K_p})$. Reduction from $m+1$ to $m$ is passage to the parent vertex. The maximal $p$-quotient $G_{m-1}$ has order $p^{m-1}$. Its identification with the anticyclotomic layer follows from class number one and the fact that the global units have order six. Fix the local reciprocity convention so that evaluation is at the same $\theta$ as in (2).

Let $f_i(x)$ denote the quaternionic vector evaluated at a vertex and summed over the complete old $\xi_i$ torus data. Concretely one may average over the fixed product of old local torus quotients at $2,3$ with coefficients $\xi_i$; class number one reduces the ideal-class part to the identity. Finite uniform multiplicities from global units are absorbed in a fixed constant. Taking sufficiently deep common tame level makes the diagonal unit stabilizers constant. Equivalently, use the old Haar integrals with quotient volume independent of $p$ and normalize the local $p$-torus to have mass one. The function $f_i$ is $K$-valued up to a single fixed rational normalization, and remains an adjacency eigenfunction with eigenvalue $a_p(i)=0$ at every vertex. The precise old multiplicities enter both the numerator and the reference constant later and are never allowed to depend on the wild character. Define the unaveraged first-wild-layer and higher layer sums
$$
 T_{i,n}=\sum_{u\in T/H_{n+1}} f_i(u x_{n+1})[\,\bar u\,]
 \in\mathcal O_K[G_n],\qquad n\ge0 .
 \tag{3}
$$
Clear a fixed denominator once. Integrating the two toric periods over the sphere instead gives the same finite sums divided by $(p+1)p^n$. At $\theta=1$ Waldspurger gives $f_A(x_0)=0$ from $L(E,1)=0$ and gives $f_B(x_0)\ne0$ from $L(B,1)^2>0$, using the fixed nonzero old local tests. These are fixed algebraic numbers (the identity adele at the spherical vertex). The sum over the first sphere is $a_p(i)f_i(x_0)=0$, and the second sphere has sum $-(p+1)f_i(x_0)$. For $n\ge1$ the full adjacency equation at each radius $n+1$ vertex gives
$$
 \operatorname{pr}_{n+1,n} T_{i,n+1}=
 -\mathrm{Ver}_{n-1,n}T_{i,n-1}.
 \tag{4}
$$
Indeed the children sum to the negative of the parent. For a given wild label in $G_n$ the map sending its $p+1$ tame vertices to the $p+1$ tame vertices above its parent wild label is bijective. Here $\mathrm{Ver}_{n-1,n}$ sums all $p$ lifts of each wild group element. The recurrence includes the entire tame $p+1$ fibre.

For a primitive character $\theta$ of $G_n$, put $m=n+1$. A spherical matrix coefficient at distance zero is $\phi(0)=1$. The adjacency equation with eigenvalue zero gives $\phi(1)=0$, $\phi(2)=-1/p$. The matrix coefficient of the $x_m$ translate at a torus element $u$ depends only on the distance from $x_m$ to $u x_m$. On $H_m$ it equals one, and on $H_{m-1}\setminus H_m$ it equals $-1/p$. On any outer stratum it is constant, and the character sum there is zero. With torus volume one the raw local matrix-coefficient integral is $p^{-m}$. The normalized local integral differs by $L_p(1,\eta_K)L_p(1,\operatorname{Ad}\pi_i)/(\zeta_p(2)L_p(1/2,\pi_{i,K}\otimes\theta))=(1+1/p)^{-2}$, since the unitarized Satake parameters have ratio $-1$ and the last local factor is one. Multiplication by the square of $(p+1)p^{m-1}$ in passing to (3) therefore gives
$$
 |T_{i,n}(\theta)|^2=C_i\,p^m L(i/K,\xi_i\theta,1)
 \tag{5}
$$
for a fixed positive real $C_i$ incorporating the full fixed old period and measure choices. This is proved independently for $i=A,B$. In particular no power of $p$ is hidden in the ratio.

## Integral division at all odd layers

Work over $\mathcal O=\mathcal O_{K_p}$ and use $X=\gamma$ and $t=X-1$. Set $D_n=\prod_{2\le j<n,\;j\ {\rm even}}\Phi_{p^j}(X)$ and $J_n=(X-1)\prod_{1\le j\le n,\;j\ {\rm odd}}\Phi_{p^j}(X)$ for odd $n$, so $D_nJ_n=X^{p^n}-1$. For $n=1$ put $D_1=1$. The classes $T_{i,n}$ for odd $n$ are divisible by $D_n$ in $\mathcal O[X]/(X^{p^n}-1)$, as seen by induction. Indeed
$$
 T_{i,n+2}\equiv -\Phi_{p^{n+1}}(X)T_{i,n}\pmod{X^{p^{n+1}}-1}
$$
by (4). If $T_{i,n}$ vanishes on primitive characters of all intervening even levels, then the same is true for $T_{i,n+2}$, also at level $n+1$. The monic product divides an integral polynomial lift by ordinary division. The quotients are well-defined modulo $J_n$. The same congruence after division gives compatibility of $(-1)^{(n-1)/2}T_{i,n}/D_n$ modulo $J_n$: the modulus before division is $D_{n+2}J_n$. The closed residue conditions in the compact ring $\mathcal O[[t]]$ have a common solution, and it is unique since any nonzero integral series has finitely many distinct finite-order zeros by Weierstrass preparation. This defines $Q_i\in\mathcal O[[t]]$, with augmentation
$$
 Q_A(1)=0,\qquad Q_B(1)=-(p+1)f_B(x_0).
 \tag{6}
$$
In particular $Q_B$ is an Iwasawa unit away from the fixed bad denominator and the fixed prime divisors of $f_B(x_0)$. For every matched primitive odd layer $P(\theta)=(Q_A/Q_B)(\theta)=T_{A,n}(\theta)/T_{B,n}(\theta)$ since $D_n(\theta)\ne0$.

By (2), (5) and the genuine interpolation (2) of the real quotient, $s^{-d}R(\theta)=c\,|P(\theta)|^2$ for one positive real constant independent of $p,\theta$. This constant is rational: for each fixed admissible inert $p$, the nonzero bounded Rubin function $\mathscr L_E$ has only finitely many finite-order zeros by Weierstrass preparation. Since $\mathscr L_B$ is a unit, the matched signed interpolation gives all sufficiently large odd layers on which the quotient and the required numerator values are nonzero. The algebraic number $s^{-d}R(\theta)$ and $|P(\theta)|^2$ both lie in the maximal real subfield of $K(\mu_{p^n})$, the second by its $K$-valued test. For two distinct inert primes the two such cyclotomic composita intersect in $K$ (coprime conductors over the quadratic field, or use the disjoint cyclotomic moduli $3,p^n,q^{n'}$). Taking their real subfields gives intersection $\mathbf Q$. For the finite-order values, complex conjugation is coefficient conjugation on $K$ and inversion on the roots of unity. Under the chosen embeddings this gives the right side of (1) on infinitely many odd layers, with $\sigma_\Phi$ acting only on coefficients. Weierstrass preparation gives the identity in $\mathcal O[[t]]\otimes\Phi$. Extracting its quadratic coefficient, using (6), proves (1).

## An unsquared integral test of unbounded precision

For odd $n$ let $M_{p,n}$ be the first moment of the original $A$ sphere in (3). Use any integer lifts $k(u)$ of the wild discrete indices in $\mathbf Z/p^n$ for the chosen generator, and set
$$
 M_{p,n}=\sum_{u\in T/H_{n+1}} k(u)\,f_A(u x_{n+1})\pmod {p^n}.
$$
As $T_{A,n}(1)=0$ identically for odd $n$ by (4) and $f_A(x_0)=0$, differentiation of $T_{A,n}\equiv(-1)^{(n-1)/2}D_nQ_A\bmod (X^{p^n}-1)$ at $X=1$ yields
$$
 M_{p,2h+1}\equiv (-p)^h Q_A'(1)\pmod {p^{2h+1}}.
 \tag{7}
$$
Every alternative lift of indices changes the left side by a multiple of its modulus. In particular the valuation of a nonzero original $r_p$ is $2v_p(Q_A'(1))$ for all sufficiently large inert $p$. The original coefficient is nonzero precisely when $M_{p,n}$ is nonzero modulo $p^n$ at some odd layer, whose index may depend on $p$. In particular a nonzero unsquared first-layer moment modulo $p$ is sufficient for finiteness of the entire usual primary group. This comparison makes no assumption on the original Selmer dimension. A fixed-height formula that gives a nonzero test on known rational points does not by itself prove that $Q_A'(1)\ne0$ for infinitely many $p$.


## A real choice for the complete definite torus sums

In $D=K\oplus Kj$ use the normalizer $j$ with $j^2=-1$, at the finite good places viewed in the maximal order $\mathcal O_K+\mathcal O_K j$. Take a common sufficiently fine old level stable under right conjugation by $j_{\mathrm{old}}$ at $2,3$. On the $K$-valued definite test space put
$
 J_D f(g)=\overline{f(g j_{\mathrm{old}}^{-1})}.
$
This is a semilinear involution: the central characters are trivial and the local square is central. It preserves the old toric type. Indeed right conjugation by $j$ takes $u$ to $\bar u$, which represents $u^{-1}$ modulo the rational center, whereas coefficient conjugation takes the finite-order character to its inverse once more. The spaces of tests used above are stable under this action. Given a test with nonzero old toric functional, the two fixed tests $f+J_D f$ and $\sqrt{-3}(f-J_D f)$ span its original $K$-line together with its conjugate, so at least one has nonzero functional. The fixed auxiliary factors change by one nonzero algebraic scalar on the product of the one-dimensional local torus functionals. All wild anticyclotomic characters here are trivial at the two old tori, so this scalar is independent of $p,\theta,n$. Use these real choices for both sources.

Write $j=\lambda_p c$ in $\mathrm{End}_{\mathbf Q_p}(K_p)$, where $c$ is field conjugation and $N(\lambda_p)=-1$. The local frame can be taken integral, so $\lambda_p$ is a unit. In the conjugate of the torus period replace $u$ by $\bar u$. The old character and its conjugate then cancel their two inversions. Left translation by the rational $j$ takes $\bar u$ back to $u$. Its components away from $2,3,p$ preserve the spherical vectors. At the old places the remaining right operation is exactly $J_D$. At $p$ the lattice $\mathbf Z_p+p^m\mathcal O_{K_p}$ is preserved by $c$, so the transformed vertex differs from the chosen one by the single unit $\lambda_p$ or its inverse under right-ideal convention. This gives exactly the same group-ring translation for both $i=A,B$, at all levels; the units $\lambda_p$ do not depend on $m$. The signed divisors $D_n$ are reciprocal polynomials up to the *same* monomial for the two sources. Thus their quotient $P$ satisfies $\sigma_\Phi\iota P=P$ by finite evaluations and Weierstrass preparation. One can alternatively change the local basis by a unit to make $\lambda_p$ a Teichmüller unit of norm $-1$, since the ratio of the two choices is a norm-one unit and integral Hilbert 90 applies in the unramified quadratic extension. This only translates both periods by the same element.

In these fixed old normalizations $s^{-d}R=c_D P^2$ for a fixed positive rational $c_D$, and $P'(1)$ is anti-invariant under $\sigma_\Phi$. The fixed real scalar is recovered by evaluating on high matched characters for two distinct research primes exactly as above. This sharpens the norm formula without establishing its nonvanishing.

[Local signs and the general Waldspurger formula, Cai–Shu–Tian, §1C](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf). [BKO, signed interpolation](https://doi.org/10.1017/S147474802300021X).