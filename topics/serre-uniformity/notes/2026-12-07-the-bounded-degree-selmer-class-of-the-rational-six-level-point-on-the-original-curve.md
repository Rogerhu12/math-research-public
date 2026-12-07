# A bounded-degree Selmer class on the original curve in the Eisenstein Cartan case

Suppose $E/\mathbf Q$ is non-CM, $J=j(E)\in\mathbf Z$, and its actual nonsplit-normalizer exceptional prime $p$ has Cartan field $M=\mathbf Q(\sqrt{-3})$. In particular $p\equiv2\bmod3$. For all sufficiently large such $p$ the rational six-level point determines a nonzero class
$$
 \mathfrak s\in\operatorname{Sel}_p(E/F),\qquad
 [F:\mathbf Q]=d_0\mid \gcd(12,p+1).
 \tag{1}
$$
Both the field and the class use the given quadratic twist $E$. Explicitly $H/M$ is a cyclic extension of degree $d_0$, $H/\mathbf Q$ is generalized dihedral, and $F=H^{\langle c\rangle}$ for the chosen complex conjugation. If $d_0>1$, then $\operatorname{cor}_{F/\mathbf Q}\mathfrak s=0$. If either
$$
 v_p J\ge4\quad\hbox{or}\quad v_p(J-1728)\ge3 ,
 \tag{2}
$$
then $\mathfrak s$ is zero at every place over $p$. In this case the ordinary $S$-class group of $F(E[p])$, with all places over $p$ split, has a quotient $E[p]$ with its actual $\operatorname{Gal}(F(E[p])/F)$ action. All degrees in (1) are bounded independently of the conductor of $E$. 

### The marked rational point

Choose nonzero rational $a,h,d,b$ with
$$
 J=ah^3,\qquad 1-J/1728=db^2,\qquad
 B_J:y^2=x^3+a^2d^3,\qquad P=(-adh/12,ad^2b).
 \tag{3}
$$
The auxiliary pointed curve is independent of the representatives up to rational isomorphism and sign of the point. After division of the coordinates by $(\sqrt[3]a)^2d$ and $a(\sqrt d)^3$ the point on the fixed $E_1:y^2=x^3+1$ is
$$
 P'=(-\sqrt[3]J/12,\sqrt{1-J/1728}).
