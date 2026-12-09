# Two complete auxiliary-prime products for the individual original curves on one integral quaternion norm shell

Write $K=\mathbf Q(i)$, $S=\{2,3,73,137\}$, $\theta=\delta_{-3}^{-1}$, $\kappa=\theta^2=\chi_{-3}\circ N_{K/\mathbf Q}$, $a=\chi_{137}\circ N$ and $c=\chi_{73}\circ N$. As in R195 use the single rational curve $E':y^2=x^3+3x$, its representation $\pi'=\mathrm{AI}_K(\psi_1\theta)$, and $D=K+Kj$ with $j^2=-3$, $jX=\bar Xj$. This construction uses auxiliary primes $q$ split in $K$. They are independent of the study primes $p$ of either splitting type. We write $E_d:y^2=x^3-d^2x$. Set $(d_a,b_a)=(137,411)$ and $(d_c,b_c)=(219,73)$. Both $E_{d_\lambda}$ have rational rank two and central value zero. The fixed rank-zero curves $E_1,E_3,E_{73},E_{411}$ have respective values $1/4,1,4,4$ on dividing by the single positive lattice generator $\Omega_d=\Omega_1/\sqrt d$. These are the R105/R195 Tunnell normalizations.

Fix a prime $\mathfrak q=(\pi)$ above $q\notin S$, with $\pi$ primary. Use the same $\mathbf F_q$ for the two Gaussian evaluations of $X,\bar X$. There are two explicit elements $B_{\lambda,\mathfrak q}\in\mathbf F_q^\times$, independent of $p$. They use precisely the same integral quaternionic function and the same primitive norm-$q$ ideals. Their two weights differ just by the one fixed old sign $a$ or $c$. For $m=p^e\mid q-1$, write $J:\mathbf F_q^\times\to\mathbf Z/m$ for the discrete logarithm to this quotient. The same orientation is used for both curves. For sufficiently large $p$ impose the single generic condition $\pi\bmod\mathfrak p\notin\{1,-1\}$ in the chosen Gaussian study embedding. Then at a split study prime, for each of the two original curves,
$$
 \min\{e,\operatorname{length}_{\mathbf Z_p}\mathrm{Sha}(E_{d_\lambda}/\mathbf Q)[p^\infty]\}
      \le v_m\!\big(J(B_{\lambda,\mathfrak q})^2\big),\qquad
 v_m(u)=\min(e,v_p(u)).
 \tag{1}
$$
We allow infinite length. At an inert study prime, $J(B_{\lambda,\mathfrak q})\ne0\bmod p$ gives $\mathrm{Sha}(E_{d_\lambda}/\mathbf Q)[p^\infty]=0$. A nonzero first digit also gives this conclusion at a split study prime by (1).

There is a choice-free lift of the *square* of each product to a Gaussian number of norm one. Write $\omega=(-1+j)/2$ and $\mathcal O=\mathbf Z[\omega]+i\mathbf Z[\omega]$, the maximal class-number-one order of discriminant three. For $\gamma=X+Yj\in\mathcal O$ put
$$
 Q(\gamma)=X^2+3Y^2=N_{\mathbf Q(i,\sqrt{-3})/K}(X+\sqrt{-3}Y).
$$
With the fixed old integer weights $F_\lambda$ defined below, one has
$$
 B_{\lambda,\mathfrak q}^{\,2}=
 \left(\prod_{\substack{\mathfrak a=\gamma\mathcal O,\;N\mathfrak a=q\\ F_\lambda(\gamma)\ne0}}
   \left(\frac{Q(\gamma)}{\overline{Q(\gamma)}}\right)^{F_\lambda(\gamma)}\right)
          \bmod\mathfrak q .                                             \tag{2}
$$
Every factor on the right is a unit at both primes above $q$. The expression in parentheses depends on the rational prime $q$ and the fixed old weight, independently of the choice of $\mathfrak q$. Conjugate reduction gives its inverse. There is no root chosen to define the expression in $K$. On the old $219$ four-colour ray $(3/q)=1,(219/q)=-1$, put $N_1=(1-\pi)(1-\bar\pi)$ and $N_{219}=(1+\pi)(1+\bar\pi)$. The original full product $\mathcal B_q$ of R105 and the same $B_{c,\mathfrak q}$ satisfy
$$
 9N_1\,J(B_{c,\mathfrak q})^2=A_0^2 N_{219}\,J(\mathcal B_q)^2
            \pmod m,                                                     \tag{3}
