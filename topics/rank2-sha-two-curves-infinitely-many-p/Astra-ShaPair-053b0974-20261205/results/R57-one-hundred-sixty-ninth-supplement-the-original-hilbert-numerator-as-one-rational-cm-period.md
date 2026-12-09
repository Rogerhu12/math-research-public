# The original Hilbert numerator as a single rational CM period and the vanishing complementary quadratic twist

**Status. Proven intermediate result. The original infinitude and full finiteness goals remain open.**

Use the ray and the actual Hamilton embeddings of R57.166. Thus $d=219$, $q\equiv13\bmod24$, $(73/q)=-1$, $m=p^e\mid q-1$ with $p>3$ sufficiently large, and the two Gaussian branches are distinct with $\pi\ne\pm1\bmod p$. Put $F=\mathbf Q(\sqrt{-3})$, $F_0=\mathbf Q(t)$ with $t^2=73$, $k=\mathbf Q(\sqrt{-219})$, and $L=FF_0$. For a choice of branch and tame character $\xi$ of order dividing $m$, take the actual balanced CM representation $\Pi$ of R57.164, of trivial central character, and its Hilbert quaternionic base change. In the rational Hamilton algebra use $s=-5i+5j-13k_{\rm H}$, $r=i-j-k_{\rm H}$ and $u=i+j$. Then $s^2=-219$, $r^2=-3$, $u^2=-2$. The fixed global element $h=1+t-6u$ has $hsh^{-1}=tr$. In expressions inside the $s$-embedded copy of $L$ the generator of $F$ is $s/t$; it is sent to $r$ by $h$.

Let $f_s$ be the same globally translated $s$-Gross–Prasad vector as in R57.166, with original two Hilbert CM values $A,B$. The character $\epsilon$ of $\mathrm{Cl}(L)$ is the unique nontrivial one. Extension takes the four ordered classes of $k$ to the two of $L$ in the order $0,1,0,1$, so the pullback of $\epsilon$ is the rational genus character $\gamma$. Give every rational $k$ ideal class mass one and all compact local units probability mass. Write $I_\delta(f)$ for this genuine four-class toric integral of the restriction of a Hilbert quaternionic automorphic form $f$ to the original rational Hamilton subgroup, with class character $\delta$. The local vector need not be invariant under the rational CM units; their integral is part of this definition.

For $\xi\ne1$ replace just the $q$ component of $f_s$ by the following closed-orbit section. In the rational $r$-eigenbasis write
$$
 w_{\rm cl}=\Pi_0(h^{-1})\bigl({\bf1}_{\mathbf P^1(\mathbf F_q)}v_r\bigr),
 \qquad v_r(z)=(\xi\circ N)(\det(z,rz)).
$$
Here $\Pi_0$ denotes the Hilbert local representation, $N=N_{\mathbf F_{q^2}/\mathbf F_q}$, and $v_r$ is zero on its two axes. Call the resulting automorphic form $f_{\rm cl}$. Then
$$
              I_1(f_{\rm cl})=\frac{2}{q+1}(A+B).                         \tag{1}
$$
At a primitive tame specialization in the range of R57.164, normalize the valuation by $v(\xi(g)-1)=1$. Then $v(I_1(f_{\rm cl})/(A-B))=1$ if and only if the original scalar $J(B_q)/3$ is nonzero modulo $p$. The multiplier in (1) is a $p$-unit with reduction one. Formula (1) results from an exact vanishing of the second global period in a two-term decomposition. Its proof also identifies the quadratic companion in the other genus channel, where the same sign argument does not give vanishing.

## Two rational unit subgroups and one global odd coset

Let $E=\mathbf F_{q^2}$, and use $\tau^2=-219$, $\tau^q=-\tau$, and $\rho^2=-3$ in $\mathbf F_q$, with $t=\tau/\rho$. The full compact split Hilbert CM torus at $q$, modulo the center and the first congruence subgroup, is $E^\times$ through its ratio of eigenvalues. In the $r$-eigenslope $x=z_1/z_2$ this is the multiplicative action on $x$. After transport by $h$, the projective units of the original **rational** $k_q$ map onto $E^1=\ker N$, because their two eigenvalues are conjugate over $\mathbf F_q$. The ordinary split $r$-torus in the *other* rational frame contributes $\mathbf F_q^\times$, through $h^{-1}\mathrm{GL}_2(\mathbf F_q)h$. They commute. Their product has index two, since their intersection has order two, and is the kernel of
$$
                       x\longmapsto\chi_2(Nx),
