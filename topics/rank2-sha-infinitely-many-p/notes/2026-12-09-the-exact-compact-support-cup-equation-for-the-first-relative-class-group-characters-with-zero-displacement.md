# The exact compact-support cup equation for the first relative class-group characters with zero displacement

Retain $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large inert $p$. Set $T=\mathcal O_{K_p}(\alpha)$, $S_n=\mathcal O_{K_p}/p^n$, $T_n=T/p^n$ and $Z_n=S_n(\alpha_n^2)$. Use the fields $V_n=K(E[p^n])$, $X_n$ cut out by the primitive strict Mordell–Weil class $x_n$, the groups $G_n$, $B$, and the $G_n$-module
$$
Y_n=\operatorname{Hom}_{G_n}(I_B\mathrm{Cl}(X_n)_p/
                       I_B^2\mathrm{Cl}(X_n)_p,Z_n)
$$
of [the weight-four decomposition](2026-12-09-the-weight-four-summand-and-the-character-deformation-in-the-first-relative-class-group-of-the-strict-mordell-weil-field.md). In that note $c:Y_n\to\operatorname{Hom}(G_n,S_n)$ is the displacement of the second row of the alternating commutator. Write $\Sigma=\{2,3,5,p,\infty\}$ in $K$, $M_n=H_c^1(\mathcal O_{K,\Sigma},T_n)$ with modified complex places, and $D=\mathrm{Cl}(V_n)_p$. Vanishing of local invariants and the strict class-field identification give $M_n=\operatorname{Hom}_{G_n}(D,T_n)$. Put
$$
 \partial_{x_n}(y)=x_n\cup y\ \in\
               H_c^2(\mathcal O_{K,\Sigma},Z_n)\simeq S_n .              \tag{1}
$$
Here the cup uses the compact-support lift in the second argument, equivalently the boundary of $0\to Z_n\to T_{x,n}\to T_n\to0$, where $T_{x,n}$ is obtained by tensoring $T_n$ with the extension of the trivial module by $T_n$ given by $x_n$. A change of sign for the boundary does not affect its kernel. The target in (1) follows by reduction from the integral Poitou–Tate calculation for the two adjoint summands: $H_c^2(Z)=\mathcal O_{K_p}$ and $H_c^3(Z)=0$ since its Tate dual has no invariant elements. See [the marked Heisenberg note](2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md).

For every $n$ one has the isomorphism and length formula
$$
 \ker(c)\simeq\ker(\partial_{x_n}:M_n\to S_n)/S_n x_n,\qquad
 \ell_{\mathcal O}(\ker c)=\ell_{\mathcal O}M_n-n-
                            \ell_{\mathcal O}\operatorname{im}\partial_{x_n}.
                                                                        \tag{2}
$$
In particular $0\le\ell_{\mathcal O}\operatorname{im}\partial_{x_n}\le n$. This identifies the last undetermined term in this specific class-group calculation with a single compact-support cup. The proof has two integral descent steps.

## The whole required tame part of the base class group vanishes

Write $\omega=\alpha|_\Delta$ for the Teichmüller character of $\Delta=\mu_{p^2-1}\subset G_n$. The entire $\omega^2$-part of $\mathcal O\otimes_{\mathbf Z_p}D$ is zero. In fact a nonzero such part would have a nonzero quotient modulo $p$ and the augmentation ideal of the wild $p$-group $G_n/\Delta$, by Nakayama for its finite local residue group ring. This gives a $G_n$-equivariant map from $D$ to $S_1(\alpha_1^2)$. The same descent as in the marked Heisenberg note works with this mod-$p$ target over $V_n$ for arbitrary $n$: central tame scalars give global inflation–restriction, an unramified value at $p$ over $V_n$ is killed by inertia, and the old inertia has order prime to $p$. The resulting class is in the residual adjoint square Selmer group, which is zero for every sufficiently large $p$ by Diamond–Flach–Guo for both integral adjoint factors as in that note. There is no comparison of two different levels via a possibly noninjective norm. The identical argument, using the central twist of $\eta(3z)^8$ in the preceding note and Kato's integral Theorem 14.2(2), also kills the entire tame type $\omega^{2-p}$.

In particular both $\operatorname{Hom}_{\mathbf Z_p}(D,Z_n)$ and $\operatorname{Ext}^1_{\mathbf Z_p}(D,Z_n)$ have zero $\Delta$-invariants. To see the assertion for Ext, extend scalars to $\mathcal O$, which is finite étale, decompose into the tame idempotents and compute Ext in each summand. No assumption of wild semisimplicity is involved.