$$
where $A_0\in\mathbf Z\setminus\{0\}$ is a single explicitly defined old sum, with the same complete compact multiplicity used in the two new products. The general formulas (1) and (2) do not impose either of these two Legendre symbols.

## A common old vector with separated compact characters

Use the integral model of R195. First take a rational vector $v_0$ spherical at $73,137$ and everywhere away from $2,3$, in the $+1$ eigenspace for the *simultaneous* $j_S$. Choose it with nonzero unshifted $\theta$-period. This follows by exactly the R195 local test at $2,3$ and the spherical tests elsewhere: the $\theta$ and $\theta^{-1}$ functionals are distinct on the old compact space at $3$, so the $\theta$ functional does not vanish on the simultaneous plus space. Waldspurger and $L(E_1,1)L(E_3,1)\ne0$ identify its global nonzero functional. The finite Hecke realization over $\mathbf Q$ lets one take a rational point outside its kernel. At $73,137$ the matrix for $j$ is an integral unit, so adjoining these two factors to $j_S$ has no effect on $v_0$. At $3$, $\pi'_3$ is the tame depth-zero dihedral representation of R195. Its division-algebra transfer on the residue-unit torus is the sum of the two conjugate quartic lines. Choose $e_3\in\mathcal O_{K,3}^\times$ on which $\theta_3(e_3)=i$. On this whole local representation $R(e_3)^2=-1$, and $j e_3 j^{-1}=\bar e_3$ acts as $R(e_3)^{-1}=-R(e_3)$ since $e_3\bar e_3$ is central. This also proves anticommutation on the full old space used here.

At either odd split prime $\ell=73,137$ use Gaussian eigen-coordinates and the matrix $j=\left(\begin{smallmatrix}0&-3\\1&0\end{smallmatrix}\right)$. Let $t(u)=\operatorname{diag}(u,1)$ and $s_\ell=\left(\begin{smallmatrix}\ell&1\\0&1\end{smallmatrix}\right)$. The vertices $t(u)s_\ell$, for $u\in\mathbf F_\ell^\times$, are the complete open neighbours. On a spherical vector define
$$
 T_\ell v=\sum_{u\in\mathbf F_\ell^\times}\left(\frac{u}{\ell}\right)
                    R(t(u)s_\ell)v .
$$
Lifts of the unit representatives do not matter. The left action of $j$ takes the actual line $u$ to $-3/u$. The sign of the translate under $j_S$ is therefore $(-3/\ell)$, which is $-1$ for $137$ and $+1$ for $73$. Fix
$$
                  v=v_0+R(e_3)T_{137}v_0+T_{73}v_0.                     \tag{4}
$$
All these translations act on the rational space of functions; the factor $R(e_3)$ is an actual translation, not multiplication of rational functions by $i$. Scale $v_0$ once so all the values in (4) are integral. The vector $v$ is fixed by $j_S$.

For the local old toric functional with character $\chi_\lambda=\theta\lambda$, $\lambda=1,a,c$, only the corresponding summand of (4) contributes. At an old split place the nontrivial $\lambda$ is the primitive Legendre character on the ratio-unit group at its own conductor prime and is unramified at the other prime. The unit average on a spherical vector kills a ramified character; the Legendre translate sum kills an unramified one. At its active prime $\ell$, the sum multiplies the single open test by $\ell-1$. The extra translation $e_3$ in the 137 test gives its unitary toric phase of absolute value one. At $3$ both additional norm characters are trivial: norms of unramified uniformizers have even valuation. At $2$ both rational discriminants are $1\bmod8$. These facts remain true after any odd-order angular character at $q$ is added, since it is unramified and trivial on the projective torus at the two nonsplit old places. At a split old place its uniformizer value may be nontrivial, and is retained by the one-shell local comparison below.

## The two finite elements and their absolute squares