$$
where $\chi_2$ is the quadratic character of $\mathbf F_q^\times$. This is a statement about the actual torus inside the Hilbert finite model; it does not identify the two rational quaternionic subgroups.

One may represent the other coset by the same global algebraic number for every prime on the original ray. In the field $L$ set
$$
 z_*=\big(205-128\sqrt{-3}+(24-15\sqrt{-3})t\big)/2 .
$$
It belongs to $\mathcal O_L$: expanding in the integral product basis of the two coprime-discriminant quadratic fields gives integral coefficients. Direct multiplication gives
$$
 N_{L/F}z_*=25+20\sqrt{-3}=5(5+4\sqrt{-3}),\quad
 N_{L/F_0}z_*=45625+5340t,\quad N_{L/\mathbf Q}z_*=1825.
$$
At $5$ it vanishes at $\mathfrak b=(5,t-2\sqrt{-3})$, and at $73$ at $\mathfrak R=(t,5+4\sqrt{-3})$, with ideal norms $25,73$. The absolute norm therefore proves $(z_*)=\mathfrak b\mathfrak R$. For the ratio of its two components above the auxiliary prime, $\chi_2$ of the residue norm equals the quadratic character of their product norm, since product and quotient differ by a square. This is $(1825/q)=(73/q)=-1$. Thus the second coset admits a global shift supported at just the same two fixed old primes. If performing the full unit average as two rational unit averages, the shift at $q$ can be moved to their inverse translates by rational left invariance on the $s$-torus. In a rational $k$ class sum the $5$ translate acts by its class character. The use of $z_*$ requires no primitive-root assumption.

## Exact local projector and its rational dual

First take $\xi\ne1$. The section $v_s^h=\Pi_0(h^{-1})v_r$ of R57.166 is invariant under the full split-torus units. Define
$$
 v_{s,2}^h=\Pi_0(h^{-1})\bigl(\chi_2(Nx)v_r\bigr)
$$
with value zero at the two axes. Defining the sign in the *rational* $r$-eigenbasis is unambiguous: scaling the two basis vectors multiplies $Nx$ by a square and exchanging the axes inverts $Nx$. For the rational compact units in $k$ one has
$$
          P_{k,q} w_{\rm cl}=\frac{v_s^h+v_{s,2}^h}{q+1}.                 \tag{2}
$$
Indeed in an orbit $Nx=k_0\ne0$ the indicator of the rational slope has precisely two nonzero terms if $k_0$ is a square and none if it is nonsquare. The fiber has $q+1$ points. The invariance of $v_s^h$ accounts for the determinant weight before this count. Both terms at the axes vanish. In particular all the nonrational angular directions of the original two-dimensional Hilbert residue algebra enter through at most one other period.

There is a second formula using an actual spherical vector in the conjugate rational frame. In the balanced model write
$$
 e_{\rm ns}(z)=\xi^2(\det(z,\bar z)/\tau)
$$
off the rational flags and let it vanish on them. The rational maximal compact group fixes this vector. Set $e'=\Pi_0(h^{-1})e_{\rm ns}$. On the original rational flags its exact value is
$$
                  e'(z)=\xi(-1/438)\xi^2(\det(z,uz)).
$$
In fact $h^\dagger\bar h=-12tu$, where the bar now acts on coefficients in $F_0$, so $\det(hz,\overline{hz})=-12t\det(z,uz)$ for rational $z$. Also $N(\det h)=2^5 3^2 73$, and the two determinants in the balanced action give the asserted constant. Since $(-2/q)=-1$, this value is nowhere zero on rational flags. The same identity proves that $h^{-1}\mathbf P^1(\mathbf F_q)$ and $\mathbf P^1(\mathbf F_q)$ are disjoint.