## From an alternating commutator to a strictly unramified lift

Write $U=\operatorname{Gal}(V_n^{\rm ur,p}/V_n)$ for the maximal everywhere unramified pro-$p$ group and $\widehat U=\operatorname{Gal}(V_n^{\rm ur,p}/K)$. Let $\gamma_j U$ be its closed lower central series. From the commutator construction in the preceding note, any $f\in\ker c$ yields $y\in M_n/S_nx_n$ and a $G_n$-equivariant character $\lambda:\gamma_2 U/\gamma_3 U\to Z_n$ whose value on $[a,b]$ is
$$
                        x_n(a)y(b)-x_n(b)y(a).                         \tag{3}
$$
Indeed the character on the $\omega^2$ piece of $IA/I^2A$ inflates to the corresponding piece of $\gamma_2U/\gamma_3U$, and is extended by zero on the other tame types. All classes on $D$ on the right are evaluated on the image of $a,b$. Conversely the form determines $f$ and determines $y$ modulo $S_nx_n$, since $x_n$ is surjective.

The finite abelian group $D=U^{\mathrm{ab}}$ acts trivially on $Z_n$ over $V_n$. For a trivial coefficient the central-extension exact sequence reads
$$
 0\longrightarrow \operatorname{Ext}^1_{\mathbf Z_p}(D,Z_n)
 \longrightarrow H^2(D,Z_n)
 \longrightarrow\operatorname{Hom}_{\mathbf Z_p}(\bigwedge\nolimits^2D,Z_n)
 \longrightarrow0 .
$$
The last map records the commutator. The transgression of $\lambda$ for $U\to D$ and $x_n\cup y$ have the same image there, after the common transgression sign in (3). Their difference is $\Delta$-invariant and its Ext group has zero invariant part. These classes agree up to that sign, so inflation of $x_n\cup y$ to $H^2(U,Z_n)$ is zero.

Both adjacent characters lift uniquely to $H^1(\widehat U,T_n)$ by their equivariance and the central tame action. The restriction $H^2(\widehat U,Z_n)\to H^2(U,Z_n)$ is injective: in Hochschild–Serre the possible kernel pieces are subquotients of $H^2(G_n,Z_n)$ and $H^1(G_n,\operatorname{Hom}(D,Z_n))$. The first is zero by the nontrivial tame character of $Z_n$, the second by $\operatorname{Hom}(D,Z_n)^\Delta=0$ and $|\Delta|$ prime to $p$. Thus a global lift of $y$ to $H^1(\widehat U,T_{x,n})$ exists.

It remains to verify the strict local condition for this lift. At the places above $p,2,3,5$, both adjacent entries are zero locally, and the restriction of $T_{x,n}$ splits after a local change of section. Its remaining class is a $Z_n$-valued class unramified over $V_n$, since the constructed extension factors through $\widehat U$. The inertia action of $\alpha_n^2$ is nontrivial of order prime to $p$ on a subgroup at each of these places: use Lubin–Tate at $p$ and the nontrivial cubic inertia at each old place. The unramified value over $V_n$ therefore vanishes, since inertia acts trivially on the residue quotient. Its descent is locally zero by the same scalar argument in the abelian local decomposition group of $V_n/K$. Away from $\Sigma$ the lift is unramified. It is consequently a compact-support lift over $K$, proving $\partial_{x_n}(y)=0$.

Conversely, if $\partial_{x_n}(y)=0$, choose a strict lift to $T_{x,n}$. Its triangular representation over $V_n$ is everywhere unramified and has adjacent entries $x_n,y$. Its central commutator is (3); the subgroup fixing $X_n$ is abelian in this representation and its commutator with $U$ is central. Hence (3) gives an element of $Y_n$ with zero displacement. It is independent of the chosen lift, being determined by the two adjacent entries. Replacing $y$ by $y+s x_n$ has no effect. Finally $\partial_{x_n}(x_n)=0$ by the square cochain $x_n^2/2$ with its strict local splittings. These two constructions are inverse, proving (2).

By compact-support duality the last term of (2) can also be read by pairing (1) with a generator of the relaxed adjoint-dual group for $\bar\alpha/\alpha$. Its size can change the length by at most one copy of $S_n$. If the strict lattice has rank $1+b$ with $b\ge2$, the kernel of a single row already contains at least $b-1$ independent directions modulo the known line after passing to the fraction field. An independent bound on these classes at an unbounded set of study primes is still required.