Choose compact open subgroups of the old projective unit tori which fix $v$ on the right, kill the old characters, are stable under conjugation, and exclude the nontrivial projective Gaussian root of unity. Let $U$ be the product over $l\in S$ of the resulting *finite projective unit quotients*, before quotienting by the diagonal projective Gaussian units. The full set is important for pointwise symmetries of the weights. Choose unit representatives $t_s$ supported at $S$ for its elements. Define
$$
 A_0=\sum_{s\in U}\theta(t_s)v_0(t_s),\qquad
 L_\lambda(\gamma)=\sum_{s\in U}\chi_\lambda(t_s)v(\gamma_S^{-1}t_s),
 \qquad F_\lambda(\gamma)=\operatorname{Im}L_\lambda(\gamma).
 \tag{5}
$$
In the last evaluation the components outside $S$ are the identity, and $\gamma$ has reduced norm prime to $S$. These functions depend on the old components of $\gamma$ through one fixed finite quotient of $\prod_{l\in S}\mathcal O_l^\times$, after shrinking to normal open level if necessary. The two rows use the same $\operatorname{Im}\theta(t_s)$, multiplied by the prescribed real sign $\lambda(t_s)$. $A_0$ is a nonzero rational integer: conjugation using $j_S$, the substitution $s\mapsto\bar s$, and rationality of $v_0$ make it real. The split auxiliary level is not present in this sum. The two unmarked $\chi_\lambda$ periods with $v$ vanish for $\lambda=a,c$ by Waldspurger and their rank-two central factors.

For $q$ as above form the full polynomial over the odd ratio quotient
$$
 P_{\lambda,q}(X)=
   \sum_{s\in U,\ u\in\mathbf F_q^\times}
       \chi_\lambda(t_s)\,v(t_s t(u)s_q)\,X^{J(u)},\qquad
 B_{\lambda,\mathfrak q}=
     \prod_{s\in U,\ u\in\mathbf F_q^\times}
       u^{\,\operatorname{Im}\chi_\lambda(t_s)\ v(t_s t(u)s_q)} .
 \tag{6}
$$
Here $s_q$ has the same split matrix with $q$ in place of $\ell$. The ideles in (6) have disjoint supports. In the polynomial fix the Artin convention by giving $t(u)$ the coordinate $J(u)$, and use this same convention in the two Gaussian CRT elements. Reversing the convention inverts the polynomial variables together and changes the logarithms together. The product, defined before projection to any $m$, is an honest element of $\mathbf F_q^\times$.

The actual compact period integrals are computed by these sums divided by their compact masses. Indeed class number one of $K$ allows one to principalize the ideal of a finite idele and so choose unit representatives. The all-unit representatives are then identified by rational local units and diagonal $\mu_4/\mu_2$. This last projective group has order two; its nonidentity rotates $u$ to $-u$, invisible at odd-order characters. Our convention counts both its representatives in the unmarked sum and in the open packet. Thus the old factor $|U|$ is common and the added open vertex contributes the factor $q-1$ in comparing the compact probabilities. In particular no division by $m$ occurs.

Put $h=J(-3)/2$ in $\mathbf Z/m$. On the actual split chart $j$ carries $u$ to $-3/u$. Left multiplication by the rational $j$ and right invariance under the old $j_S$ in (4) give
$$
    \overline{P_x}=P_{2h-x},\qquad
    P_x=[X^x]P_{\lambda,q}.
 \tag{7}
$$
At the other good places $j$ is an order unit; its norm at $3$ has already been accounted for. Equivalently $X^{-h}P_{\lambda,q}$ is real at every unitary character. At the trivial character the integral is zero: applying the unweighted open-neighbour operator gives the full Hecke eigenvalue times the zero unmarked $\chi_\lambda$ period minus the two horizontal translates of that same zero period. In particular both its real and imaginary unweighted sums vanish exactly.

Let $K_{\lambda,q}$ denote the R57.11/R55 integral two-puncture Gaussian Eisenstein–Kronecker element of the curve with CM character $\psi_1\lambda$, and similarly for $\lambda\kappa$. At a nontrivial character of $C_m$ it evaluates to the corresponding complete central value divided by the single $\Omega_d$; at augmentation it retains both deleted Euler factors. This CRT construction applies to all four good odd twists here: the type-one CM character and the same simultaneous inversion are used on the two coordinates. Its evaluations have coefficients in the unramified study integers after the fixed old enlargement. For $\lambda=a,c$ the identity on the entire group ring is
$$
       (X^{-h}P_{\lambda,q}(X))^2
       =4A_0^2 q\,K_{\lambda\kappa,q}(X)\,K_{\lambda,q}(X^{-1}).
 \tag{8}
