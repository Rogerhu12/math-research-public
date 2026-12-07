# R1295. The genuine rank-one Heegner pair in the second quasi-canonical shell

**Proved.** The whole original first-layer comparison gives a two-term congruence on its marked quasi-canonical disk. A nonzero numerator differential coefficient at degree $2p+1$ suffices for whole usual-primary finiteness at that prime. Its frequency across inert primes remains open.

Let $p>5$ be a sufficiently large inert prime for $K=\mathbf Q(\sqrt{-3})$, $\Phi=K_p$, $d=p+1$, $A=E_{-72}$, $B=E_{-8}$ and $E=E_{-648}$. The letter $\Phi$ in this note denotes the local field. Use the two actual old toric projectors, maps to $A$, common CM embedding, and the generator $\gamma$ of the anticyclotomic group of [the rank-one global point comparison](R1290-odd-layer-heegner-derivatives-on-one-fixed-rank-one-curve.md). Write $K_1$ for its first global layer and $L/\Phi$ for the completion of degree $p$. The integral first-layer comparison is
$$
 y_{B,1}=F_p(\gamma)y_{E,1},\qquad F_p(1)=0,
 \quad F_p\in\mathcal O_\Phi[X]/(X^p-1).
 \tag{1}
$$
The exact $F_p(1)=0$ follows from the zero trace of the numerator and the nonzero trace of the reference. Nonvanishing of $F'_p(1)$ modulo $p$ suffices for a nonzero first derivative of the integral infinite-level quotient, and thus for finiteness of the entire usual primary group of $E$. No local primitivity of the fixed rank-one reference point is assumed below.

We describe two Taylor coefficients of the *actual pullback modular differential*. In particular the native numerator coefficient
$$
 [u^{2p+1}]\; \mathcal P_B^*\omega_A/du\ \not\equiv 0\pmod p
 \tag{2}
$$
is sufficient for this first-layer test. The parameter, the possibly several old branches included in $\mathcal P_B$, and its invariant differential are specified below. The earlier coefficient $[u^p]\mathcal P_B^*\omega_A/du$ vanishes modulo $p$ at all these primes. The variable $u$ lies on the source modular deformation space.

## The source torus and the conductor-$p^2$ chart

Work after finite unramified extension of the coefficient field as needed for the tame markings. Take a full fine level prime to $p$ containing the old levels in the two constructions. The finite number of old translates expressing each algebraic test vector can be treated individually, then combined with the original coefficients. Their denominators are fixed and prime to the sufficiently large $p$ under consideration. The twist maps to $A$, the old cubic projection through $K(\sqrt[3]3)$ and the physical $\mathcal O_{K_p}$ embedding are kept. In particular all finite coefficient extensions are unramified at these $p$. A coefficient in the localized CM order acts on the formal group of $A$ by its true endomorphism, and this action extends continuously to the $\mathcal O_{K_p}$ coefficient on the physical component. Its logarithm scales by the specified embedding.

At the central CM point choose the original $p$-adic Tate lattice $\mathcal O_\Phi$. A cyclic level-$s$ quotient uses a line of order $p^s$, with enlarged lattice homothetic to $\mathbf Z_p p^{-s}+\mathcal O_\Phi$. Its endomorphism order in $\mathcal O_\Phi$ is $\mathbf Z_p+p^s\mathcal O_\Phi$. The quotient isogeny in characteristic $p$ is relative Frobenius of degree $p^s$ after identifying its marked special target; the supersingular curve has a unique connected subgroup of this order in the kernel of a successive radicial isogeny. At $s=2$ the embedding of $\mathcal O_\Phi$ on the framed special target has the original orientation. The quasi-canonical field over the maximal unramified base is totally ramified of degree $p(p+1)$; its Galois group on the lines is the quotient of $\mathcal O_\Phi^\times$ by $(\mathbf Z_p+p^2\mathcal O_\Phi)^\times$. Its tame subgroup $\Delta$ has order $d$, and its wild quotient has order $p$. In the rank-one construction the points traced to the first anticyclotomic layer are precisely these conductor-$p^2$ targets with their original tame source level transported by the quotient. Using fine level first and tracing back includes any fixed finite CM unit stabilizer in the old normalization. One can equally enumerate the $p+1$ lines after fixing the wild label as in (1). Any fixed duplicate coming from old level occurs throughout the original algebraic projector.

