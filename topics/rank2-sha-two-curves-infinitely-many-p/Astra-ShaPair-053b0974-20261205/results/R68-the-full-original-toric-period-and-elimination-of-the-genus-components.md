# A full original toric period by depletion at all good split places

This supplements the R65 Serre–Tate and R67 Artin packet comparisons. The following comparison involves one *fixed* vector and the complete original CM jet for every $n\equiv0\bmod4$. Write $K=\mathbf Q(i)$, $D=137\cdot219$, $\tau(a)=a(\sqrt[4]D)/\sqrt[4]D$ on $G_K$, and $\pi_0^B={\rm JL}^{-1}{\rm AI}_{K/\mathbf Q}\tau$. Write $\rho_j=\psi_j/|\psi_j|$ with $\psi_j$ the actual algebraic CM character of $E_j$, and use the orientation in which $\psi_1(\bar{\mathfrak l})=\bar\pi$ is the unit root at the chosen ordinary embedding. Let
$$
 \xi_n=\rho_{137}^{2n+1}\tau^{-1},\qquad
 \xi_n^{\rm ar}=\psi_{137}^{2n+1}{\rm Nm}^{-n}\tau^{-1}.
\tag{1}
$$
The toric character is written on the integration side below, so a vector of inverse compact type survives. Equivalently one may conjugate all the characters and exchange the two primes over a rational split prime.

There exists a single adelic vector $F\in\pi_0^B$, agreeing on the norm-one component with the original crossed theta with all its old marks, with
$$
               P_{137,n}P_{219,n}
                    =2\,{\cal P}_{\xi_n}(F^{(n)})\qquad (4\mid n).
\tag{2}
$$
Give both compact torus quotients Haar probability. $F^{(n)}$ denotes the weight-$2n+1$ vector obtained by the original flat-frame Schwarz jet: at the original CM point the scalar is the $n$-th $u$-derivative of the R65 section. One can equivalently employ Lie raising with the fixed scalar converting its value to that derivative; the *same* scalar applies to every finite translate. In (2) the torus is the full $K^\times$-torus modulo the rational centre. Its Rankin Euler product in the algebraic convention is
$$
 L({\rm AI}\tau/K\otimes\xi_n^{\rm ar},1)
     =L(\psi_{137}^{2n+1},n+1)\,L(\psi_{219}^{2n+1},n+1).
\tag{3}
$$
In particular the $n=0$ factors have the original weight two. Outside the fixed old support the character identity giving (3) is clear from $\tau^2=\chi_D\circ N$ and $\psi_{219}=\psi_{137}(\chi_D\circ N)$; the same global Hecke character identity gives the primitive local factors also at the ramified places. Formula (2) is a period, not the square of a central value.

## A fixed extension and the finite genus sum

Start with the normalized extension in $\pi_0^B$ of the marked function from the Artin supplement. Because $\tau^c=\tau(\chi_D\circ N)$, multiplication on $B^\times(\mathbf Q)\backslash B^\times(\mathbf A)$ by $\chi_D({\rm nrd}\,g)$ preserves its entire automorphic representation: this is the actual normalized self-twist, using multiplicity one for $B^\times$. Average the extension with its multiple:
$$
             F(g)=\tfrac12(1+\chi_D({\rm nrd}\,g))F_{\rm ext}(g).
$$
This changes no value on the whole norm-one group, and introduces no $n$- or study-prime dependence. Give the raising vector and torus integration fixed reciprocal angular conventions. The central character of $\xi_n$ compensates the central character of $\pi_0$: $\rho_{137}|_{\mathbf A^\times}=\chi_{-4}$ and the central character of ${\rm AI}\tau$ is $\chi_{-4}\tau|_{\mathbf A^\times}$.

Set $C=K^\times\mathbf A_{\mathbf Q}^\times\backslash\mathbf A_K^\times$, a compact abelian group. Hilbert 90 identifies the quotient torus with $T^1$ by $z\mapsto z/\bar z$, but the natural map from $T^1$ into the quotient is then the square map. This holds on the rational and adelic quotients (the local unit solutions of Hilbert 90 suffice at almost all places). Hence normalized Haar on the norm-one source maps to normalized Haar on the closed subgroup $C^2$. For the smooth finite-vector and the matching infinity type, the torus function $F^{(n)}(t)\xi_n(t)$ is smooth and constant on an open subgroup of finite index in $C$. Indeed the infinity characters cancel, prime-to-level compact units act trivially, and only finitely many compact old unit characters remain. The exact finite Fourier identity for this quotient is
$$
 P_{137,n}P_{219,n}
  =\int_{C^2}F^{(n)}(t)\xi_n(t)\,dt
  =\sum_{\gamma\in\widehat C[2]} A_{\gamma,n},\qquad
 A_{\gamma,n}=\int_C F^{(n)}(t)\xi_n(t)\gamma(t)\,dt .
