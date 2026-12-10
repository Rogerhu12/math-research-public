# At most three integral invariants below 1728 per original cubic two-division field

Status: **Proved**.

Let $E/\mathbf Q$ be non-CM and let $p>37$ be an attained nonsplit-normalizer exceptional prime on the specified cubic branch

$$
 p\equiv5\bmod12,\qquad
 [J]_3=[2p^j]_3,\quad j=2\ (p\equiv2\bmod9),\quad j=1\ (p\equiv5\bmod9),
 \qquad J=j(E)\in\mathbf Z,\quad J<1728 .

$$
Use the actual rotation field $K=\mathbf Q(\sqrt{-d})$, with $d>0$ squarefree. No restriction on the prime factors of $d$ is required. For $d\ne3$ set $F=\mathbf Q(\sqrt{3d})$. For each pair $(p,d)$ one can effectively enumerate at most $6|\operatorname{Cl}(F)[3]|$ cubic fields up to conjugacy and at most $18|\operatorname{Cl}(F)[3]|$ integer invariants containing every original possibility. For $d=3$ the direct list has at most two cubic fields and six candidate invariants. Each fixed cubic field has at most **three** original invariants on the whole stated branch, even if the exceptional coefficient prime is not supplied. Different quadratic twists of the same invariant are counted once.

## 1. The real mirror field and the dyadic choices

The [complete dyadic table](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) gives $b=v_2J=4$ or $b\ge13$, and requires 2 inert in $K$, since $b\equiv1\bmod3$. Thus $d\equiv3\bmod8$. The [original sign law](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) makes $K$ the quadratic sign field of $E[2]$: here the denominator is one and $J<1728$. In particular $J-1728$ has squareclass $-d$. The positive rational number $D=(1728-J)/27$ has squareclass $3d$. For $d\ne3$ the real quadratic field $F=\mathbf Q(\sqrt D)$ splits at 2 because $3d\equiv1\bmod8$. The prime $p$ splits since $D\equiv64\bmod p$ is a nonzero square. The actual cube class and potential good reduction give $v_pJ>0$, $v_pJ\equiv j\bmod3$. The [actual cubic contact bound](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md) gives $v_pJ\ge3+j$. In particular $J=16p^j n^3$ for a nonzero integer $n$ divisible by $p$, which implies $J<0$ in this integral range.

In fact $b\ge13$ on every original input here. If $b=4$, the actual projective inertia at 2 has order three by R2102. Remove its possible central quadratic twist to use cyclic linear inertia of order three. The unique $b=4$ row of Freitas–Kraus, Proposition 6, Table 5, then gives $v_2\Delta_{\min}=8$ and $\Delta_{\min}/2^8\equiv-1\bmod4$. Its quadratic sign field is ramified, whereas the actual sign field $K$ is unramified at two. Quadratic twisting preserves the discriminant squareclass. This is the existing exclusion in [R2079, the precise dyadic row](R2079-the-full-two-division-conductor-window-with-original-rotation-cancellation.md); it is not counted as a new exclusion here.

Set $\alpha=8+\sqrt D,\bar\alpha=8-\sqrt D$, with sum 16 and norm $J/27$, and set $\eta=[\alpha/\bar\alpha]\in F^\times/F^{\times3}$. Fix one of the two primes over $p$ and label the square root so that $\alpha$ vanishes at that prime. At the ordered pair over $p$, the valuation residues of $\eta$ are $(j,-j)$ modulo three. Away from $2,p$ the residues are all zero: this follows from the [actual mirror ideal factorization](R2119-the-actual-coefficient-prime-in-the-ordinary-class-group-of-the-mirror-field.md), including at 3. At the two primes over 2 the valuations of $\alpha$ are $4,b-4$ in some order, by the sum and norm. The corresponding possible residue vectors for $\eta$, in an independently fixed dyadic ordering, are therefore

$$
          (1,-1),\qquad (-1,1).

$$
Indeed $b\equiv1\bmod3$, and $b-8\not\equiv0\bmod3$. Replacing the square root by its conjugate to fix the $p$-orientation leaves both possible dyadic orderings on the list.

For each of these two valuation vectors enumerate the elements of $F^\times/F^{\times3}$ realizing the specified residues at all finite primes. If the fiber is nonempty, it is a coset of the virtual units, with exact sequence