For the formal parameter on the universal height-two deformation, the level-two target is a uniformizer of the full quasi-canonical extension. In the convention $v_p(p)=1$ this says $v_p(u_C)=1/(pd)$. This follows from the quasi-canonical valuation formula and the fact that the modulus is a uniformizer, Wewers, *Canonical and quasi-canonical liftings*, Proposition 4.6 and Corollary 4.7 (Astérisque 312, pp. 82–83). The relative Frobenius framing and the parity of the CM embedding can also be read in Kudla–Rapoport, *Special cycles on unitary Shimura varieties I*, §6, Lemma 6.4. These results concern a cyclic quotient, not the degree-$p^2$ multiplication isogeny with kernel all $E[p]$.

The finite tame torus acts by changing the framing of the special $p$-divisible group. It fixes the canonical CM lift, and its character on the tangent to its deformation is the ratio of the two embeddings of $\mathcal O_\Phi^\times$ (or the inverse if the marking is reversed). Indeed the tangent is the homomorphism from the Hodge line to its one-dimensional quotient in the Dieudonné module. The two eigencharacters there are the two residue embeddings. The ratio has kernel $\mathbf F_p^\times$ on $\mathbf F_{p^2}^\times$, so its character $\vartheta$ on $\Delta$ is faithful. Starting with an integral parameter centered at the canonical lift, average its translates against $\vartheta^{-1}$ and divide by $d$. This is again an integral parameter, since its linear coefficient is a unit, and it gives **exactly** $u\mapsto\vartheta(t)u$. Linearization here is on the source. It asserts no action by these characters on the output elliptic curve $A$. The fixed formal subring is $\mathcal O[[X]]$, $X=u^d$. The values $u_C$ for the tame line orbit have the same $X_C$, which is a uniformizer over the unramified base in the first anticyclotomic field, $v_p(X_C)=1/p$.

We detail how to use this coordinate for the actual old points. In the adelic CM description vary the local line by multiplication by $t\in\mathcal O_\Phi^\times$, keeping the old components fixed. The $p$-divisible quotient of the new target is the quotient by $tC$; the map induced by $[t]$ between the two $p$-divisible quotients has the corresponding change of special framing, conjugated by relative Frobenius squared at $s=2$. Thus the two targets have the parameters just computed by the action on the framed universal deformation. No elliptic endomorphism lifting $[t]$ on a generic fiber is being assumed. The old level of each target is the transported old marking. All components of that marking are prime to $p$, and all the special targets of the tame orbit have the same marked reduction obtained by relative Frobenius squared. These prime-to-$p$ sections lift uniquely on each completed deformation. Equivalently one may approximate $t$ at $p$ by CM elements congruent to $1$ on the entire old level, using the Chinese remainder theorem in the CM order (its conductor is prime to $p$). On any fixed $p^k$-line the action agrees eventually, fixes the old labels and gives the same framed $p$-divisible quotient. The Serre–Tate identification of the completed fine modular curve with this deformation disk now identifies the old-eigenform germs at the *fixed* old branch and the true orbit of their arguments. If an old torus translate changes the lattice away from $p$, identify its $p$-divisible group using the corresponding prime-to-$p$ isogeny, with its inverse on the $p$-divisible group. This identifies the universal charts and the selected local line. In this way one uses the same starting chart for every term of the finite old projector and both maps; one does not set independently chosen parameters equal.

## Performing the tame trace before the formal logarithm

Let $w_i(u)$ be the sum in the formal group of $A$ of the differences between the values of the actual parametrizations at $u$ and at the CM center, after the prescribed old weighted projections and the maps to $A$. These are integral germs with zero constant term: the fixed curves and morphisms spread out over the good primes, and each fixed prime-to-$p$ isogeny used for transport is an isomorphism on formal deformations. Write
$$
 \log_A w_i(u)=\sum_{n\ge1}a_{i,n}u^n,\qquad
 \mathcal P_i^*\omega_A=d\log_A w_i(u).