\tag{4}
$$
Here $1$ on the left integral's normalization means probability on $C^2$, independent of any possibly infinite index before passing to a finite quotient. The first identity is the actual original norm-one period from the Artin supplement; it includes the two division places. Every contributing $\gamma$ is $\eta\circ N$ for a quadratic Dirichlet character $\eta$, modulo $\chi_{-4}$: the order-two character on $G_K$ is invariant under conjugation, so extends quadratically to $G_{\mathbf Q}=G_K\rtimes\langle c\rangle$ by taking either sign on a complex conjugation $c$. Conversely these characters are trivial on the rational idelic centre. The finite support in (4) depends only on the finite level of $F$ and the compact types of $\xi_n$; these types are fixed for $4\mid n$. Enlarge the support by pairs under $\chi_D\circ N$, using zeros when necessary. The normalized self-twist ensures the exact equality
$$
               A_{\gamma(\chi_D\circ N),n}=A_{\gamma,n}.
\tag{5}
$$

## The same toric integrals after auxiliary depletion

At any sufficiently large rational prime $\ell$ split in $K$, the local vector is spherical and the central character on a uniformizer is one. Use a split torus basis adapted to the ordinary CM directions. Write $h=\operatorname{diag}(\ell^{-1},1)$ and $n(x)=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)$. In the normalized spherical convention $T_\ell v=a_\ell v$ has neighbour sum $\ell^{1/2}a_\ell v$, $a_\ell=\tau(\mathfrak l)+\tau(\bar{\mathfrak l})$. The genuinely $\ell$-depleted vector on the ordinary disk is
$$
 \left(1-\ell^{-1}\!\sum_{j\bmod\ell} n(j/\ell)\right)v
 =
 \left(1-a_\ell\ell^{-1/2}h+\omega(\ell)\ell^{-1}h^2\right)v .
\tag{6}
$$
Indeed $n(j/\ell)=h\,n(j)\,h^{-1}$; the $\ell+1$ neighbours are $n(j)h^{-1}$ and ${\rm diag}(1,\ell)$, the latter becoming the central $\ell$ times $h^2$ after multiplication by $h$. In (6) at our split primes $\omega(\ell)=1$. These formulas are identities of the local representation and work at weight one.

To verify which disk operation (6) denotes, in a split ordinary rank-two Morita frame the canonical quotient sends $q$ to $q^\ell$. Pull back its $\ell$ canonical inverse choices: the coordinates are $q\zeta_\ell^j$; on the rational Tate lattice the choice of a lift of the étale basis differs by $j/\ell$ times the connected basis, exactly the upper unipotents of (6). Changing compatible root generator permutes the $\ell$ terms. Equivalently this is the $1-VU$ formula for multiplication of the Serre–Tate Amice measure by $1_{\mathbf Z_\ell^\times}$; see E. Brooks, *Shimura curves and special values of p-adic L-functions*, §3.6 and Prop. 4.17, and A. Burungale, *On the non-triviality of the p-adic Abel–Jacobi image of generalised Heegner cycles*, §5.1, (5.2)–(5.4). The local calculation uses only smooth split spherical level and the normalized weight; no higher-weight global nonvanishing theorem is used. Every $n(j/\ell)$ has determinant one. The extension and the normalized self-twist agree with the original marked section on the *whole* $B^1(\mathbf A)$, so these actual translates preserve the original choice on every norm-one component. At roots of unity one evaluates the bounded Amice expansion in $q-1$. One must not substitute $\log\zeta_\ell=0$ term by term into $H(\Omega^2\log q)$, whose original additive expansion need not converge on that boundary. For the R65 mixed coordinate $q_{12}$, the alternating pairing and p-adic Morita frame identify this one-dimensional group of choices with a nonzero unit change of $j$, because $q_{12}$ is a primitive formal-group coordinate by the ST supplement. In particular the same mean is used in the marked disc as in (6).

On the full toric integral right translation by an element of the torus multiplies by the inverse of its integration character. Modulo the centre $h$ is the étale uniformizer $\bar{\mathfrak l}$, with the orientation fixed above, so the linear multiplier for $a_\ell$ in (6) is
$$
      \ell^{-1/2}(\xi_n\gamma)(\bar{\mathfrak l})^{-1}
       =u_\ell\,\chi_{137}(\ell)\tau(\bar{\mathfrak l})\eta(\ell),
       \qquad u_\ell=\ell^n/\bar\pi^{\,2n+1}.
\tag{7}
$$
The marking can be checked geometrically in place of the adelic orientation: the canonical isogeny is multiplication by the connected generator $\pi$ on both old elliptic factors. Transport of either Igusa differential gives $\Omega'=\pi\Omega/\ell=\Omega/\bar\pi$, and $(q\partial_q)^n$ across canonical quotient gives $\ell^n$. Thus the weight-one plus two-differentials-per-raise factor is exactly $u_\ell$, not its conjugate. The remaining factors in (7) are the good Frobenius values of the specified full Hecke characters. All these computations use the same original source normalization. The two local operations in (6) translate *within* the split torus. Therefore they introduce no new ramified characters into the toric Fourier sum, even though the depleted vector on the whole group has level at $\ell$.