$$
  1\longrightarrow\mathcal O_F^\times/\mathcal O_F^{\times3}
   \longrightarrow \{\gamma:(\gamma)\text{ is an ideal cube}\}/F^{\times3}
   \longrightarrow\operatorname{Cl}(F)[3]\longrightarrow1 .

$$
The last map takes the class of the cube root ideal. Every three-torsion ideal class gives a lift by principalizing its cube. The unit group has rank one and its torsion $\{\pm1\}$ is cubic, so each fiber has exactly $3|\operatorname{Cl}(F)[3]|$ elements when nonempty. This is the **ordinary** class group. An input with no fiber is excluded. For any representative $\gamma$ of a listed class the rational norm $N\gamma$ has every valuation a multiple of three and therefore is a rational cube, with either sign allowed. Hence $[\bar\gamma]=[\gamma]^{-1}$, and

$$
                      \kappa=(\gamma/\bar\gamma)^2

$$
represents the same class as $\gamma$, with norm exactly one. In particular this normalization works when a real fundamental unit has norm $-1$.

## 2. Recovering the actual cubic field before the invariant is known

Let $M=\mathbf Q(\zeta_3)$, $L=\mathbf Q(E[2])$. For a listed $\kappa$ form the splitting field $L_\kappa$ of

$$
                 X^3-3X-(\kappa+\kappa^{-1}).                       \tag{1}

$$
Its coefficients are rational. Choose $y^3=\kappa$. The three roots are $\zeta_3^iy+(\zeta_3^iy)^{-1}$. A rational root would put its corresponding $\zeta_3^iy$ in an extension of $\mathbf Q$ of degree at most two, contradicting its degree three over $FM$ from the noncube valuation at $p$ (the extension $FM/F$ has degree two). Equation (1) has discriminant $-27(\kappa-\kappa^{-1})^2$. Since $\kappa-\kappa^{-1}$ is a nonzero anti-invariant of $F/\mathbf Q$, its square has squareclass $3d$. Thus $L_\kappa$ has group $S_3$, its quadratic subfield is $K$, and its conjugate cubic fields have signature $(1,1)$.

For the actual class, Cardano's formulas on a short model $Y^2=X^3+A X+B$ give $LM=FM(\sqrt[3]{\kappa})$. More explicitly put $\Delta=-16(4A^3+27B^2)$, $w^2=-3\Delta$. Then $c_6/(3w)=\sqrt D$ up to sign and the two Cardano radicands are $w\alpha/576,-w\bar\alpha/576$. Their product is $(-A/3)^3$, and their ratio is $-\alpha/\bar\alpha$, so adjoining one cube root to $FM$ is equivalent to adjoining a cube root of the selected Kummer class. Conversely the discrete Fourier sums of the three roots of $X^3+AX+B$, divided by three, recover the two cube roots after adjoining $\zeta_3$. Also $L$ contains $K$ and $KM=FM$. Thus the degree-twelve field $LM$ contains $L_\kappa$. Its group is $S_3\times C_2$: $M\ne K$ for $d\ne3$, so $L\cap M=\mathbf Q$. This group has a unique normal subgroup of order two, its center. Consequently its two normal degree-six fields $L,L_\kappa$ coincide. The same uniqueness makes the field independent of the representative of the selected class. Choose one cubic subfield $T$ of each $L_\kappa$; its conjugates account for the same three original two-torsion marks.

If $d=3$, $\sqrt D$ is rational. Use instead the rational ratio $(8+\sqrt D)/(8-\sqrt D)$ and orient the sign so that its valuation at $p$ is $j\bmod3$. The same sum and product calculation gives no other nonzero valuation residues except an allowed residue $i=1,2$ at 2. Its rational cube class is $2^ip^j$, as both rational signs are cubes. The discriminant field is $M$ itself, and the same Cardano calculation gives $L=M(\sqrt[3]{2^ip^j})$. The two displayed choices of the pure cubic field are sufficient. This elementary enumeration includes the special rotation field $K=M$ only to specify the full construction.

## 3. The exact ideal and the negative-discriminant equation

Use the [original two-division marks](R2119-the-marked-pole-ideal-in-the-cubic-two-division-field-and-a-quadratic-discriminant-bound.md). Fix the mark $w\in T$ satisfying $(w-1)^3=(J/256)w$, and put $u=4(w-1)/n$. Then