$$
To check its scale take any nontrivial $\nu$ of the finite quotient, including nontrivial characters of lower order. The actual toric factorization on the fixed representation, as in R195, is $L_K(\psi_1\lambda\kappa\nu,1)L_K(\psi_1\lambda\nu^{-1},1)$. The conjugation reindexes Gaussian ideals in the second factor. Use the compact Waldspurger formula relative to the unmarked $\theta$-period of $v_0$. At the added split prime $q$ the primitive unit character has conductor one. In the translated spherical Kirillov test its unit integration leaves precisely the conductor-one Gauss shell. The normalized squared local factor is $q/(q-1)^2$ including the split local Rankin normalizer, as in R184/R197. Its raw open sum multiplies by $q-1$. At $\ell_\lambda=137$ or $73$ the unique active old summand of (4) also contributes the normalized factor $\ell_\lambda/(\ell_\lambda-1)^2$ and the open multiplier $\ell_\lambda-1$. The extra unramified character at either split prime changes only the absolute-one phase of that single shell. All other spherical normalized tests are one. The two fixed nonsplit old tests in the selected summand are unchanged up to its $e_3$ unitary scalar, and the definite real test is unchanged. This remains valid for a non-pure $v_0$: the two split spherical factors are one-dimensional, and after their removal the identical multilinear old functional is being paired with the identical old tensor. One uses the single full level on all these vectors, so its Haar and adjoint factors agree. No comparison of absolute norms of different rational representations or their newvectors is needed.

Accordingly the squared absolute value is the square of the donor period times
$$
 \ell_\lambda q\,
 \frac{\Omega_{d_\lambda}\Omega_{b_\lambda}}{\Omega_3\Omega_1}
 \frac{K_{\lambda\kappa,q}(\nu)K_{\lambda,q}(\nu^{-1})}
 {(L(E_3,1)/\Omega_3)(L(E_1,1)/\Omega_1)} .
$$
The period ratio is $1/\ell_\lambda$, and the old algebraic denominator is $1/4$. By (7) the centered square itself is the absolute square. This proves (8) at every nontrivial character without dividing by any target. At augmentation one target factor and the raw target period both vanish. Character separation on this torsion-free finite cyclic algebra gives (8), including its norm line with coefficient zero. The single fixed constant $4A_0^2$ in particular does not refer to a choice of study embedding.

Use $X=1+x$ and reduce in $(O/m)[x]/x^3$. The first coefficient of $P_{\lambda,q}$ is purely imaginary: (7) and zero augmentation give its conjugate as its negative modulo $m$. Its imaginary part is exactly $J(B_{\lambda,\mathfrak q})$ by (6). Centering does not change this coefficient. Thus the quadratic coefficient of (8) gives the signed relation
$$
  -J(B_{\lambda,\mathfrak q})^2
     =4A_0^2 q\,[x^2]\{K_{\lambda\kappa,q}(1+x)
                             K_{\lambda,q}((1+x)^{-1})\}\pmod m.
 \tag{9}
$$
For (3), take $\lambda=c$. Here $K_{219,q}$ has augmentation zero and first coefficient zero modulo $m$ by R105's full oscillator identity. Also $K_{73,q}(1)=4N_{219}/q$ on this ray. Substituting $-N_1[x^2]K_{219,q}=(J(\mathcal B_q)/12)^2$ from R105 in (9) gives precisely (3). This uses the generic $N_1$ unit, and does not choose a sign between two nonconstant period germs.

## From the open stars to the same Gaussian integer on every ideal