Both $e'$ and the preceding closed section are fixed under the split $\mathbf F_q^\times$ of the conjugate rational frame. Their $k$-average on non-axis flags is therefore a linear combination of the same two sections. Write $J(\chi,\mu)=\sum_x\chi(x)\mu(1-x)$ over $\mathbf F_q$, with characters extended by zero. Then
$$
 P_{k,q} e'=c_0 v_s^h+c_2 v_{s,2}^h,\qquad
 c_0=-\frac{\bar\xi(-3d)}{q+1}J(\chi_2,\bar\xi),\qquad
 c_2=\frac{\bar\xi(-3d)}{q+1}J(\chi_2,\chi_2\bar\xi).                 \tag{3}
$$
To see this, average $e_{\rm ns}/v_r$ and its product with $\chi_2(Nx)$ over $E^\times$. For $x=w+v\tau$ with $v\ne0$, the first ratio is $\bar\xi(-3((w/v)^2+d))$. The second has the additional factor $\chi_2((w/v)^2+d)$. Each $w/v$ occurs $q-1$ times and rational slopes give zero. Using $(d/q)=-1$ yields (3). Both constants are $p$-units. The Jacobi sum reduces to $-1$ in both cases, since $J(\chi_2,1)=-1$ and $J(\chi_2,\chi_2)=-\chi_2(-1)=-1$. The two axes again give zero.

## The global quadratic companion and its sign

Keep the old components of $f_s$ and call the vector with component $v_{s,2}^h$ at $q$ the form $f_2$. Let $\chi_q$ be the primitive rational quadratic character of discriminant $q$. On the Hilbert quaternion group put
$$
 f_2^\natural(g)=\chi_q\!\left(N_{F_0/\mathbf Q}\operatorname{nrd}g\right) f_2(g).
$$
This form and $f_2$ agree **pointwise** on the rational quaternion group, since the argument of the character there is a square. On the $s$-torus the twisting character is $\chi_q\circ N_{L/\mathbf Q}$, whose compact unit character at $q$ is exactly $\chi_2$ of the ratio norm. The vector $v_{s,2}^h$ transforms by this same order-two character there. Away from $q$ the determinant twist is unramified and trivial on units, so $f_2^\natural$ is invariant under *all* the CM units. Its two Hilbert class values are denoted $A^\natural,B^\natural$. These class values need no comparison of independently scaled eigenforms: $f_2^\natural$ has just been specified by an actual vector in the original model and a pointwise twist. Its representation is the Hilbert base change of $\Pi^\natural=\Pi\otimes\chi_q$.

The original self-dual rational weight-two representation $\Pi$ has root sign $+1$ for every $\xi$ here. At $2$ the original Gaussian angular modification is trivial: the ratio of the dyadic Gaussian uniformizer to its conjugate is a fourth root of unity, annihilated by the odd-order character. At $q$ the nontrivial specialization has inverse unitary inducing characters of order-$p$-power angular part, whose local epsilon product at the center is their value at $-1$, equal to one. The trivial specialization is spherical at $q$ and has local sign one. The other local epsilon factors agree with the original $E_1$ of sign plus. For $\Pi^\natural$ the dyadic conductor exponent remains five; twisting by the unramified $\chi_q$ multiplies the dyadic sign by $\chi_q(2)^5=-1$. At a nontrivial specialization the new inverse characters at $q$ have angular components $\chi_2\xi$ and its inverse, and their epsilon product is still $+1$ since $(-1/q)=1$. At $\xi=1$ the previous unramified principal series becomes a pair of ramified quadratic angular characters, with the same inverse-pair computation giving $+1$. All other finite places are good and $\chi_q$ is even at infinity. Consequently
$$
             L(1/2,\Pi^\natural)=0
$$
for the full primitive rational representation at every specialization, by self-duality and functional equation.

For the trivial character the complete base change to $L$ factors as
$$
 L_L(1/2,\Pi^\natural|_L)=
 \prod_{\eta=1,\chi_{-3},\chi_{73},\chi_{-219}}L_{\mathbf Q}(1/2,\Pi^\natural\otimes\eta)=0.          \tag{4}
