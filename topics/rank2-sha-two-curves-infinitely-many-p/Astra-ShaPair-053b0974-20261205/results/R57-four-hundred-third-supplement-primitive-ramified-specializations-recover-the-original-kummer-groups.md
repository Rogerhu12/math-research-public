# R57.403. The primitive ramified specializations contain the exact original Selmer groups through the congruence depth

Let $p\equiv3\bmod4$ be sufficiently large, $N=p+1$, $s=N(2m+1)/2-1$ for $m\ge0$, and $H=1+v_p(2m+1)$. Write $\varepsilon$ for the cyclotomic character. For $d=1,137,219$ take the natural rank-two integral CM lattice $T'_{d,s}$ in
$$
 V'_{d,s}=\rho(\theta(\psi_d^{2s+1}))\otimes\chi_{-p}\varepsilon^{-s}
$$
in the arithmetic convention ($\det\rho=\varepsilon^{2s+1}$). Here $\theta$ is automorphic induction from $\mathbf Q(i)$, $\chi_{-p}$ the quadratic character of discriminant $-p$. Write $A'=V'/T'$, and use the discrete Selmer group with local conditions the images of rational Bloch–Kato finite subspaces. Then
$$
 \operatorname{Sel}_{\rm BK}(\mathbf Q,A'_{d,s})[p^h]
     \simeq\operatorname{Sel}_{p^h}(E_d/\mathbf Q),\qquad
                                  1\le h\le H.                         \tag{1}
$$
This is an identification on the underlying torsion representations, preserving local conditions, including the one at $p$. It is unconditional and does not require a nonvanishing hypothesis on either original target. For $d=1$ the entire new discrete group is zero.

Along $2m+1=p^{h-1}$, for **each** such $p$ and all sufficiently large $h$ the two new target groups are **finite**. In their elementary divisor decompositions, exactly $2+c_d(p)$ cyclic factors have order at least $p^h$. The shorter cyclic factors agree individually with those of the original usual Selmer group modulo its maximal divisible subgroup. In particular these finite groups detect the entire usual obstruction and preserve the two Mordell–Weil directions, not just an inequality for the total order.

## 1. Integral comparison

Put $K=\mathbf Q(i)$ and $O=\mathbf Z_p[i]$. Realize the original Tate lattice as an $O$-line with $G_K$ acting by $\psi_d$ and complex conjugation acting semilinearly. By integral Hilbert 90 we can take the latter to be coefficient conjugation: a norm-one unit is a coboundary in the unramified quadratic extension, since one may divide a field solution by a power of $p$. Use the same model for the odd power and twists, and use coefficient conjugation to express the original via $\psi_d^c$. These are the lattices of the indicated newforms since the rational traces are the traces of the inducing characters. The odd power has trivial nebentypus as the Gaussian finite central character remains $\chi_{-4}$. The determinant after the twist is $\varepsilon$; the wedge pairing on each lattice is perfect alternating with values in $\mathbf Z_p(1)$.


The character ratio on $G_K$ is exactly
$$
     (\psi/\psi^c)^{s+1}\chi_{-p}
                      =\langle\psi/\psi^c\rangle^{N(2m+1)/2}.           \tag{2}
$$
In fact for $a=\psi(g)\bmod p$, $a^c=a^p$, and
$(a/a^p)^{N/2}=a^{-(p^2-1)/2}=(a^{p+1})^{(p-1)/2}$
is precisely the quadratic cyclotomic character. The bracket has values in $1+pO$. On complex conjugation the extra twist is $(-1)(-1)^{-s}=1$, since $s$ is odd. Thus the lattice congruence holds over $\mathbf Q$ to depth $H$, and the pairings match up to a unit by the determinant. The distinct fundamental characters of level two on inertia are exchanged by Frobenius (the unramified quadratic Lubin–Tate description at the inert prime). Thus the residual representation at $p$ is absolutely irreducible, with no local, global or dual invariants. There is no lattice ambiguity since stable lattices are homothetic in this situation.

## 2. Actual finiteness for the reference

R400 at $r=0$ proves the primitive reference center nonzero at every indicated $s$. It is the central twist by $\chi_{-p}$ of $f=\theta(\psi^{2s+1})$, since $\chi_{-4}$ is the Gaussian self-twist. The form before twisting is unramified at $p$ and has even weight $k=2s+2$.


Apply K. Kato, [*p-adic Hodge theory and values of zeta functions of modular forms*](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=119), Astérisque **295** (2004), §14.1 and Theorem 14.2(2), pp. 234–235, with the abelian field $\mathbf Q(\sqrt{-p})$ and its quadratic character. Only $p$ is removed, where the primitive twist has Euler factor 1. Kato's cohomological representation is dual to the uncentered arithmetic one; the determinant identifies its twist by $k/2$ with the arithmetic twist by $1-k/2=-s$. The theorem gives finiteness at **every** finite coefficient place for any stable lattice under the stated nonvanishing. Its discrete local conditions in §14.1 are exactly the images of rational finite spaces. Restriction identifies the quadratic part with the twisted group over $\mathbf Q$ since 2 is invertible. The finite conditions descend as well: restriction and corestriction preserve the kernels defining the finite spaces, at $p$ by functoriality with $B_{\rm cris}$ coefficients, and the degree is a unit. This proves finiteness of the discrete reference group without any bound on the weight relative to $p$.

We use the almost-all-places clause only for the **fixed** form of $E_1$ over $\mathbf Q$ itself. Its ground central value is nonzero by R389, so its usual discrete Selmer group at $p$, and hence its $p$-Selmer group, vanish for all sufficiently large $p$.

## 3. Which of the two lines?

For each of the lattices at $p$ the vanishing of residual invariants for the representation and its dual gives $H^2(\mathbf Q_p,T)=0$, $H^1(\mathbf Q_p,T)$ free of rank two, with reduction modulo $p^j$ equal to $H^1(\mathbf Q_p,T/p^j)$, by local Tate duality and the Euler characteristic. The representations are de Rham (the ramified twist becomes trivial over a finite extension). Their weights with $\mathbf Q_p(1)$ positive are $1,0$ and $s+1,-s$. By the Bloch–Kato fundamental exact sequence the rational finite space has dimension one, and it is self-annihilating by local finite duality (S. Bloch and K. Kato, *L-functions and Tamagawa numbers of motives*, 1990, §3). Its inverse image in the integral cohomology is a saturated rank-one summand. Since $H^0(\mathbf Q_p,A)=0$ and $H^2(\mathbf Q_p,T)=0$, discrete cohomology is the rational space modulo this full cohomology lattice; pulling the image of the finite space back to $A[p^j]$ therefore gives exactly the reduction of the saturated line. The finite Tate form on the plane is perfect **symmetric**, by the two signs from cup product and alternating wedge.


At a good $\ell\ne p$ both representations are unramified, pure of Frobenius absolute value $\sqrt\ell$ in this arithmetic normalization. Hence Frobenius minus one is invertible on the rational representation and surjective on the discrete module. The rational finite space is zero and its propagated condition on $A[p^j]$ is the image of $A^{\mathrm{Fr}=1}/p^j$, exactly the unramified condition by the unramified cohomology sequence. At 2 the local Gaussian unit $-1$ acts by $-1$ on both inducing slots for $E_1$ by its conductor character; every odd power retains this and $\varepsilon,\chi_{-p}$ are unramified there. The rational twists by $d$ restrict trivially on this Gaussian unit since its norm is 1. Thus inertia invariants vanish even on the discrete module, and the finite conditions are zero. At odd primes dividing $d$, $d=137,219$, a quadratic inertia scalar $-1$ gives the same conclusion. The real place contributes nothing in odd coefficient characteristic. On the original curves these are precisely the usual Kummer conditions: on the discrete module this is the Bloch–Kato description of abelian varieties, and the pullback to $E[p^j]$ is the finite Kummer image by the multiplication sequence.

Now take $M=E_1[p]$, and let $L$ be its ground finite line at $p$. Relax only that condition. By Poitou–Tate, localization maps this relaxed group isomorphically onto $H^1(\mathbf Q_p,M)/L$, since both the ground group and its dual vanish by §2. Its image in the plane is a line $B$ distinct from $L$, isotropic by reciprocity because all other local cups are zero. There are exactly two isotropic lines in this split symmetric plane.


If the ramified reference condition were $B$, its residual group would have dimension one, since all the other conditions agree. Global invariants vanish, so this is the $p$-torsion of the finite discrete group of §2. But by M. Flach, [*A generalisation of the Cassels–Tate pairing*](https://doi.org/10.1515/crll.1990.412.113), J. reine angew. Math. **412** (1990), Theorems 1–2, the pairing modulo the maximal divisible subgroup is perfect and skew-symmetric in this case, hence alternating for odd $p$. Here we use the perfect alternating integral determinant pairing and the mutually annihilating rational local conditions, propagated to the discrete module; see also M. Longo and S. Vigni, [*On the Selmer and Shafarevich–Tate groups of higher weight modular forms*](https://www.ams.org/tran/2019-371-12/S0002-9947-2019-07407-X/S0002-9947-2019-07407-X.pdf), §6.1. A perfect alternating pairing on a finite group pairs elementary divisors: split off a maximal-order element and a partner with pairing of that order, then take orthogonal complements. In particular the residual dimension must be even. This excludes $B$, proving equality of the reference lines and vanishing of the entire new reference group, since it now has zero $p$-torsion.

## 4. Transfer and integral lift

At $p$ both members of the comparison for $d$ are twists of their respective references by the same unramified quadratic or trivial character. In the nontrivial case multiplication by $i$ on a semilinear CM lattice commutes with $G_{K_p}$ and anticommutes with the other coset; it identifies the unramified twist with the reference locally, preserving finite conditions by functoriality. Under coefficient conjugation these two identifications differ by a sign, which does not change a line. The residual result therefore transfers to both targets.


For $1\le h\le H$, (2) identifies the two finite lines as primitive isotropic summands in the same perfect symmetric plane over $\mathbf Z/p^h$; their reductions coincide. Such a lift is unique. For a generator $e$ of the first line choose $f$ pairing to 1 with $e$ and replace it by $f-(f,f)e/2$ to make it isotropic. A generator of the other line may be written $e+af$, whose self-pairing is $2a$, so $a=0$. This proves equality everywhere, hence (1) by restriction compatibility and global vanishing of invariants.

At $2m+1=p^{h-1}$ R400 (2) and its eventual equality give nonzero target centers for all sufficiently large $h$ at this $p$. Apply the same Kato theorem to $f_d=\theta(\psi_d^{2s+1})$ and $\chi_{-p}$ to obtain finiteness of the new groups. Write the original discrete Selmer group as
$(\mathbf Q_p/\mathbf Z_p)^{2+c_d(p)}\oplus F_d$
with $F_d$ finite, by Kummer and the structure theorem. Above the exponent of $F_d$, its $p^h$-torsion is $(\mathbf Z/p^h)^{2+c_d(p)}\oplus F_d$. By (1) this determines precisely the claimed counts and shorter factors. No assertion of a uniform two-factor upper bound on the moving groups is made.