$$
The field $\mathbf Q(\sqrt[3]a,\sqrt d)$ has degree at most six. If $P=nQ$ for a rational $Q$ and $P$ is nontorsion, apply [the fixed-curve proof, §1](2026-12-07-uniform-primitivity-of-the-integral-six-level-point-and-an-original-strict-relative-selmer-class.md) in degree at most six. The extra quadratic twist preserves both critical uniformities. At a finite place where $x(Q')$ is nonintegral the point belongs to the formal group of the fixed integral Weierstrass equation, so $v(x(nQ'))\le v(x(Q'))$, and $12x(Q')$ is integral everywhere since $12x(P')=-\sqrt[3]J$ is integral. For every complex embedding the abscissa $x(Q')=x(Q)/((\sqrt[3]a)^2d)$ has the same absolute value. Consequently $2\widehat h(Q')=\log^+|x(Q')|+O(1)$ uniformly, and similarly for $P'$. The Northcott positive lower bound for nontorsion points of bounded degree and David's fixed-curve bound for an elliptic logarithm then give the same absolute upper bound for $n$, with degree six throughout. For completeness the possible torsion invariants in (3) are exactly
$
 0,\quad1728,\quad6912,\quad-13824 .
$
For any rational Mordell twist $y^2=x^3+B$ and every sufficiently large good prime $q\equiv2\bmod3$, the cube map is bijective on $\mathbf F_q$, whence $\#B_J(\mathbf F_q)=q+1$. For each fixed prime $\ell\ne2,3$, choose such $q\ne\ell$ with $q\not\equiv-1\bmod\ell$ by CRT and Dirichlet, and for $\ell=2,3$ choose $q\equiv5\bmod36$ to make both valuations of $q+1$ equal to one. Reduction injects the prime-to-$q$ torsion, hence $\#B_J(\mathbf Q)_{\rm tors}\mid6$. The relation $J=-1728x(P)^3/B$ gives $1728$ for a two-torsion point and $0$ or $6912$ for three-torsion, by the division polynomial $3x(x^3+4B)$. If $P$ has order six, its rational two-torsion multiple forces $B$ to be a cube in $\mathbf Q$; then $-4B$ is not a cube and $x(2P)=0$. The duplication identity $x(2P)=x(P)(x(P)^3-8B)/(4(x(P)^3+B))$ gives $J=-13824$. The choices $(E_1,(0,1)), (E_1,(-1,0)), (y^2=x^3-432,(12,36)), (E_1,(2,3))$ realize the four values in the given order. The first two invariants are CM. At $5$ the latter two reduce to $2,1$, respectively, both different from $0,1728\bmod5$. A same-invariant good model exists over $\mathbf Q_5$ (the standard model with $J$ and $J-1728$ units); passage to it from $E$ is a quadratic twist and preserves the projective quotient field and the vanishing of traces modulo $p$. Both reductions are ordinary: in characteristic five the Hasse coefficient of $y^2=x^3+Ax+B$ is $2A$, which is nonzero for $j\ne0$. Yet $5$ is inert in $M$, so a good Frobenius is in the outer coset and its integer trace is zero modulo $p$; Hasse gives absolute value at most four. This contradiction excludes these two $J$ for every $p>37$ in the actual $K=M$ branch. Thus for sufficiently large exceptional $p$ the actual $P$ always gives a nonzero rational Kummer class.

In the first disk of (2) take a local extension of degree prime to $p$ splitting the sextic twist. On $E_1$ the point approaches $(0,\pm1)$ with the étale parameter $x$ of valuation $v_pJ/3$. In the second disk, adjoining $M$ when needed, it approaches $(\alpha,0)$, $\alpha^3=-1$, with the étale parameter $y$ of valuation $v_p(J-1728)/2$. Translation by the indicated $3$- or $2$-torsion point preserves these depths. In both disks the translated depth exceeds $1+1/(p-1)$, so the good formal logarithm permits division by $p$. The indicated torsion point is itself $p$-divisible. Restriction and corestriction give $P\in pB_J(\mathbf Q_p)$.

### The same marked isomorphism and local conditions

Let $\lambda$ be the eigencharacter of $E[p]$ over $G_M$. By [R21, §6](../results/R21-twelfth-power-signature-and-cm-twists.md), one orientation of $E_1[p]$ has character $\psi_1$ with $(\lambda/\psi_1)^{12}=1$. Fix this orientation and let $\psi$ be the corresponding eigencharacter of $B_J[p]$. Its quotient by $\psi_1$ is a sextic twist character. Thus
$$
 \varepsilon=\lambda/\psi,\quad \varepsilon^{12}=1,\quad
 \varepsilon^{p+1}=1,\quad \varepsilon^c=\varepsilon^{-1}.
 \tag{4}
$$
The last two identities use the common cyclotomic determinant and conjugation in both actual nonsplit Cartans. Define $H$ by $\ker(\varepsilon)\subset G_M$ and take $F$ as above. Over $M$ identify both marked spaces with $\mathbf F_{p^2}$. The semilinear actions of $c$ on them have the form $v\mapsto a v^p$ with $N(a)=1$. Multiplication by a fixed scalar, by finite-field Hilbert 90, identifies these two actions. This gives a single $\mathbf F_p$-linear map $T:B_J[p]\longrightarrow E[p]$ such that
$$
 \rho_E(g)T\rho_B(g)^{-1}=m_{\varepsilon(g)}T\quad(g\in G_M),
 \qquad \rho_E(c)T=T\rho_B(c).
 \tag{5}
$$
It is a genuine $G_F$-isomorphism since $H=FM$. Set $\mathfrak s=T_*\operatorname{res}_F\delta_p(P)$. The prime-to-$p$ degree $[F:\mathbf Q]$ preserves nonvanishing.

Away from $p$ both curves have potentially good reduction since $J$ is integral. On a common local extension of degree prime to $p$ where they have good reduction, the two Kummer conditions are exactly the unramified ones. Such an extension can be taken inside the compositum of their prime-to-$p$ division fields for this prime $p$: finite geometric inertia away from $p$ is detected faithfully modulo $p>37$ and both images globally have prime-to-$p$ order. Restriction followed by corestriction on the local Weil–Châtelet groups descends these local conditions to $F$.

At $p$, both $E$ and $B_J$ acquire good reduction on a tame extension with inertia index dividing $12$. The absolute ramification index of $F_w$ also divides $12$ since $M_p/\mathbf Q_p$ is unramified. Over $L_w=F_w(\mu_{12},p^{1/12})$ the absolute ramification index is $12$. Indeed tame inertia is procyclic and, over the maximal unramified field, the composite of two tame extensions has ramification index the least common multiple. The relative extension has degree prime to $p$; the absolute inertia subgroup of index $12$ kills the geometric inertia needed for good reduction of each curve (use a Tate module away from $p$). Since $12<p-1$, Raynaud full faithfulness extends $T$ and its inverse to their finite flat groups of $p$-torsion over the valuation ring. For a good abelian scheme the local Kummer condition is the image of flat $H^1$ over this ring (the torsor under the abelian scheme is trivial by Lang over the finite residue field and Hensel). It is therefore carried by $T$; descent through $L_w/F_w$ again follows on local Weil–Châtelet groups by restriction and corestriction. At real places $p$ is odd. This proves (1) also outside (2). Under (2) the already zero class stays zero.

### Mackey trace and the ordinary quotient

The groups $G_M,G_F$ generate the needed one double coset, since $G_M$ is normal and $F\cap M=\mathbf Q$. For the indicated two actual Galois modules the Mackey formula reads
$$
 \operatorname{res}_{M/\mathbf Q}\operatorname{cor}_{F/\mathbf Q}
      (\mathfrak s)
 =\operatorname{cor}_{H/M}\bigl(T_*\operatorname{res}_{H/\mathbf Q}
                   \delta_p(P)\bigr)\in H^1(M,E[p]).
$$
After restriction back to $H$ the right hand side is the sum of all Galois conjugates. The Kummer input on $B_J$ is invariant under every one of these conjugates because $P$ is rational. By (5) the conjugated comparison maps are $m_{\varepsilon(\sigma)}T$, one for each $\sigma\in\operatorname{Gal}(H/M)$. Hence their sum vanishes when $d_0>1$. Both restrictions $M/\mathbf Q$ and $H/M$ have degree prime to $p$ and are injective on the respective cohomology groups of exponent $p$. This proves the claimed zero trace without identifying unrelated local eigenframes.

To verify the ordinary quotient in (2), write $D_B=\mathbf Q(B_J[p])$. Its degree is prime to $p$ by CM, so the class of $P$ restricts to a nonzero homomorphism on $G_{D_B}$. Its image is a stable subspace of $B_J[p]$. The representation is irreducible uniformly in the sextic twist for large inert $p$: the good supersingular fundamental characters of level two on inertia after goodification of ramification index at most six have a non-scalar nonsplit rotation. Thus its image is all of $B_J[p]$. Because $T$ is equivariant over $F$, $D=F(E[p])=FD_B$. The degree $[D:D_B]$ is prime to $p$, so the image stays full on $G_D$. At every place away from $p$ the potentially good curve has good reduction over $D_B$, as above, and the Kummer class is unramified. The local splitting at $p$ under (2) was proved from the very point. By class field theory this homomorphism cuts the asserted ordinary quotient, with its actual Galois action. The degree bound alone supplies no class number upper bound.