The reduced norm on $\mathcal O$ is $NX+3NY$. One can see class number one either in the discriminant-three order calculation of R167/R174 or directly: the lattice $\mathbf Z[\omega]\oplus i\mathbf Z[\omega]$ in the two orthogonal Eisenstein planes has norm covering radius squared at most $2/3<1$. Right Euclidean division follows by approximating a quaternion quotient by this lattice. Its norm-one units are the twelve elements $\mathbf Z[\omega]^\times\cup i\mathbf Z[\omega]^\times$, since the two plane norms are nonnegative integers. For each of the $q+1$ projective lines the integral right ideal of matrices at $q$ with image in that line, and with full order away from $q$, is principal. Its generator may be taken of reduced norm $q$: the norm ideal of this generator is $q\mathbf Z$ and the norm is positive. Generators differ by right order units. Use the split matrix
$$
   \gamma=X+Yj\ \longmapsto\
     \begin{pmatrix}X&-3Y\\ \bar Y&\bar X\end{pmatrix}
         \quad\bmod\mathfrak q .
 \tag{10}
$$
At $q$ this is the maximal split order (the change of coordinates is invertible away from $2,3$). An open line has slope $u$ for the line spanned by $(u,1)$ with $u\in\mathbf F_q^\times$, and $t(u)s_q$ gives precisely its ideal. In (6) left-multiply by $\gamma^{-1}$. At $q$ the resulting factor lies in the local maximal compact; elsewhere outside $S$ all finite components are also maximal units. The weight-two definite real vector is constant. This proves the pointwise identity
$$
 \sum_{s\in U}\operatorname{Im}\chi_\lambda(t_s)\,v(t_s t(u)s_q)
                         =F_\lambda(\gamma).                            \tag{11}
$$
In particular a sum over right ideals counts a line once. Directly $F_\lambda(\gamma\varepsilon)=F_\lambda(\gamma)$ for $\varepsilon\in\mathcal O^\times$, by rational left translation and its maximal components outside $S$.

Here are three separate symmetries needed at the zeros and the omitted lines. For a Gaussian old unit idele $\alpha_S$, (5) reindexes by $t_s\mapsto\alpha_S t_s$ and gives
$$
 L_\lambda(\alpha_S\gamma_S)=\chi_\lambda(\alpha_S)L_\lambda(\gamma_S)
 \tag{12}
$$
when both sides are read on the old components. In particular $F_\lambda(\zeta\gamma)=F_\lambda(\gamma)$ for $\zeta\in\mu_4$: the product of the old characters on the rational $\zeta$ is one, since its other finite components are unramified and its infinite finite-order component is trivial. This uses the entire $U$ in (5). Secondly $F_\lambda(j\gamma j^{-1})=-F_\lambda(\gamma)$. The order is preserved by $j$, which acts on the coordinates by $X,Y\mapsto\bar X,\bar Y$. Left rational translation by $j$ in the finite evaluation, right translation by $j_S^{-1}$ fixing $v$, and $s\mapsto\bar s$ carry $L_\lambda(\gamma)$ to its complex conjugate. Finally the two horizontal ideals have generators $\pi,\bar\pi$, both units at $S$. By (12) their $L_\lambda$ values are fixed phases times $L_\lambda(1)$, which is zero by the global unmarked period. All their right generators therefore have weight zero. The sum of the open $F_\lambda$'s is zero by (7), or by pairing under $j$ which exchanges $u$ and $-3/u$.

For an open line (10) gives the two simultaneous equations
$$
                 X=u\bar Y,\qquad -3Y=u\bar X\pmod{\mathfrak q}.
$$
They give $3Q(\gamma)=u^2\overline{Q(\gamma)}\bmod\mathfrak q$ even when one column vanishes identically. To justify division on every nonzero-weight row, first note that $X+Y,2Y\in\mathbf Z[i]$ and
$$
   X^2+3Y^2=(X+Y)^2-2(X+Y)Y+4Y^2\in\mathbf Z[i].
$$
It is nonzero for norm $q$, since $-3$ has no square root in $K$. If its numerator or denominator vanishes at $\mathfrak q$ on this open line, both do, and consequently $Q(\gamma)\in q\mathbf Z[i]$. But $0<|Q(\gamma)|\le |X|^2+3|Y|^2=q$. Therefore $Q(\gamma)=q\zeta$ for a Gaussian unit $\zeta$. Equality in the triangle inequality says that each of $X^2$ and $3Y^2$, when nonzero, has that same argument $\zeta$. Hence $X=\zeta\bar X$ and $Y=\zeta\bar Y$, also when one coordinate is zero. This is the *exact* quaternion equality $j\gamma j^{-1}=\zeta^{-1}\gamma$. The two old symmetries in (12) and after it force $F_\lambda(\gamma)=-F_\lambda(\gamma)$, and so this row has zero integer weight. Thus no residue $0/0$ is assigned a value.

