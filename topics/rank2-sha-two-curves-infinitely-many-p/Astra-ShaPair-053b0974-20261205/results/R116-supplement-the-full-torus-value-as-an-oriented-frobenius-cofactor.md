# The full torus value as an oriented Frobenius cofactor

Use the fixed one-motive
$$
                       M=[\mathbf Z\xrightarrow{\,1\mapsto v\,}J]
$$
of R112 and R116, with its given torus orientation. This result concerns the actual geometric target. It does not identify the original Brandt moment with that target.

Let $Q$ be a good split auxiliary prime and let $m\mid Q-1$. The torsion realization $V_m=M[m]$ has its canonical filtration
$$
                  \mu_m\ \subset\ J[m]\ \subset\ V_m ,
$$
with successive quotients $\mu_m,E[m],\mathbf Z/m$. All are taken on the reduction over $\overline{\mathbf F}_Q$; $V_m$ is free of rank four over $\mathbf Z/m$. The Frobenius $F$ acts trivially on the first and last quotients. Thus $F-1$ induces a map between rank-three modules
$$
                      D_{Q,m}:V_m/\mu_m\longrightarrow J[m].
 \tag{1}
$$
The determinant of this map canonically belongs to $\mu_m$: the two copies of $\det E[m]$ cancel, and the last quotient has its distinguished generator $1$. Equivalently one may use the Weil pairing to orient those two copies simultaneously.

The exact identity is
$$
                         \det D_{Q,m}=Z_Q^{(Q-1)/m}\quad\hbox{in }\mu_m.
 \tag{2}
$$
In particular $m=Q-1$ recovers the entire $Z_Q\in\mathbf F_Q^\times$ as this oriented cofactor of the torsion realization of a single fixed one-motive. No inverse of $\#E(\mathbf F_Q)$ is used.

## Proof

Temporarily choose bases compatible with the filtration, and a generator of $\mu_m$. Then
$$
        F=
        \begin{pmatrix}
         1&r&t\\
         0&a&s\\
         0&0&1
        \end{pmatrix},\qquad
        \det a=1,\quad \operatorname{tr}a=a_Q\pmod m ,
 \tag{3}
$$
where the middle block has size two. Put $N=Q+1-a_Q$. In the quotient and submodule bases of (1), expansion of the determinant gives
$$
          \det D_{Q,m}=N t+r\,\operatorname{adj}(1-a)s.
 \tag{4}
$$
Indeed moving the first row past the two elliptic rows has even sign, and the block determinant of
$\left(\begin{smallmatrix}a-1&s\\r&t\end{smallmatrix}\right)$ is
$\det(a-1)t-r\operatorname{adj}(a-1)s$. This polynomial calculation works over $\mathbf Z/m$, with no assumption that $a-1$ is invertible. The characteristic equation of the two-by-two block gives
$$
                  1-a^{-1}=\operatorname{adj}(1-a).
 \tag{5}
$$

The canonical character $\chi_Q=F_J+V_J-[a_Q]$ of R116 has torus degree $N$. Since $Q=1\bmod m$ and $FV=[Q]$, its restriction to $J[m]$ has top row
$$
                         \big(N,\ r(1-a^{-1})\big).
 \tag{6}
$$
The elliptic row is zero by the characteristic equation. Choose an actual point $\widetilde v\in J(\overline{\mathbf F}_Q)$ with $[m]\widetilde v=v$. It specifies the last basis lift in (3); its Kummer difference
$c=(F-1)\widetilde v$ has coordinates $(t,s)\in J[m]$. Equations (4)–(6) give $\chi_Q(c)=\det D_{Q,m}$. On the other hand $\chi_Q$ is defined over $\mathbf F_Q$, and
$$
 \chi_Q(c)
   =\frac{F(\chi_Q(\widetilde v))}{\chi_Q(\widetilde v)}
   =\chi_Q(\widetilde v)^{Q-1}
   =\chi_Q(v)^{(Q-1)/m}
   =Z_Q^{(Q-1)/m}.
$$
This proves (2). Both (1) and its determinant-line orientation were defined without a splitting, so the temporary basis choices have disappeared.

For a study prime $p\mid Q-1$, a central translation of the division fibre adds its scalar $z$ to $t$. Consequently the cofactor changes by $Nz$. On the useful Frobenius classes of R112, $N=4\bmod p$ is a unit. This is the exact nontrivial central response on the geometric side used in R116.

## Why ordinary residual Frobenius traces do not supply this response

Over a base containing $\mu_p$, the Heisenberg centre $Z_p$ of the finite R112 extension is central of order $p$. In any finite-dimensional characteristic-$p$ representation, its generator acts unipotently. Filter the representation by the kernels of successive powers of this unipotent operator minus the identity. These subspaces are stable under the whole group, and the centre acts trivially on every successive quotient. Therefore, for every group element $\gamma$ and $z\in Z_p$,
$$
               \det(X-\rho(z\gamma))=\det(X-\rho(\gamma)).
 \tag{7}
$$
In particular ordinary residual traces, in any fixed number of such representations, have no central variation. The cofactor (1) retains the two marked end quotients of the one-motive and is not such a trace.

There is also a characteristic-zero dimension restriction for representations factoring through this finite Heisenberg group. Its translation quotient is the four-dimensional symplectic $\mathbf F_p$-space formed by the independent row and column Kummer coordinates. An irreducible representation with nontrivial central character has dimension at least $p^2$. To see this directly, take a two-dimensional Lagrangian subgroup of the translation quotient and its central inverse image. The inverse image is abelian, so choose a weight vector for it. Conjugation by a complementary Lagrangian produces $p^2$ distinct weights, since the central commutator pairing is perfect and its character is nontrivial. The corresponding vectors are linearly independent. Thus a fixed four-dimensional characteristic-zero finite-image representation cannot have nontrivial central character for large $p$. This assertion does not apply to a general infinite-image étale cohomology representation or to the flagged cofactor above.

The remaining sufficient comparison is still the one in [R116](R116-the-canonical-central-local-target-and-a-weaker-sufficient-comparison.md): the original weighted Brandt first moment must have a nonzero response on these central fibres. Formula (2) fixes its geometric comparison target at every divisor of $Q-1$, but does not prove that comparison.

References within this session: [R112](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md) for the full joint Kummer translations and central commutator, and [R116](R116-the-canonical-central-local-target-and-a-weaker-sufficient-comparison.md) for the canonical finite-field character and the precise usual-Selmer consequence.