The sum (4) for the depleted vector is therefore
$$
 \sum_{\eta}
 (1-\eta(\ell)\chi_{137}(\ell)u_\ell)
 (1-\eta(\ell)\chi_{219}(\ell)u_\ell) A_{\eta\circ N,n},
\tag{8}
$$
since $a_\ell\tau(\bar{\mathfrak l})=1+\chi_D(\ell)$ and $\tau(\bar{\mathfrak l})^2=\chi_D(\ell)$.
On the *same* norm-one source the ST comparison of R65 and its two original annular identities give instead
$$
 (1-\chi_{137}(\ell)u_\ell)(1-\chi_{219}(\ell)u_\ell)
                   P_{137,n}P_{219,n}.                              \tag{9}
$$
For $n>0$ this follows immediately by summing the original $\ell^h$-annuli as convergent moments. For $n=0$, the two separate unit masses and whole masses are zero, giving (9) without summing any nonconvergent geometric series. In using (9) on the entire norm-one compact integral, the prescribed compact left eigencharacter is preserved: away from $\ell$ it is unchanged and at $\ell$ (6) restricted to the torus is a combination of torus translations of an unramified vector. At infinity the same raising functional is used. Thus the norm-one integral itself equals the depleted value at the original CM centre, by the class number one argument.

The comparison is in characteristic zero. For example all torus jets in (8) can be evaluated as a finite sum of CM jets in transported frames, using the same horizontal conjugate CM line. The formal de Rham raising over the field of the CM marks agrees with its ordinary unit-root realization at every such $\ell$, as proved for the original frame in the ST supplement; transport by those finitely many finite torus maps gives the identical assertion there. The finite character phases lie in a finite algebraic field. If the chosen lift is expressed as a complex linear combination of fixed algebraic sections, one may take an algebraic lift instead: in a fine finite level the Hecke-isotypic and normalized self-twist subspaces are cut out over $\overline{\mathbf Q}$, the restriction to the identity component is algebraic, and the prescribed section there descends by the jet argument in the ST supplement. Solvability of this system of linear equations over $\mathbf C$ gives solvability over $\overline{\mathbf Q}$. Standard fixed choices of archimedean or Igusa periods for all terms multiply (8) and (9) by the same factor. Thus they can be compared for varying $\ell$ with the *same* $A_{\gamma,n}$.

## Genus elimination

For $\ell$ splitting completely in $K(\sqrt D)$, substitute (4) into (9) and compare (8). The constant and quadratic terms cancel identically. Since $\chi_{137}(\ell)=\chi_{219}(\ell)=\pm1$ and $u_\ell\ne0$, the exact remaining equality is
$$
       \sum_\eta\eta(\ell)A_{\eta\circ N,n}
          =\sum_\eta A_{\eta\circ N,n}.
\tag{10}
$$
By Chebotarev these are all evaluations of the finite quadratic character group restricted to $G_{K(\sqrt D)}$. Fourier orthogonality shows the sum of the coefficients in every nontrivial restriction class is zero. Quadratic Dirichlet characters restricting trivially to this subgroup are precisely $1,\chi_{-4},\chi_D,\chi_{-4}\chi_D$. Modulo $\chi_{-4}$, each class thus consists of the pair $\gamma,\gamma(\chi_D\circ N)$. Their values agree by (5); each nontrivial-class value vanishes separately. The trivial class is $1,\chi_D\circ N$ on $C$, distinct because $D$ and $-1$ are independent square classes. Equations (4)–(5) give (2).

This identifies one full toric period on the fixed marked extension, including its genus normalization. The auxiliary primes in (10) compare fixed characteristic-zero periods; they do not certify shallow Mellin order at those study primes. The original nonvanishing problem remains the leading order of the authentic ordinary Mellin function of R65.

## References and scope

The local spherical-neighbour identity (6) was proved directly above. The compatibility of the ordinary disk operation with the Serre–Tate coordinate is also given in the following published sources. Their global nonvanishing theorems are not invoked for weight one or for the original low Mellin order.

- E. H. Brooks, *Shimura Curves and Special Values of p-adic L-functions*, Int. Math. Res. Not. **2015** (12), 4177–4241, §3.6 and Proposition 4.17, [published article](https://doi.org/10.1093/imrn/rnu062).
- A. A. Burungale, *On the non-triviality of the p-adic Abel–Jacobi image of generalised Heegner cycles modulo p, II: Shimura curves*, J. Inst. Math. Jussieu **16** (2017), 189–222, §3.3 and §5.1, Lemma 5.2 and equations (5.2)–(5.4), [published article](https://doi.org/10.1017/S147474801500016X), [author manuscript](https://arxiv.org/abs/1504.02342).