Under right multiplication by $\omega$ the polynomial $Q$ is unchanged: it is the product of the two linear forms $X\pm\sqrt{-3}Y$, which acquire inverse cubic-root multipliers. Under right multiplication by $i$ the coordinates are $iX,-iY$ and $Q$ changes sign. Therefore $Q/\bar Q$ is unchanged by every right order unit even in characteristic zero. On every contributing ideal it has norm one, is a unit at both places over $q$, and reduces to $u^2/3$. Multiplication with the integer weights (11) gives (2), since the exponent sum of the constant $3$ is zero. One may use (2) for both the original split and inert study types without selecting a study-dependent generator of a quaternion ideal.

## Usual Selmer control

For clarity this step applies the actual one-auxiliary-field control in R55 to each $d$, before any new square is used. For $p$ split in $K$, take the degree-$m$ ratio extension of $K$. The two places of $K$ over the rational prime $q$ both ramify in its nontrivial characters, with exponent one. The relaxed CM Selmer comparison of R57.14/R55 at the selected ordinary place gives
$$
 K_{d,q}\in (\delta)^r\prod_i(\delta,p^{h_i})
                         \ \subset O[C_m],\qquad \delta=X-1,           \tag{13}
$$
where the usual ground dual over $\mathbf Q$ is $\mathbf Z_p^r\oplus\bigoplus_i\mathbf Z/p^{h_i}$. Here $r\ge2$. To apply the comparison for $d=137$ as well as $219$, the residual character on the chosen CM component is nontrivial on the complementary study decomposition group; the nonanomalous ordinary unit root follows from rational full two-torsion and Hasse for these fixed curves at sufficiently large split $p$. The complementary factor of the shifted Fitting formula is killed by this character. The two study Euler factors and fixed periods in its integral comparison are units. The ground usual dual is a quotient of the relaxed dual by the same residual descent: a finite $p$-extension cannot trivialize the nontrivial prime-to-$p$ residual CM character. At nontrivial ratio characters no separate puncture remains outside their conductor; at augmentation the central value vanishes, and the finite deleted Euler factors have no complex pole since the two Frobenius numbers have absolute value $\sqrt q$. These are all the curve-dependent inputs in the R55 use of R57.14 and Kataoka's formula (Tokyo J. Math. 45 (2022), Theorem 1.4, Definitions 2.6, 2.14 and 6.5). R57.14 treats both $d$ explicitly; the R55 change is from inert auxiliary primes to the two punctures above the single split rational $q$. They hold for $137$ with its own fixed conductor just as for $219$. Formula (13) concerns the actual two punctures of the split rational $q$, and the trivial action on the ground quotient gives the displayed augmentation ideal and factors.

The other curve in each pair in (8) is $b=411$ or $73$, of fixed nonzero normalized central value $4$. Its two Euler factors at augmentation are $1-\chi_b(q)/\pi$ and $1-\chi_b(q)/\bar\pi$, units since $q=1\bmod m$ and $\pi\bmod\mathfrak p\ne\pm1$. Thus $K_{b,q}$ is a unit of the local cyclic group ring. Formula (13) annihilates the linear term of each original rank-two target modulo $m$, including after simultaneous inversion. If $r>2$ its quadratic coefficient is also zero; if $r=2$ that coefficient lies in $p^{\sum h_i}O/m$. This follows by substituting $1+x$ with $x^3=0$, using $p>3$ and $m\mid\binom m2$. Combining (9) and the unit donor proves (1). The Kummer exact sequence and rational rank two identify the excess corank and finite summands with the usual primary group. All fixed bad primes in $A_0$, old local data and periods are excluded once.

