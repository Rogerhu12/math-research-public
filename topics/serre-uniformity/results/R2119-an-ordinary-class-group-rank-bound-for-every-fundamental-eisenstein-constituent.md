# An ordinary class group rank bound for every fundamental Eisenstein constituent

**Proved.** Let $p>67$ and let $f$ be a weight-two newform of exact level $2p^2$ with trivial character. Write $K_f$ for its coefficient field and $A_f/\mathbf Q$ for the associated simple modular abelian variety. Assume the following two conditions.

* At some prime $\mathfrak p\mid p$ of $K_f$, the residual semisimplification is $1\oplus\bar\chi_p$.
* Its local type at $p$ is the tame cuspidal type with character
  $$
          \theta(a)=\operatorname{Teich}(a/a^p)
                \quad(a\in\mathbf F_{p^2}^{\times}),
  $$
  or its inverse.

Let $L/\mathbf Q$ be an $S_3$ extension unramified at $p$, let $F$ be one of its non-Galois cubic subfields, and let $S_F$ be the set of primes of $F$ above two. Put
$$
 m_f=\dim_{K_f}\operatorname{Hom}_{S_3}
            \big(\mathrm{std},A_f(L)\otimes_{\mathbf Z}\mathbf Q\big),
 \qquad r_p C=\dim_{\mathbf F_p}C[p].
$$
The coefficient field acts on the Hom space in this definition. Then
$$
 m_f\le r_1(F)+r_2(F)-2+\#S_F+
                   r_p\operatorname{Cl}(F)+
                   r_p\operatorname{Cl}(\mathcal O_F[1/2]).        \tag{1}
$$
In particular, if $F$ has signature $(1,1)$, has a unique prime above two, and $p\nmid h(F)$, then
$$
                                    m_f\le1.                      \tag{2}
$$
For
$$
       B_f=\ker\big(\operatorname{Tr}\colon
                 \operatorname{Res}_{F/\mathbf Q}A_f\longrightarrow A_f
                    \big)^0,\qquad d=[K_f:\mathbf Q],
$$
one has $\dim B_f=2d$ and $\operatorname{rank}B_f(\mathbf Q)=d\,m_f$.
Thus (2) supplies a strict rank-versus-dimension inequality.

Neither a non-Wieferich hypothesis nor uniqueness of the Eisenstein eigensystem is required. The proof applies separately to each $f$ with the stated two properties.

## 1. A finite-flat discriminant lemma

Let $k/\mathbf Q_p$ be unramified and let $V/k$ be a tame extension of ramification index $e=p+1$, with any unramified part. Suppose a class
$$
                              c\in H^1(k,\mathbf F_p)
$$
becomes a torsor under a finite flat group scheme $\mathcal C/\mathcal O_V$ whose generic fiber is the constant group $\mathbf F_p$. Then $c$ is unramified.

Here and below valuations on local extensions have integral normalization. The Tate–Oort classification gives
$$
                    \mathcal C=\operatorname{Spec}
                           \mathcal O_V[X]/(X^p-aX),
                    \qquad 0\le v_V(a)\le e .
$$
Its constant generic fiber has a nonzero rational root, so $p-1$ divides $v_V(a)$. As $p>3$ and $e=p+1$, the only possibilities are $0,p-1$. Hence the discriminant exponent of this algebra is
$$
                         p\,v_V(a)\le p(p-1).                     \tag{3}
$$
The polynomial discriminant is
$\pm(p-1)^{p-1}a^p$. A finite flat $\mathcal C$-torsor has the same discriminant ideal. Indeed it becomes isomorphic to $\mathcal C$ after a faithfully flat base change, and discriminants of finite locally free algebras commute with that base change.