$$
In particular the whole trivial toric functional on this definite Hilbert quaternionic realization vanishes, by the Waldspurger period formula (or its vanishing implication before choosing a test vector). For the vector just used one can also apply Tian–Yuan–Zhang, Theorem A.4, after determinant twisting: the character of $L$ is then unramified, the $q$-torus splits and the two balanced ramified principal-series legs provide its Eichler order vector, and the relative discriminant, supported over $3$, is coprime to the conductor. The two dyadic and archimedean types are unchanged on their compact toric units. Thus $B^\natural=-A^\natural$. This sign argument uses the rational **trivial** constituent of (4); the nontrivial Hilbert class character has no such constituent.

In $I_\delta$, replace the local vector by the right-hand side of (2). Unit averaging is allowed inside this finite class sum. The four rational class values of $f_s$ give twice its signed Hilbert sum. The rational class values of $f_2$ equal those of $f_2^\natural$, giving twice the signed Hilbert sum for the twisted vector. With $e=1,-1$ and $\delta=1,\gamma$, respectively, the result is
$$
 I_\delta(f_{\rm cl})
 =\frac{2}{q+1}\big((A+eB)+(A^\natural+eB^\natural)\big).              \tag{5}
$$
For $e=1$, (4) proves (1). For $e=-1$ the extra term is $2A^\natural$. The analogous formula with $e'$ at $q$ has coefficients $2c_0,2c_2$ in place of $2/(q+1),2/(q+1)$. In particular its trivial rational $k$-period is $2c_0(A+B)$. At $\xi=1$ the actual spherical $s$-test gives rational period $2(A+B)=0$ by R57.164. If one instead uses the two open sections in (2), give the untwisted first section value one off its axes and zero on them. Equation (2) remains literal; the untwisted open toric functional at this specialization vanishes since $L(E_{219},1)=0$, as already follows from the original zero rational trivial period and the nonzero $E_1$ value in R57.161. The quadratic companion still vanishes by (4). In (3) the two open coefficients at augmentation are $q/(q+1),-1/(q+1)$ by counting $E^\times\setminus\mathbf F_q^\times$. Open and spherical sections at augmentation have different values on their axes.

## Rational finite spectrum of the actual section

The group whose toric integral appears in (1) differs from the conjugate rational frame in which the local section was cut out. Its finite-group projection formula specifies what a fixed rational eigenform can see.

Let $H=\mathrm{PGL}_2(\mathbf F_q)$, and denote the first-principal-congruence finite model in R57.166 by $V$. On the nonrational flags division by $e_{\rm ns}$ identifies the balanced $H$ action with ordinary permutation. On rational flags homogeneity is $\xi^4$ in the projective-vector variable, with balancing determinant $\xi^2$. Thus in characteristic zero
$$
 V|_H=I(\xi^2)\ \oplus\ \mathbf C[H/D],
$$
where $I(\xi^2)$ is rational principal series with inverse parameters $\xi^2,\xi^{-2}$, and $D$ is the nonsplit stabilizer of one nonrational flag. By the disjointness just proved, $w_{\rm cl}$ has zero restriction to the first summand. In the second summand its exact scalar value at $h^{-1}\ell$, for $\ell\in\mathbf P^1(\mathbf F_q)$ in the original $r$ frame, is
$$
 c(\ell)=\xi(-1/438)^{-1}\xi^2\big((W_r/W_u)(\ell)\big),              \tag{6}
$$
and it vanishes elsewhere. To check the constant, $(\Pi_0(h)e_{\rm ns})(z)$ on rational flags has the same coefficient as $(\Pi_0(h^{-1})e_{\rm ns})(z)$ above, since $(h^{-1})^\dagger\bar h^{-1}=12tu/N(\det h)$. Ratios of the two vector values are unchanged by the common balanced action. The convention for $W_r=0$ still applies. The support before removing these two zeros is one full orbit of the original rational nonsplit torus of $u$, as $h$ commutes with $u$ and this torus acts simply transitively on rational lines.