At an inert study prime use $m=p$. If the first digit $J(B_{\lambda,\mathfrak q})$ survives, the full centered period at every nontrivial ratio character has valuation exactly one in $\nu-1$ by (7), its zero mass and its unit linear coefficient. Its square (8), the donor unit and unramified study coefficients then give valuation exactly two for each of the $p-1$ nontrivial central values of the original $E_d$. Inversion permutes those characters. Take the connected primitive augmentation variety of R57.9/R54/R55 over $\mathbf Q$, $\ker(\operatorname{Res}_{H^c/\mathbf Q} E_d\to E_d)$, where $H/K$ is the cyclic ratio field and $H^c$ its degree-$p$ real fixed field. The integral augmentation lattice and primitive residual kernel are the same cyclotomic trace lattice tensored with $E_d$, with residual two-dimensional kernel $E_d[p]$. The archimedean period divided by $\Omega_d^{p-1}$ is a study unit as in R57.9; at the good study prime the ratio extension is unramified and its angle on the rational ideal $(p)$ is one, so the finite-flat condition pulls back to the original one. At fixed bad places the fixed potentially good reduction degrees and component bounds are prime to sufficiently large $p$; equivalently use R54's prime-to-$p$ old inertia comparison for a fixed $j=1728$ twist. There is no rational residual torsion on the variety or its dual, since the two Gaussian study inertia characters of $E_d[p]$ are nontrivial and interchanged by conjugation. At $q$, the two Frobenius eigenvalues are $\chi_d(q)z,\chi_d(q)z^{-1}$, with $z=\pi\bmod\mathfrak p$, neither equal to $1=q\bmod p$. Hence both unramified and singular local cohomology of $E_d[p]$ vanish there, and the primitive rational $p$-component group at $q$ is zero by the residual component calculation of R54/R55. This verification uses no sign restriction on $\chi_d(q)$.

The product of the $p-1$ central values has study valuation two in rational $v_p$ normalization. The rank-zero finiteness theorem and the CM newform BSD formula (Burungale–Flach, Corollary 8, as in R55) therefore give rank zero and usual primary order $p^2$ for this primitive augmentation. The actual ground $p$-Selmer group injects into its primitive socle by the local identifications just given and the absence of global invariants. Its dimension is at most two, and the two ground Mordell–Weil directions already contribute two. This proves $\mathrm{Sha}(E_d/\mathbf Q)[p]=0$ and hence the asserted vanishing of its entire primary group. This argument supplies only the first digit at an inert study prime.

A simultaneous consequence of the tightness calculation of R109 is that an unbounded joint order on a set of auxiliary primes of positive upper density would suffice for the original infinitude. Precisely, the cofinite failure hypothesis implies tightness of $\operatorname{lcm}(\operatorname{ord}B_{a,\mathfrak q},\operatorname{ord}B_{c,\mathfrak q})$ in the R109 upper-density sense. Indeed a simple large study prime in $q-1$ at which the generic Gaussian condition holds divides neither order by the two first-digit implications. The exceptional powerful factors of $q-1$, the fixed finite study factors, and the $\pi\equiv\pm1\bmod p\mathbf Z[i]$ factors are bounded in density by the same R109 tails. No simultaneous independence assertion is required. This also applies to the norm-one residues (2), because the order of a square differs from the original order by a factor at most two. A single nonzero finite example, or the separate large orders of selected factors in (2), does not establish failure of this tightness for the complete weighted products.


**Independent verification.** Root and the original-cycle reviewer read the complete proof separately. The old compact group in (5) is the full projective unit quotient before removal of the global order-two projective unit; this convention is retained in A0 and in both products. The local factor in (8) is therefore exactly 4 A0^2 q, including the active old star and both fixed real periods. The audit checked the centered imaginary first coefficient and the negative sign in (9), as well as the exact old 219 comparison (3).

For (2), the integral identity for Q, the generators omega and i of the twelve right units, the true simultaneous column equations on the open line, and the horizontal rows were checked independently. A possible zero in either residue of Q forces Q=q times a Gaussian unit; the two genuine old symmetries then force the integer weight to be zero. No 0/0 residue is used. At inert study primes the residual primitive socle is the original E_d[p]: complex conjugation fixes the cyclotomic norm element (X-1)^{p-1}, so no quadratic sign twist is introduced. The ordinary full-length statement and inert first-digit statement have the distinct scopes written in (1) and in the last section. Tightness of the joint residue order remains a consequence of the hypothetical cofinite failure, not a contradiction already established.