$$
The second notation is the actual weighted sum of differential pullbacks, in the common chart. Fixed cusp corrections or translation constants have zero differential. Downstairs set
$$
 W_i(X)=\sum_{\zeta\in\mu_d}^{\widehat A} w_i(\zeta u).
$$
By the integral formal group law and the preceding exact source action this is in $\widehat A(X\mathcal O[[X]])$. Its characteristic-zero logarithm has coefficients $c_{i,j}=d a_{i,jd}$. Subtract from the actual point $y_{i,1}$ its unique lifted prime-to-$p$ torsion residue, and call its formal logarithm $z_i$. The supersingular special fiber has no geometric $p$-torsion, so this subtraction is defined coefficient-linearly. The residual constants from the underlying CM centers have logarithms in $p\mathcal O$: the center and its prime-to-$p$ torsion lift both lie over an unramified field before taking differences, and the formal logarithm is integral on $p\mathcal O$. Consequently $z_i$ differs from $\log_A W_i(X_C)$ by a quantity in $p\mathcal O$. This assertion retains a possible nonzero center for the reference.

Normalize $v_L(p)=p$, also on finite unramified extensions of $L$. For every $j$, $v_p(c_{i,j})\ge-v_p(j)$ because the pullback invariant differential is integral. In addition $c_{i,p}$ is integral. For example the special fiber of $A$ is supersingular, hence its invariant differential has Cartier zero. Cartier commutes with pullback to the formal parameter disk; equivalently in a parameter on $A$ the reduction of this differential is an exact formal differential, and remains exact after integral substitution of $W_i$. Its coefficient at $X^{p-1}$ reduces to zero; division by $p$ proves the claim. For $j\ge3$, $j\ne p$, and $p>5$, $j-pv_p(j)\ge3$: for an index divisible by $p$ exactly once and exceeding $p$ use $j\ge2p$, and for $v_p(j)=a\ge2$ use $p^a-pa\ge3$. The lower bound tends to infinity with $j$. This proves the convergent congruence
$$
 z_i\equiv d a_{i,d}X_C+d a_{i,2d}X_C^2
       \pmod{\mathfrak m_L^3}.
 \tag{3}
$$
Here the congruence may be read after the unramified coefficient extension. In particular it has no ambiguous denominator from taking the logarithm separately on the original, more ramified, untraced shell. The coefficients $a_{i,d},a_{i,2d}$ themselves are integral because $d,2d$ are prime to $p$.

## The full augmentation and the surviving coefficient

The local logarithms belong to $\mathfrak m_L$ (and its scalar extensions). Indeed for an integral point in this degree-$p$ extension the same elementary logarithm coefficient estimates show that the logarithm of its formal part lies in $\mathfrak m_L$: the only possibly exceptional index $p$ was just addressed for the supersingular target. The inertia generator $\gamma$ fixes the unramified coefficients, is wild and acts trivially on each graded piece $\mathfrak m_L^j/\mathfrak m_L^{j+1}$. This is the elementary inclusion $(\gamma-1)\mathfrak m_L^j\subset \mathfrak m_L^{j+1}$, from $\gamma X_C\equiv X_C\bmod\mathfrak m_L^2$ and the unramified residue coefficients.

Taking the equivariant logarithm of the genuine equation (1) gives $z_B=F_p(\gamma)z_E$. The polynomial representative may be taken to have zero constant at $X=1$, so $z_B\in\mathfrak m_L^2$. Equation (3) then forces $a_{B,d}\equiv0\bmod p$. If $F'_p(1)=0\bmod p$, the defining equation in the group ring gives $F_p(\gamma)\in((\gamma-1)^2,p(\gamma-1))$. Therefore $z_B\in\mathfrak m_L^3$, and (3) now forces $a_{B,2d}\equiv0\bmod p$. Conversely a unit $a_{B,2d}$ gives $v_L(z_B)=2$ and $F'_p(1)\ne0\bmod p$, with no assumption on the depth of the reference. Since $2d$ is a $p$-unit this is precisely (2). A different faithful linearized parameter with the same eigencharacter changes $u$ to a unit times $u$ plus terms of degree $1\bmod d$; in degree $2d$ the extra contribution is proportional to the already zero $a_{B,d}\bmod p$. Thus the nonzero test is intrinsic to the specified marked data. It is sufficient; a nonzero first derivative need not give valuation two if the local reference lies deeper.

