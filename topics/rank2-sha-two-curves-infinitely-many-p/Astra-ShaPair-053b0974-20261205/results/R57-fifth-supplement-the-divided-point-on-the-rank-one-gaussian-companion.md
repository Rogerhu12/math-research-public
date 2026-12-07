# A divided toric point and an integral fixed modular comparison on the rank-one Gaussian companion

Let $A=311d$ with $d=137,219$, $B=5A$, and write $E_n:y^2=x^3-n^2x$. Here $E_A$ is the R59 negative companion of the specified $E_d$. The additional curve in this comparison is $E_B$. Use $K=\mathbf Q(i)$, a sufficiently large study prime $p$, and an actual member $s$ of the simultaneous R57 packet. Put $h=(s+1)/p$; $p\parallel s+1$, $s$ is inert, and $[h]G_d^-\ne0$ in $E_A(\mathbf F_s)[p]$ for the fixed rational generator up to fixed finite index. Write $H=H_s$, $\Delta=\langle\sigma\rangle=\operatorname{Gal}(H/K)$, the true order-$p$ ring-class quotient, and $N=\sum_{\Delta}\sigma^j$. Either study splitting type is allowed. The finite exclusions below depend only on the two fixed curves and their fixed old level and maps. Multiplication of a rational map by an integer prime to $p$ will always be stated separately from any assertion about its archimedean norm.

## The seed and the original auxiliary reduction

Take $v^4=5,\ \tau(\delta)=\delta v/v$ over $K$, $E_0:y^2=x^3-5A^2x$, $h_A=(x/v^2,y/v^3):E_0\to E_A$, $h_B=(v^2x,v^3y):E_0\to E_B$. The two transports transform by $\tau,\tau^{-1}$. The inducing character of $E_0$, in the embedding with $[i](x,y)=(-x,iy)$, is $\gamma=\psi_A\tau^{-1}$; $\tau^2=\chi_5\circ N_K$. The character $\tau$ is trivial on rational ideles by transfer in the dihedral extension. For the toric character $\tau$, the Rankin factors are $L(\psi_A,z)L(\psi_B,z)$; the conjugate inducing factor has been conjugated on ideals.