$$
                  u^3-p^j n u-4p^j=0,\qquad N_Tu=4p^j.              \tag{2}

$$
At $p$ the Newton polygon has single slope $-j/3$. Therefore $u$ generates $T$, its sole prime $\mathfrak P$ above $p$ is totally ramified and $v_{\mathfrak P}u=j$. At 2, the proved condition $b\ge13$ gives $v_2n\ge3$. The Newton polygon has the single slope $-2/3$, so 2 is totally ramified, with unique prime $\mathfrak l$ and $v_{\mathfrak l}u=2$.

Discard any candidate field without the required prime decompositions. For an actual curve (2) gives the **ordinary** principal ideal

$$
                      (u)=I=\mathfrak l^2\mathfrak P^j.              \tag{3}

$$
A candidate with nonprincipal $I$ is excluded. Both primes in (3) are intrinsic to the candidate field, so a given field requires only one ideal and one equation.

The lattice $I^0=I\cap\ker\operatorname{Tr}_{T/\mathbf Q}$ has rank two: $I$ spans the degree-three field over $\mathbf Q$, and the trace is nonzero there. Choose a basis $v,z$. Define

$$
                  H(X,Y)=N_T(Xv+Yz)/(4p^j).

$$
This has integral coefficients by taking the determinant of multiplication $\mathcal O_T\to I$ in integral bases, with consistent orientation and $[\mathcal O_T:I]=4p^j$. The form is irreducible because its only rational affine zero is $(0,0)$; a reducible binary cubic has a rational projective zero. Its three geometric linear factors correspond to the three embeddings of $T$. They are distinct by separability and irreducibility, so complex conjugation interchanges one pair and fixes the third. Thus $\operatorname{disc}(H)<0$.

Moreover $p\mid\operatorname{disc}(H)$. In $T_{\mathfrak P}$ choose a uniformizer $\varpi$. The two elements $v/\varpi^j,z/\varpi^j$ are integral; $N(\varpi)^j/(4p^j)$ is a $p$-adic unit. The norm of $Xv/\varpi^j+Yz/\varpi^j$ reduces modulo $p$ to the cube of its residue linear form. Indeed the three-step filtration of $\mathcal O_{T_{\mathfrak P}}/p$ by $\varpi$ has three one-dimensional residue-field quotients, on each of which multiplication acts through the same residue. This polynomial determinant proof gives the assertion even if that residue form vanishes. Hence the reduction of $H$ has zero discriminant.

The negative-discriminant theorem of Delone and Nagell, as stated in Bennett, *On the representation of unity by binary cubic forms*, Trans. Amer. Math. Soc. 353 (2001), Theorem 1.3 on p. 1509, bounds the number of integer solutions of $H=1$ by five and confines the cases of four or five solutions to discriminants $-23,-31,-44$. None is divisible by $p>37$. Hence there are at most three solutions. Each solution yields only the candidate

$$
          n=\operatorname{Tr}\big((Xv+Yz)^2\big)/(2p^j),\qquad
          J=16p^j n^3 .

$$
The original solution belongs to this list by (2)–(3). Thue equations are effectively solvable; the original contact, integrality and representation conditions can be applied to the resulting values. [Bennett, Theorems 1.2 and 1.3](https://personal.math.ubc.ca/~bennett/B-Cubic.pdf).

Finally, $p$ can be read from the actual $T$. A totally ramified prime $q\ge5$ forces the inertia permutation of $E[2]$ to contain a three-cycle. At a potentially multiplicative prime it has order at most two by Tate uniformization and invariance of two-torsion under quadratic twisting. At a potentially good prime the presence of a three-cycle implies $3\mid12/\gcd(12,v_q\Delta_{\min})$, whence $3\nmid v_q\Delta_{\min}$. Good reduction after extension admits an automorphism of order three, so the special invariant is zero. Thus $v_qJ>0$ and $v_qJ=3v_qc_4-v_q\Delta_{\min}\not\equiv0\bmod3$. The prescribed cube class leaves only $q=p$ among primes at least five, and (2) makes it totally ramified. This proves the asserted absolute per-field count and the per-pair counts of §1. They leave $p,d$ and the actual cubic field free to vary.