Target Cartier zero was used for the logarithmic coefficient indexed $p$. It kills differential indices $jp-1$, and it does not directly kill or determine the coefficient indexed $2p+1$. The two low powers of $X$ in (3) correspond to the original variable degrees $p+1$ and $2p+2$, which vary with the study prime. Nonvanishing of (2) on infinitely many inert primes remains to be established.

[Wewers, Proposition 4.6 and Corollary 4.7](https://smf.emath.fr/system/files/filepdf/AST_2007__312__R1_67-86.pdf). [Kudla–Rapoport, §6](https://www.math.uni-bonn.de/people/rapoport/myalggeom/preprints/special_cycles_on_unitary.pdf). [BKO, local points and CM sign construction](https://doi.org/10.1017/S147474802300021X).

## The exact leading factor and its reference depth

Let $\nu$ be the residue of $(\gamma X_C-X_C)/X_C^2$. It is a unit: the cyclic degree-$p$ first anticyclotomic extension has conductor exponent two by its local ring-class description. It therefore has upper and lower ramification break one. In particular every generator has $v_L(\gamma X_C-X_C)=2$ for this uniformizer. Write $F_p(\gamma)=(\gamma-1)f+(\gamma-1)^2G$ with $f$ lifting $F'_p(1)\bmod p$. The possible change of $f$ by $p$ has no effect here. Applying this identity to (3), using the one-step filtration shift, gives
$$
 a_{B,2d}\equiv \nu F'_p(1)a_{E,d}\pmod p
$$
in the common unramified residue field. This holds with no assertion that $a_{E,d}$ is a unit.

For an explicit reference, the different exponent of $L/\Phi$ is $2p-2$. The trace-ideal formula gives $\mathrm{Tr}\,\mathfrak m_L=p\mathcal O_\Phi$ and $\mathrm{Tr}\,\mathfrak m_L^2=p^2\mathcal O_\Phi$, also after unramified extension. Consequently $\mathrm{Tr}(X_C)/p$ is a unit: $\mathfrak m_L/\mathfrak m_L^2$ is one-dimensional over the residue field and its onto trace to $p\mathcal O_\Phi/p^2$ takes any generator to a nonzero class. The actual $\mathrm{Tr}\,y_{E,1}=-(p+1)\alpha P_0$ in the reference normalization gives
$$
 d\,a_{E,d}\,\frac{\mathrm{Tr}(X_C)}p
 \equiv -(p+1)\alpha\,\frac{\log_A P_0}{p}\pmod p .
$$
This follows by applying the equivariant formal logarithm to the original trace and then reducing (3) modulo $\mathfrak m_L^2$ before taking trace. A supersingular point over the unramified base is understood via the unique prime-to-$p$ subtraction as above. Thus when $\log_A(P_0)/p$ is a unit (the fixed $\alpha$ is a unit outside finitely many primes), (2) detects the first derivative precisely modulo $p$.

There is also a depth-independent reference formula at this first layer. The quantity $Z=(\gamma-1)z_E$ is nonzero: every primitive character component of the actual reference point is nonzero by the global rank-one lattice theorem, and its logarithm is nonzero by the elliptic analytic subgroup theorem for the algebraic point eigenspaces used there. Write $z_B=fZ+(\gamma-1)GZ$. The integral group-ring operator $G$ preserves every valuation ideal, while $\gamma-1$ raises that ideal by at least one. Hence
$$
 F'_p(1)\equiv z_B/Z\bmod\mathfrak m_L .
$$
The quotient is integral even if the local reference is unusually deep. This formula uses the complete first-layer values if (2) vanishes.