The permutation summand over $\mathbf C$ contains once each the trivial representation, the quadratic determinant twist of Steinberg, every regular principal series $I(\alpha)$, and every regular cuspidal series $D_\beta$. Here $\alpha$ is a character of $\mathbf F_q^\times$ with $\alpha^2\ne1$, and $\beta$ is a character of the nonsplit torus with $\beta^2\ne1$, each modulo inversion. One can verify the list directly. A nonsplit torus acts regularly on the split projective line, giving one invariant in every $I(\alpha)$. The permutation module on rational flags is $1\oplus\mathrm{St}$, and its quadratic determinant twist has one torus invariant, contributed by $\mathrm{St}\otimes\chi_2(\det)$ since the determinant character on that torus is nontrivial. To obtain the cuspidal characters directly, subtract $\operatorname{Ind}_{D}^{H}\beta$ from $\operatorname{Ind}_{U_0}^H\psi$, where $U_0$ is the upper unipotent group and $\psi$ a nontrivial additive character. The resulting virtual character has degree $q-1$, value $-1$ on nontrivial unipotents, zero on nonidentity split semisimple classes, and $-\beta(t)-\beta(t^{-1})$ on nonsplit classes. This follows from the inducing formula, including for the unique involution in $D$. Its squared norm is one: the contributions to the numerator are $(q-1)^2$, $q^2-1$ and $\tfrac12 q(q-1)(2(q+1)-4)$, using $\beta^2\ne1$. Positive degree gives an actual irreducible, distinct for unequal inversion orbits. Its mean on $D$ is one. The indicated dimensions sum to $q(q-1)$, which proves exhaustion.

In particular for each listed $\sigma$ the characteristic-zero $T_k$-averaged local component at any nonrational flag $z$, in the permutation gauge, is exactly
$$
 \frac{\dim\sigma}{|H|(q+1)}
 \sum_{\ell\in\mathbf P^1(\mathbf F_q)} c(\ell)
 \sum_{t_0\in T_k}\ 
 \sum_{\substack{g\in H\\g h^{-1}\ell=t_0^{-1}z}}
                  \overline{\operatorname{tr}\sigma(g)}.                  \tag{7}
$$
This is the central idempotent followed by the actual rational torus average; the last sum runs over a coset of the true stabilizer. Formula (7) retains all components with their weights. It is a characteristic-zero formula and does not assert the nonvanishing of every component.

For example the *sum* of the weights (6) is $c_*=\xi(-1/438)^{-1}\xi(-3/2)\{J(\chi_2,\chi_2\bar\xi)-J(\chi_2,\bar\xi)\}$ at nontrivial characters. Indeed $r,u$ anticommute. Diagonalize $r$ rationally and write $u$ with off-diagonal entries $b,c$ and $bc=-2$. On the nonzero rational slopes the ratio $W_r/W_u$ is $-2\rho/(z+2/z)$, $z\in\mathbf F_q^\times$. A value $y$ of the denominator occurs $1+\chi_2(y^2-8)$ times. Changing to $w=y^2$ yields the stated difference, with $\chi_2(8)=\chi_2(-8)=-1$. The unaveraged weight has augmentation $q-1$ with the open convention and first coefficient $-4J(2)\bmod m$: the product of the $q-1$ ratios is $-1/4$, as $\prod_{z\in\mathbf F_q}(z^2+2)=8$ by taking the two conjugate roots and then removing zero. The constant from (6) contributes a multiple of $q-1$ to this coefficient. The full trivially projected *mean* divides this sum by $q(q-1)$. An explicit term involving $J(2)$ in one component therefore leaves the nonvanishing of the complete period (1) undecided.

The certificate checks the two compact averages in every norm orbit for $q=157$, both global norms of the fixed odd-coset ideal generator, the Hilbert–rational flag disjointness, (6), and the finite coefficient of the spherical sum. It uses no analytic value as input. The global local-normalization and class identifications are as in R57.161 (9cd35c3976bca0835314259fe45d248bab65757c), R57.164 (d5958f4abbd77f91c22ab51d194d6f88825d10b4) and R57.166 (f468092c060f00e9529c15b476025b9054a4a894). The Waldspurger formula over the totally real field with the genuine class vectors is given in Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Appendix A, especially Theorem A.4, pp. 763–765. The original outstanding assertion concerns the nonvanishing of the complete rational $k$ period to first order for unbounded study primes. Equation (4) eliminates the extra global functional and leaves that arithmetic assertion open.
