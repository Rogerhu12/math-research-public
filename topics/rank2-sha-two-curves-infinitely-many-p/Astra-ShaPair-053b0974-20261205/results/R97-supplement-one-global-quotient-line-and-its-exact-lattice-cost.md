# A single fixed quotient line for all inert first shells

Use R97's eight fixed rotations, true fourth differences, horizontal section $H$, native Hodge unit, and original projective marking over $k\supset\mathbf Q(i)$. Write $h_0(z)$ for the physical expression of the constant horizontal section, normalized to $h_0(0)=1$. Thus $\Delta_i h_0=0$ for all eight rotations. In the Gross–Hopkins chart $h_0$ is $1/\Phi_0$ times the inverse of a centre-normalized integral unit. Its power series in the physical coordinate has coefficients in $k$, even though its analytic continuation has infinitely many independent branches. Taking its jet modulo any fixed $z^{H_0+1}$ uses an actual $k$-line.

Put
$$
 F(x_1,x_2,x_3,x_4)=(x_1^2+x_2^2)^2+(x_3^2+x_4^2)^2,\qquad
 P(x)=F(x_1,\ldots,x_4)+iF(x_5,\ldots,x_8)=\sum_{|a|=4}v_a x^a .
 \tag{1}
$$
All $v_a\in\mathbf Z[i]$ are fixed, with $v_{4e_1}=1$. For every odd $p$ inert in $\mathbf Q(i)$ and every $l\in\mathbf Z_p^8$ having at least one unit coordinate, $P(l)$ is a unit in $\mathbf Z_{p^2}$. Indeed $1,i$ are independent over $\mathbf F_p$ and $u^2+v^2$ has no nonzero zero over $\mathbf F_p$. Applying the latter fact twice in each of the two blocks proves the claim. The exponents $l_i=\log(\gamma_i)/\log(g)$ belong to $\mathbf Z_p$ since they are exponents in the same one-dimensional norm-one group; $g$ can be chosen with one $l_i=1$. No density restriction on the inert rational primes is needed for this unit property.

Take the fixed domain $U_{H_0}$ of $330$-tuples of physical jets whose centres have the shape $t(v_a)_a$ with $t\in k$. On it use the original operator $\mathcal L(Y)=\sum_{|a|=4}L_aY_a$, and the quotient
$$
 \overline U_{H_0}=U_{H_0}/k(v_a j_{H_0}h_0)_a .
 \tag{2}
$$
The same field, vector and line work at every prime and every $H_0$. The line lies in the kernel even for the entire formal operator. Subtracting the horizontal constant yields a canonical vector-space isomorphism of (2) with all the centred source jets. At an inert prime satisfying the genuine generation and signed-order hypotheses of R97, the unique choice of $t$ in this domain compatible with the next-disk Hodge lifts is exactly
$$
 t_w=\frac{-C_p}{(\log g)^4P(l)} .
 \tag{3}
$$
Indeed this is precisely R97 (5); its sufficiency there constructs actual physical source germs with these centres. Thus the native image in the fixed quotient admits such local representatives simultaneously as a statement about each of the indicated completions. It does not assert that a single set of algebraic input coefficients already realizes those local germ classes. Normalized $v_p(t_w)\ge-4t$ if $v_p(\log g)=1+t$; for $t=0$ the centre is integral. When the wild logarithms are deep, all their extra valuations are included. At ordinary good primes where the original principal $T^4$ and generation hold, the bounded Amice construction can take all centres zero. These facts need no global algebraic choice of the scalars $t_w$.

Here is the exact price for the integral lattice of (2). Give $U_{H_0}$ the lattice cut out inside all *physical* integral coefficients. Fix a finite place $w$. Because $v_{4e_1}=1$, $t\in\mathcal O_w$ on this lattice, with the positive-order coefficients arbitrary integral. In the centred identification its image lattice is therefore
$$
  (\mathcal O_w^{H_0})^{330}+
  \mathcal O_w\big((v_a[h_0]_{z^j})_{a,\,1\le j\le H_0}\big).
 \tag{4}
$$
It enlarges the centred integral lattice by exactly the local denominator ideal of the full $h_0$ jet, one cyclic quotient. At every large good inert $p$, this has exponent $\lfloor H_0/(p+1)\rfloor$ in rational $p$-valuation units. To see this, scale the physical parameter on the first shell as $s=e y$, $e^{p+1}=p$. R72 gives $\overline{\Phi_0(ey)}=1+c y^{p+1}$ with $c\ne0$. For $1/\Phi_0(ey)$ the remainder at every degree $j(p+1)$ is $(-c)^j\ne0$, and the other degrees have at least the bound of the first Newton edge. Equivalently all original coefficients have valuation $\ge-\lfloor n/(p+1)\rfloor$ and equality holds at $n=j(p+1)$. Centre-normalized integral units and integral unit-linear substitution preserve this fact: at $j(p+1)$ every lower coefficient has valuation at least $-j+1$. The norms agree after passing to a finite unramified coefficient field. At good split ordinary places the normalized horizontal unit is an integral physical section by the true Igusa frame in R65's supplement; there is no new denominator there. At the finitely many exceptional places the Gauss–Manin solutions have positive local radius in a fixed smooth coordinate, hence the reciprocal unit has a positive radius too, giving $O(H_0)$ to its log denominator. Consequently, weighting every place $w\mid p$ by $[k_w:\mathbf Q_p]/[k:\mathbf Q]$, the full finite cost of (4) is
$$
 \sum_{p\equiv3(4)}\left\lfloor\frac{H_0}{p+1}\right\rfloor\log p+O(H_0)
 =\tfrac12H_0\log H_0+O(H_0).
 \tag{5}
$$
Use here a fixed rescaling integral with unit linear term at every good place; a finite change of exceptions affects the stated $O(H_0)$ only. The last identity follows from the prime number theorem in the two fixed residue classes and the summable difference between $1/(p+1)$ and $1/p$.

At the original complex place, a multiple of the kernel line changes only the eight-direction tuple's degree-zero horizontal coefficients. All positive coefficients and the critical weight-one positive-degree boundary functional are unchanged. Neither the quotient nor its integral enlargement erases (5). This provides a single algebraically specified finite-jet quotient that can use the shell lift at all eligible inert primes, with its cost concentrated in one exact cyclic lattice factor. A globally compatible tuple of these local analytic classes with an effective determinant or height contradiction has not been produced.


## Provenance and interpretation

The prescribed-centre equivalence, true inert norm bound and descent to the original frame are proved in [R97](R97-the-original-fourth-difference-image-and-the-actual-shell-centres.md). The first Newton edge is the actual Gross–Hopkins one in [R72](R72-the-original-signed-orders-on-the-first-gross-hopkins-shell.md); ordinary integrality uses [R65's Serre–Tate frame](R65-supplement-the-arithmetic-schwarz-frame-at-split-study-primes.md). The energy functional on the unchanged positive coefficients is [R97's energy supplement](R97-supplement-eight-rotation-energy-and-the-physical-index.md). Root and global review checked the complete local draft `e1b79cf1612d4ced463d6c23443ac9e1d7b2532e`, including the need to begin with jets containing constants, the primitive coordinate of the fixed vector, and the field-degree normalization in (5). This is the exact cost of a quotient lattice; it is not asserted to be a new lower bound for the denominator of the original forcing.