Suppose instead that $c$ is ramified. Its field $k'/k$ is totally ramified cyclic of degree $p$. The zeroth and first ramification groups both have order $p$, so the different exponent satisfies
$$
                              d(k'/k)\ge2(p-1).
$$
In the compositum $V'=Vk'$, the extensions $V/k$ and $V'/k'$ have the same tame ramification index $e$. Comparing the different in the two towers gives
$$
                    d(V'/V)=e\,d(k'/k)-(p-1)(e-1)
                                      \ge(p-1)(e+1)
                                      =(p-1)(p+2).                 \tag{4}
$$
One may first remove the unramified part of $V/k$ in this calculation. The field $V'/V$ is still totally ramified of degree $p$. Its field discriminant therefore has exponent (4). Any finite flat torsor algebra with that generic field is an order in its integer ring and has discriminant exponent at least the field discriminant. This contradicts (3).

The classification used here is John Tate and Frans Oort, *Group schemes of prime order*, Annales scientifiques de l'École Normale Supérieure 3 (1970), 1–21, [Theorem 2 and its complete-local-ring specialization](https://www.numdam.org/item/ASENS_1970_4_3_1_1_0.pdf). The different identities are the elementary tower formula and ramification-group formula, as in J.-P. Serre, *Local Fields*, Chapters III–IV. No estimate for a $p$-adic regulator is used.

The same conclusion holds for a constant finite field $\kappa$ as coefficient group. Push a finite flat torsor under a model of the additive group of $\kappa$ through the quotient by the flat closure of the kernel of each nonzero $\mathbf F_p$-linear functional $\kappa\to\mathbf F_p$. Each quotient has order $p$, so the preceding argument proves unramifiedness of every coordinate of the class.

## 2. An isogenous lattice with a constant submodule

Put $\mathcal O=\mathcal O_{K_f,\mathfrak p}$ and let $\kappa$ be its residue field. Up to a $\mathbf Q$-isogeny, one may arrange that the maximal order of $K_f$ acts integrally and that the residual module has an exact sequence
$$
                     0\longrightarrow\kappa\longrightarrow G
                           \longrightarrow\kappa(1)\longrightarrow0.
                                                                    \tag{5}
$$
Here $G$ is the $\mathfrak p$-torsion of that isogenous variety.

To check the lattice assertion, start with a Galois-stable $\mathcal O$-lattice. If its reduction already has a trivial subline, nothing is needed. Otherwise its subline is $\bar\chi_p$. In a basis with that first subline, replace the lattice by the inverse image of this subline. With uniformizer $\varpi$ this replaces the basis by $e_1,\varpi e_2$ and makes the second line trivial in the new reduction. The determinant is $\bar\chi_p$, giving (5). These finite-index Galois-stable lattice changes are realized by rational isogenies. Enlarging the endomorphism order and changing a single $p$-adic component can equally be realized by taking the corresponding stable finite subgroup. Ranks over all number fields are unchanged.

There is no requirement that $\mathfrak p$ be principal. Choose an element of the global maximal order with valuation one at $\mathfrak p$ and valuation zero at the other primes above $p$, using the Chinese remainder theorem. Its multiplication isogeny has $G$ as the only $p$-primary factor of its kernel. This supplies a literal Kummer map into $H^1(L,G)$ and finite flat group models at every place of good reduction.

The local type at $p$ has inertia of order $p+1$ and zero monodromy. Its coefficient conjugates have the same inertia kernel, since their characters are primitive powers of the displayed $\theta$. Thus $A_f$ and the isogenous variety attain good reduction over a tame local extension of ramification index $p+1$. This follows from the inertia criterion for good reduction. They have good reduction outside $2,p$.

## 3. The kernel of the multiplicative Kummer map

Apply the quotient in (5) to the $\mathfrak p$-Kummer classes of rational points over $L$. The target is
$$
                     H^1(L,\kappa(1))
                              =(L^\times/L^{\times p})\otimes_{\mathbf F_p}
                                                                \kappa.
$$
As $\mu_p(L)=1$, a Kummer class in the kernel has a unique preimage
$$
                                c\in H^1(L,\kappa).                \tag{6}
$$
We prove that (6) is everywhere unramified.

At a place of $L$ above $p$, pass to an extension $V$ giving good reduction with ramification index $p+1$. The Kummer torsor of a point extends to the abelian scheme. The flat closure of the constant submodule in (5) gives a finite flat subgroup $\mathcal C\subset\mathcal G$. The quotient torsor under $\mathcal G/\mathcal C$ is trivial on the generic fiber. Its generic section extends over the integer ring by properness, so it is trivial integrally. Flat cohomology exactness supplies a $\mathcal C$-torsor lifting the Kummer class.

The field $V$ still contains no $\mu_p$, since $p-1$ does not divide $p+1$ for $p>3$. Thus this generic lift is exactly the restriction of (6). Section 1 proves that it is unramified over the original unramified completion of $L$.

At places away from $2,p$, good reduction gives finite étale models of the groups. Kummer classes and the possible boundary classes of sections of $\kappa(1)$ are unramified, so (6) is unramified there as well.

At a place above two, a ramified cyclic degree-$p$ extension would have to be tame and would require $p$ to divide $2^f-1$, where $f\le6$ is the residue degree. The inequality $p>67$ excludes this. Thus every class in $H^1(L_w,\kappa)$ is unramified there, independently of the reduction of the abelian variety.

It follows that the kernel of the multiplicative Kummer map injects into
$$
                       \operatorname{Hom}(\operatorname{Cl}(L),\kappa).
                                                                    \tag{7}
$$

## 4. The image consists of virtual units away from two

At a place above $p$, the generic fiber of the Cartier dual of
$\mathcal G/\mathcal C$ is constant. Every one of its generic sections extends over the integer ring by properness. Dualizing the resulting map from the constant group scheme gives
$$
                    \mathcal G/\mathcal C\longrightarrow
                                      \mu_p\otimes\kappa
$$
which is the desired generic isomorphism. The image of its flat first cohomology therefore lies in units modulo $p$-th powers. The tame ramification index is prime to $p$, so the same valuation condition holds before extending the local field. At good primes away from $p$ it follows from the finite étale models.

Consequently the global image is contained in
$$
 V_{S_L}(L)\otimes\kappa,\qquad
 V_{S_L}(L)=
       \{z\in L^\times/L^{\times p}\mid
                    v_w(z)=0\bmod p\text{ for }w\nmid2\}.
$$
There is an exact sequence
$$
 0\longrightarrow\mathcal O_L[1/2]^\times/
                         \mathcal O_L[1/2]^{\times p}
       \longrightarrow V_{S_L}(L)
       \longrightarrow\operatorname{Cl}(\mathcal O_L[1/2])[p]
       \longrightarrow0.                                         \tag{8}
$$
This follows by assigning to a virtual unit the ideal obtained by dividing its valuations outside two by $p$.

Equations (7)–(8) bound the standard multiplicity in the Kummer classes. The free $\mathcal O$-Mordell–Weil lattice contributes multiplicity $m_f$ after reduction, so the same bound applies to $m_f$.

## 5. Descent of the numerical bound to the cubic field

Because $p\nmid6$, all $\mathbf F_p[S_3]$ modules here are semisimple. For any such module with no trivial constituent, its standard multiplicity is its dimension of invariants under a transposition. The sign constituent has no such invariants, and a standard constituent contributes one.

Extension and norm identify the $p$-primary invariant parts of class groups with those of the fixed fields. The errors in ambiguous ideal classes and units are killed by the extension degree, which is prime to $p$. Since the class groups of $\mathbf Q$ and $\mathbf Z[1/2]$ are trivial, this gives
$$
 \begin{split}
  \operatorname{mult}_{\mathrm{std}}\operatorname{Cl}(L)[p]
                              &=r_p\operatorname{Cl}(F),\\
  \operatorname{mult}_{\mathrm{std}}
                        \operatorname{Cl}(\mathcal O_L[1/2])[p]
                              &=r_p\operatorname{Cl}(\mathcal O_F[1/2]).
 \end{split}
$$
Dualizing does not change the standard multiplicity, so the first line also applies to (7).

For the unit term, transposition invariants have rank
$r_1(F)+r_2(F)-1+\#S_F$, while full $S_3$ invariants have rank one, from the rational unit two. Their difference is
$$
                               r_1(F)+r_2(F)-2+\#S_F .
$$
There is no $p$-power root of unity in $L$. These equalities applied to (7)–(8) prove (1).

Finally the trace-zero restriction of scalars has dimension $2d$. Its rational points detect one vector per standard constituent because $F$ is the fixed field of a transposition, and the trace removes the trivial constituent. Its rank is therefore $d\,m_f$. The class-number and signature conditions stated above give (2).

For the application to original exceptional points, one still needs the actual divisor to have a nonzero projection to a constituent of the specified type. The rank bound itself imposes no such nonvanishing hypothesis. Varying cubic class groups and the quantitative control of the resulting Chabauty equations remain separate gaps.