The second factor is nonzero. In [Tunnell's odd squarefree formula](https://doi.org/10.1007/BF01389327) put $a(n)=\#\{2x^2+y^2+32z^2=n\}$, $b(n)=\#\{2x^2+y^2+8z^2=n\}$. Normalizing by its value at $1$ gives $4\sqrt n\,L(E_n,1)/L(E_1,1)=(2a(n)-b(n))^2$. At $213035$ the counts are $832,1728$; at $340545$ they are $992,1920$. One exhaustive calculation is
```python
from math import isqrt

def representations(n, coefficient):
    total = 0
    for z in range(isqrt(n // coefficient) + 1):
        remainder = n - coefficient * z * z
        for x in range(isqrt(remainder // 2) + 1):
            y2 = remainder - 2 * x * x
            if isqrt(y2) ** 2 == y2:
                total += (2 - (z == 0)) * (2 - (x == 0)) * (2 - (y2 == 0))
    return total
```

Thus $E_B(K)_{\rm free}=0$ by analytic rank zero and the isomorphism with its $-1$ twist. The R57 rank-one input gives $L'(E_A,1)\ne0$.

The coherent indefinite quaternion algebra for this seed is split. At split Gaussian primes only the split local group is possible, including $5,73,137$ when applicable. At odd inert primes $\tau$ is unramified and trivial on the inert torus modulo scalars; the elliptic inducing data are unramified up to a quadratic twist from $\mathbf Q$, hence principal series. The same holds at $311$ and at $3$ if it ramifies in the elliptic level. The product sign is minus, and the trivial archimedean toric character occurs on the definite member of the incoherent datum; the parity rule in Tunnell--Saito therefore gives the split member also at 2. In particular one uses a modular curve for the entire fixed old construction. At each nonsplit old place irreducibility and the nonzero torus functional allow a fixed translate of the local newvector followed by the finite compact torus projector. Its inverse toric weight is used. At the split prime $5$, the two inducing characters are ramified, so the newvector has $W(a(y))=\mathbf1_{\mathbf Z_5^\times}(y)$. Translate by the upper unipotent of denominator the conductor of the unit character to obtain its nonzero primitive Gauss sum. At the other ramified split primes the original unit-indicator Whittaker function pairs nontrivially with either unramified branch. These choices persist for the unramified values of the varying ring-class characters at split old primes; at nonsplit old primes those order-$p$ characters are trivial. All old maps and projectors are finite adelic translates and finite linear combinations, with fixed denominators. The old coefficient conjugate is used for the $\bar\tau$ test. One may take fixed fine levels and a fixed unramified inert Hecke degree correction $(q_0+1)-T_{q_0}$ on the CM divisors to remove dependence on a Hodge class. This acts by the same nonzero fixed scalar since $a_{q_0}=0$ for all the inductions used here.

The fixed $\tau$-weighted old trace transported by $h_A$ gives a point $P_A\in E_A(K)_{\rm free}$ nonzero by Gross--Zagier, and hence $P_A=c_dG_d^-$ for a fixed $0\ne c_d\in K$, after allowing a fixed index. Above $s$, let $Y\in E_B(H)_{\rm free}$ be the class-zero partial trace on the unramified modular parametrization. Use the $\bar\tau$-weighted old trace, its coefficient-conjugate test, $h_B$, and the complete $h$-term cell of the $s+1$ projective neighbors. Then $NY=0$ since $a_s=0$. All the neighbors of a given old parent specialize to its relative Frobenius quotient at $s$, since the supersingular elliptic curve has a unique subgroup scheme of order $s$. On fixed old equivariant maps and weights arithmetic Frobenius acts as conjugation on $i$. With $\iota=h_Ah_B^{-1}$ and $\eta_s=\operatorname{Fr}_s(v)/v$, the same evaluation of both transported divisors therefore gives
$$
 \operatorname{red}_s(Y)_{(p)}
       =[h]\,\iota^{-1}[\eta_s^{-1}]\operatorname{Fr}_s(\operatorname{red}_s P_A)_{(p)}.       \tag{1}
$$
Indeed $h_A^{\operatorname{Fr}_s}=[\eta_s]h_A$, and $\operatorname{Fr}_s^2 v=v$ since a reflection squares to one. A change of the label fixing the chosen old orbit accounts for the corresponding whole torus rotation; its effect in (1) is trivial on the collapsed new cell and the fixed old toric unit changes neither assertion below. Formula (1) is the relative Frobenius calculation of R63 with these specified quartic transports. The right side is nonzero by R57. At split $p$, it is nonzero on both Gaussian projections: the nonzero point $[h]G_d^-$ is rational over $\mathbf F_s$, Frobenius interchanges those projections, and all subsequent CM scalars and the transport are units on both projections outside the fixed finite exclusions.

Write $D_\sigma=\sum_{j=0}^{p-1}j\sigma^j$; $(\sigma-1)D_\sigma=p-N$. If $D_\sigma Y=pZ$ in the torsion-free group, then $Y=(\sigma-1)Z$. At the totally ramified prime over $s$, the $p$-primary reduction of this difference vanishes, contrary to (1). There is no $p$-primary torsion over $H$ for large $p$, by the study inertia on the good CM curve and unramifiedness of $H/K$ there. Prime-to-$p$ torsion is harmless in this reduction. At a split study prime the same argument after multiplying by the conjugate Gaussian prime shows $D_\sigma Y\ne0$ modulo each Gaussian prime.

## The integral joint space of elliptic maps

Let $N_0$ be the fixed conductor of $E_0$ and take $X_0(N_0s^2)$ before applying the fixed old test operators. For $\eta\in\widehat\Delta$ use the $p$ normalized eigenlines with series
$$
 f_\eta=\sum_{(\mathfrak a,\mathfrak f_\gamma s)=1}
         \gamma(\mathfrak a)\eta(\mathfrak a)q^{N\mathfrak a}.
$$
At $\eta=1$ this is $f_0+sV_{s^2}f_0$, the $s$-depletion of the fixed newform because $a_s(f_0)=0$. Let $W$ be the corresponding $K$-space in $\operatorname{Hom}_H(J_0(N_0s^2),E_0)\otimes\mathbf Q$, with exactly that line in the old multiplicity space. It has dimension $p$ over $K$. Indeed the simple factors are supplied by the weight-two newforms; on $G_K$ their two characters are $\gamma\eta,(\gamma\eta)^c$. Over $H$ these restrict to the two distinct CM characters of $E_0$. Faltings' isogeny theorem gives one $E_0$-linear elliptic direction for each embedding in the orbit, after fixing the indicated newvector or depleted line. Equivalently the nontrivial orbit is the nontrivial rational summand of $\operatorname{Res}_{H/K}E_0$ in this CM type. Distinct $\eta$ give distinct normalized series because the two infinity types distinguish the inducing character. No integral Hecke projector is used.

Let $A_\sigma=\sigma^\#$ act on the coefficients of a homomorphism. In the chosen CM direction its eigenvalue on the $\eta$ source is $\eta(\sigma)^{-1}$, the ratio of target and source characters. For the fixed Néron differential $\omega_0$, put $b=a_1(r^*\omega_0)$, writing a differential as a series times $dq/q$. The rational Tate cusp and the eigenline formula give
$$
 a_n(r^*\omega_0)
   =\sum_{\substack{N\mathfrak a=n\\(\mathfrak a,\mathfrak f_\gamma s)=1}}
        \gamma(\mathfrak a)\operatorname{Art}(\mathfrak a)^{-1}b .                           \tag{2}
$$
Here Artin acts on $H$; applying $a_1$ after the corresponding coefficient action on $r$ proves (2) including at indices of bad primes. Consequently $a_1:W\to H$ is injective and hence is an isomorphism.

The actual saturated Hom lattice at $p$ goes under $a_1$ to $\mathcal O_H\otimes\mathbf Z_p$. One inclusion follows from good reduction and the rational Tate cusp. For the other, an integral $b$ gives integral coefficients at all places over $p$ by (2). Clear a power of $p$ from the rational map. If its resulting differential is a multiple of $p$ at all Tate cusps above infinity, it is a multiple of $p$ on the good modular curve at those places by the $q$-expansion principle. Factor an integral nonzero map as the optimal quotient to an elliptic curve $E'$, followed by an isogeny to $E_0$. The optimal quotient is smooth on the special fibres at $p$. In fact its connected generic kernel has good reduction; the sequence on $p^n$-torsion is exact as finite flat groups, since the base is unramified and $1<p-1$ (Conrad, [*Finite group schemes over bases with low ramification*](https://doi.org/10.1023/A:1001788509055), Lemma 4.1). After reduction the kernel inclusion is injective on all $p^n$-torsion and the elliptic quotient left over can have only prime-to-$p$ isogeny kernel. Hence its pullback on invariant differentials is primitive. For the remaining isogeny, its dual kernel in $E_0[p^\infty]$ is $G_H$-stable. At inert $p$, any nonzero such kernel contains $E_0[p]$ by the irreducible CM inertia, and one can remove $[p]$. At split $p$, tame inertia separates the two CM axes by a unit difference of eigenvalues. The kernel splits into powers on the two axes, and the isogeny factors, up to prime-to-$p$ degree, through the corresponding Gaussian multiplications on the target (duality interchanges the axes). Divisibility of the differential by $p$ at **all** places over both Gaussian primes forces one factor of each. Thus the map itself is divisible by $p$ in the true Hom lattice. Induction on the cleared power gives the assertion. This proof neither needs cuspidal multiplicity one for other congruent eigensystems nor includes their rational factors in $W$.

The right side is free of rank one over $(\mathcal O_K\otimes\mathbf Z_p)[\Delta]$ by the normal integral basis for unramified local extensions, also when the prime splits in $H$. In particular one can take $r\in W$ integral at $p$ with $N_{A_\sigma}r$ the actual fixed depleted elliptic map up to a fixed $p$-unit. Indeed the latter has $a_1$ equal to the fixed nonzero Néron differential scalar of the fixed modular parametrization, and the trace of $\mathcal O_{H,(p)}$ is onto $\mathcal O_{K,(p)}$. All maps below may be cleared to genuine integral maps by a common positive integer prime to $p$. Its size may depend on $s,p$.

## From the depleted old map to the actual divided elliptic point

Conjugate $K_0(s^2)$ to the inverse image of the split diagonal in $\operatorname{PGL}_2(\mathbf F_s)$, and then pull back to the full projective level. The split diagonal has order $s-1$, prime to $p$. Use all the determinant components and their canonical adelic action. Write $G=\operatorname{PGL}_2(\mathbf F_s)$, $C=\mathbf F_{s^2}^{\times}/\mathbf F_s^\times$ and $C_h\subset C$ of order $h$. Orient $t\in C/C_h$ by geometric reciprocity on the CM point, $\sigma x=t x$; reversing this choice reverses both labels. The depleted differential becomes
$$
 (f_0+sV_{s^2}f_0)|_2\operatorname{diag}(s^{-1},1)
       =F_0+s^{-1}F_\infty,\qquad F_0=s^{-1}f_0(\tau/s),\quad F_\infty=s f_0(s\tau).
$$
These are the two actual degree-$s$ degeneracy maps, with pullback of the elliptic differential. Their coefficients reduce to the difference of the two endpoints because $s=-1\bmod p$. Reposition the ordered pair by $g\in G$ to a pair $(t a,a)$ with distinct adjacent $C/C_h$ labels; $G$ acts doubly transitively. This repositioning matters: two axes related by $i\in C_h$ would give zero after taking the $C_h$ sum. Apply the unaveraged $C_h$ sum to the translated map $r$, and write $r_1$ for the result. On the old CM test this gives
$$
 (N_{A_\sigma}r_1)(x)\equiv (t-1)Y\pmod p                                             \tag{3}
$$
with the same choice of the first cell $a$, up to the fixed nonzero scalar if maps were cleared. This holds also with $x$ replaced by $t^i x$, with all old projectors, and with any fixed translate at another good prime. Old changes are made by the same fixed adelic operators on the joint space; their coefficient conjugates are used on the $E_B$ row. All statements about divisors use the fixed degree correction above. The auxiliary level at $s$ carries the full torus until the $C_h$-sum is taken; central scalars and old CM stabilizers are then treated with the same multiplicities as on the original unaveraged sphere. Equivalently take the projective $C_h$ quotient, whose local reciprocity field over the old field is $H$. No degree of a $p$-cover is inverted.

We give the necessary integral local computation. On the pure nontrivial $A_\sigma$-summand, put $a=A_\sigma$ as coefficient variable, so $\Phi_p(a)=0$; in the chosen embedding $a=\alpha(\sigma)^{-1}$. The local representation is the split depth-zero cuspidal representation with nonsplit torus parameters $a,a^{-1}$. Its restriction to $C_h$-invariants has precisely the characters of $C/C_h$ other than $a,a^{-1}$. These facts follow from Green's character table: the character at a noncentral split regular class is zero and at a nonsplit regular class it is $-\alpha(c)-\alpha(c)^{-1}$. They also show that the division group has no test for the remaining toric characters, since on its torus there are just the two excluded characters. In particular
$$
 F_a(t)=(t^p-1)/((t-a)(t-a^{-1}))
$$
annihilates this actual pure Hom space. For $k\in\mathbf F_p\setminus\{1,-1\}$ and $b=a^k$, lift $F_a(t)/(t-b)$ integrally to a polynomial $L(t,A_\sigma)$ by lifting its coefficients from $\mathbf Z[\zeta_p]$ to $\mathbf Z[\Delta]$. Set
$$
 R=L(t,A_\sigma)r_1,\qquad w=(A_\sigma-1)R .
$$
Then $tw=a^kw$ and $N_{A_\sigma}w=0$. For $v_1=(A_\sigma-1)r_1$ the entire $b$-toric sum is exactly $b(b-a)(b-a^{-1})w$. The two nonzero differences each generate the uniformizer ideal $(a-1)$, including when $k=0$. This equality holds for actual Hom, independently of the chosen lift. At the old specialization $A_\sigma=1\bmod p$ one has $L(t,1)=(t-1)^{p-3}\bmod p$. Thus (3) applies to the norm of $R$ without dividing the old test by a power of $p$.

For a fixed old test, let $\operatorname{ev}_i$ include evaluation on $t^ix$, its complete prescribed old trace, and transport by $h_A$ or $h_B$. The old field is independent of the $p$-ray, and the corresponding old weights cancel the automorphism of the transport. Thus these are actual elliptic points over $H$. One may take each $t^ix$ first in the full ring-class compositum and use $C_h$ invariance. The same construction over $H H_\ell$ applies after inserting an additional good-prime zero cell. Write $F_i=\operatorname{ev}_i(R)$, $Q_i=\operatorname{ev}_i(w)$, and $Q=Q_0$. Because $A_\sigma$ acts by coefficient conjugation and $\sigma x=t x$, not by deck action on the map,
$$
 Q_i=\sigma F_{i-1}-F_i,\qquad
 \sigma\operatorname{ev}_0(w)=\operatorname{ev}_0(A_\sigma tw)
                              =\operatorname{ev}_0(A_\sigma^{1+k}w).
$$
The same formula holds for all coefficient multiples of $w$. Put $e=(1+k)^{-1}$ in $\mathbf F_p$. It follows that $Q_i=\sigma^{eki}Q$ and $N_\sigma Q=0$. For example on the $h_B,\bar\tau$ row with integral toric character $\bar\tau\chi_s$, $a=\alpha^{-1},\,b=\chi_s^{-1}$, the eigencharacter of the evaluated point is $(\alpha\chi_s)^{-1}$ and its target is $E_B$. On the $h_A,\tau$ row it is likewise $(\alpha\chi_s)^{-1}$ on $E_A$, with the conjugate inducing branch now $\psi_B\alpha\chi_s^{-1}$ after conjugation on ideals. If the toric character in either convention is written with $\chi_s^{-1}$, replace $k$ by $-k$ and $e$ by $(1-k)^{-1}$.

Telescope $U_j=\sigma^j F_{-j}$: $U_{j+1}-U_j=\sigma^{ej}Q$. Therefore
$$
 \operatorname{ev}_0(N_{A_\sigma}R)
  =pF_0+\sum_{j=0}^{p-2}(p-1-j)\sigma^{ej}Q
  \equiv -D_{\sigma^e}Q\pmod p .
$$
On the $E_B$ single-$s$ row the same point, by the integral old specialization in (3), is congruent to $(\sigma-1)^{p-2}Y=-D_\sigma Y\bmod p$; here $NY=0$ and $D_\sigma=-\sigma(\sigma-1)^{p-2}\bmod p$. This proves the point congruence
$$
                    D_{\sigma^e}Q\equiv D_\sigma Y\pmod p,                               \tag{4}
$$
up to the common clearing unit and orientation fixed in (3). Both sides are genuine Mordell--Weil points. In particular (1) makes the left side nonzero at every Gaussian study place. If $Q$ were divisible by $\sigma-1$ in the completed Mordell--Weil lattice, $D_{\sigma^e}Q$ would be divisible by $p$ there, since $N_\sigma E_B(H)_{\rm free}=0$ and $(\sigma^e-1)D_{\sigma^e}=p-N_\sigma$; the two differences generate the same ideal. This contradicts (4), also after either Gaussian projection if $p$ splits. Thus $Q$ is a nonzero point, primitive for the cyclotomic uniformizer at every study place. The statement holds separately for every $k\ne\pm1$. In particular the integral division by precisely the two factors in the complete toric sum has nonzero evaluation on this specified single-star seed. If the cyclotomic slot of $E_B(H)$ is identified as a line, the ratio of $Q$ to $Y$ is a unit at each such place. This follows also directly from (4) on that line, and asserts no bound at the archimedean places.

For clarity about the rank of this slot, the nonzero nontrivial-frequency projections of $Q$ give nonzero toric periods for the corresponding moving $\Pi_\alpha$, and Gross--Zagier therefore gives $L'(\psi_B\alpha\chi_s,1)\ne0$: in its Rankin product the $B$-factor has negative sign and the $A$-factor positive sign at a single inert conductor. Alternatively the one-prime analytic estimates of R57 apply verbatim to these fixed Hecke characters. All nonzero powers give conjugate factors. Gross--Zagier and Kolyvagin--Logachev for the resulting weight-two modular factors imply analytic/algebraic rank one per Gaussian character. Since $E_B(K)_{\rm free}=0$, $E_B(H)_{\rm free}\otimes_{\mathbf Z[i]}K$ is one-dimensional over $K(\zeta_p)$.

## What the comparison reads at a second small auxiliary prime

At any additional $ \ell $ in the same packet, the congruence before (4) applies to the fixed $h_A,\tau$ tests and their complete $\ell$-cells, now valued in $E_A(H H_\ell)$. To get a specified Fourier orbit at $\ell$, take a literal trace of the form $\sum_{j=0}^{p-1}\sigma^{cj}\sigma_\ell^j$ with the exponent chosen to kill the desired character on this diagonal subgroup. The other $s$ coefficient variable is already realized by $A_\sigma\mapsto\sigma^e$ on the divided point. The image lies in the degree-$p$ diagonal subfield, and the raw $s$-toric projection differs from it by $(\sigma^e-1)^2$ times a cyclotomic unit. These are integral group operations.

The R57 two-small-prime central mean extends to the fixed $B$ by the same lattice estimate, deleting its finitely many old Euler primes: the nonzero rational-axis coefficient is $2L^{(2B)}(1,\chi_{-4})$; at two inert conductor primes its sign is positive. The derivative mean for $A$ is already the original one. Pick a nonzero character orbit in each mean. If the orbits differ, rescale their two representatives so that their product is trivial at $\ell$. With $\alpha^2=\xi_+\xi_-$, $\chi^2=\xi_-/\xi_+$, $\alpha$ has conductor $s$, $\chi_s\ne\alpha_s^{\pm1}$, and the Rankin product on the $h_A,\tau\chi$ row is
$$
                  L'(\psi_A\alpha\chi,1)L(\psi_B\alpha\chi^{-1},1)\ne0.                 \tag{5}
$$
The divided map is a test there. At $s$ it is a nonzero torus eigenvector (nonzero already by (4)); the other local vectors are the fixed tests just described and the trace-zero spherical neighbor at $\ell$. Gross--Zagier gives a nonzero period on the full modular factor. Over the compositum with the fixed old field the two CM characters split in characteristic zero. The complementary component has zero Mordell--Weil rank by the nonzero central value of $L(\psi_B\alpha\chi^{-1},1)$ and the rank-zero theorem for its weight-two modular factor. The remaining component is the one on which the specified elliptic Hom and $h_A$ are nonzero, so the displayed trace is non-torsion on $E_A$ in the stated field. If the two selected orbits agree, use the fixed map and a common toric orbit directly instead.

The normalized local factor at $s$ is $(s-1)/(s+1)$ on the divided eigenline in mass-one normalization: the raw integral is one, the base-change Euler factor is one since both characters are ramified, and $L_s(1,\mathrm{Ad})=L_s(1,\eta_K)=(1+s^{-1})^{-1}$. At $\ell$ the normalized factor is $\ell/(\ell+1)^2$. A complex character projection of the actual diagonal trace is $\ell+1$ times the corresponding probability toric point (the cell contains $h_\ell=(\ell+1)/p$ neighbors). Thus the two factors of $\ell+1$ cancel on taking the height. Comparing the two Gross--Zagier formulas with one polarised moving Hom direction requires the true old local vectors and their duals; any archimedean height still depends on the sizes of the real conjugates of the single-star coefficient and the two Rankin values. Primitivity in (4) does not bound those sizes. This construction controls the original elliptic companion $E_A=E_d^-$. It changes the other toric factor from $E_d$ to $E_B$; neither the original $E_d$ double-star, its angular scalar nor its usual primary group has been proved nonzero or finite by this comparison.
