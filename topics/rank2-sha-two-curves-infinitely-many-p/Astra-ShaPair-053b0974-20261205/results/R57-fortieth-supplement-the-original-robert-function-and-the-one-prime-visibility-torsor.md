# The original Robert function and the two Weil characters of the one-prime visibility torsor

Let $d=137$ or $219$, $E:y^2=x^3-x$, $k=\mathbf Q(\sqrt{-d})$, and let $m=p^a$ with $p$ odd and outside the fixed old bad set. Use the actual one-prime Shimura Jacobian $J=J_t$, the polarized Galois-equivariant surjection $Q=Q_t:J[m]\to E[m]$ and the degree-zero, unweighted conductor-one CM divisor $D=D_1$ of the thirty-fifth supplement, with its old dyadic test. Fixed prime-to-$p$ denominators may be cleared throughout. In particular $Q_*\kappa_m([D])=z_t^d$ after restriction to $k$, under the stated quadratic twist convention. The construction below keeps this marked divisor and the actual quotient. It is valid for an old Robert function on any of the geometrically isomorphic Gaussian models, after fixing the model and transporting its old divisor and differential over a field of definition. A Galois change of model transports the function and its torsion labels together.

**An additive resolvent on the Gaussian curve.** Work in characteristic zero or in good characteristic different from $p$ and the old torsion levels. Write $g=g_d$ for the nonconstant old Robert rational function; all of its pole points are prime-to-$p$ torsion. Write $e_m$ for the actual Weil pairing, multiplicatively, and fix $w\in E[m]$. Set
$
 R_w(U)=\sum_{P\in E[m](\bar F)}e_m(w,P)^{-1}\,g(U+P).
 \tag{1}
$
No division by $m$ is made in (1). It is nonzero as a rational function: the pole sets for different $P$ are disjoint because the difference of two old pole points has order prime to $p$. At any pole belonging to the $P$ summand only that summand has a principal part, with the displayed nonzero multiplier. Reindexing gives $R_w(U+T)=e_m(w,T)R_w(U)$. Galois transports (1) to the formula with $\sigma g,\sigma w$.

The divisor of $R_w$ is invariant under the free translation action of $E[m]$. Since $[m]$ is a finite étale quotient by this action, there is a unique integral divisor $D_w$ with $[m]^*D_w=\operatorname{div}R_w$. The invariant function $R_w^m$ descends to a function $F_w$ satisfying
$
 [m]^*F_w=R_w^m,\qquad \operatorname{div}F_w=m D_w .
 \tag{2}
$
The class $[D_w]$ has order exactly $n=\operatorname{ord}(w)$. Indeed $R_w^n$ descends, giving $n[D_w]=0$. If $bD_w=\operatorname{div}h$, then $R_w^b/[m]^*h$ is constant, so $e_m(w,T)^b=1$ for every $T$, whence $n\mid b$. Thus the unramified $\mu_m$-cover associated with (2) has geometric monodromy of order $n$. The constituent line is canonically specified by its translation character, including the case of nonprimitive $w$. Equations (1)–(2) assert nonvanishing as functions. Evaluation can have a zero or pole.

There is an elementary difference from multiplicative operations on the old function. On geometric torsion divisors consider the homomorphism sending $[U]$ to $[U_{(p)}]$, where $U_{(p)}$ is its $p$-primary component. Its kernel is saturated, is stable under all torsion translations, and is preserved by isogeny pushforward and pullback. For pullback, over a fixed primary lift the prime-to-$p$ kernel contributes the same multiplicity to every point of a given primary coset; this also includes the uniform inseparable multiplicity in positive characteristic. A degree-zero old tame divisor lies in this kernel. If a product of functions constructed by these operations has divisor $mD'$, then $D'$ remains in the kernel. Its Abel sum has trivial $p$-primary part, whereas $[D']$ is killed by $m$. Therefore $[D']=0$. The additive sum in (1) can produce nontrivial étale characters.

**The two factors of the visibility isogeny.** In additive notation put
$
 B=(J\times E)/\{(P,-Q(P)):P\in J[m]\},\qquad
 \pi([X,U])=[m]X,\quad \rho([X,U])=[m]U .
 \tag{3}
$
The maps are well defined. The kernel of $\pi$ is $E$ under $U\mapsto[0,U]$. For $A=[D]\in J(k)$ the finite fiber $T_A=(\pi,\rho)^{-1}(A,0)$ is an $E[m]$-torsor. If $[m]\widetilde A=A$ then $[\widetilde A,0]\in T_A$. Its displacement under $\sigma$ is exactly
$
 [\sigma\widetilde A-\widetilde A,0]=[0,Q(\sigma\widetilde A-\widetilde A)] .
 \tag{4}
$
Thus (4) gives $z_t^d$. The entire fiber $\pi^{-1}(A)$ is an $E$-torsor whose class is the image of (4) in $H^1(k,E)$. It can be trivial while the finite torsor (4) is nontrivial.

To descend an eigenfunction based on (1) through (3) one must compensate its multiplier on the other factor. The required character is
$
 \rho_w(P)=e_m(w,Q(P)) \quad(P\in J[m]).
$
Take a rational function $S_w$ on $J_{\bar F}$ satisfying $S_w(X+P)=\rho_w(P)S_w(X)$. Such functions exist by Cartier duality for $[m]$ or directly by a resolvent: on a geometrically connected component of the Jacobian take a translate $\Theta$ of its canonical theta divisor. It is geometrically irreducible, and its stabilizer is trivial because its polarization is principal. Choose a nonconstant function $H$ with poles only along $\Theta$ (a nonconstant section of $2\Theta$ divided by the square of the defining section suffices). The sum $\sum_P\rho_w(P)^{-1}H(X+P)$ has distinct polar prime divisors indexed by $P$, so it is nonzero and gives such an $S_w$. For a product of Jacobians use the product of the constructions with the component characters. Then $S_w(X)R_w(U)$ is invariant under the actual graph in (3). The argument of (2) gives $[m]^*G_w=S_w^m$ and $\operatorname{div}G_w=mD'_w$, with Cartier character $\rho_w$ and exact order $\operatorname{ord}(w)$ since $Q$ is surjective. Changing the compensator multiplies it by a pullback from $J$, modifying $G_w$ by an $m$th power. These constructions can be made after extending the field of definition. When $\rho_w$ is rational, its eigenspace in the finite function-field extension for $[m]$ descends by semilinear Galois descent; one may choose a rational nonzero eigensection. This requires no rational theta divisor. Over a finite field, a local generator at any chosen smooth point permits the section to be chosen regular and nonvanishing there and at the whole étale fiber above it.

**The second-prime marked evaluation.** Let $s$ be another good original weak prime inert in both $K=\mathbf Q(i)$ and $k$, with $s=-1\bmod m$, with sign $\nu_s=-1$. Use the arithmetic Frobenius $F_s$. The distinguished dual vector for the finite reading is $w\in E[m]$ on the $s\nu_s=+1$ line, hence rational over $\mathbf F_s$; the Cartier character on $J[m]$ is $\rho_w$. The rational twist here is by the imaginary discriminant character $\delta_d=\chi_{D(k_d)}$: the isomorphism to $E$ is over $k_d$ using $\sqrt{-d}$. Thus the finite image of $E_d$ at this same $\mathbf F_{s^2}$-level is on the $\delta_d(s)=\nu_s=-1$ Frobenius line of $E$, and its Weil-dual vector $w$ has eigenvalue $s\nu_s=+1$. Use the original old projection and the reductions of the class labels over $\mathbf F_{s^2}$; equivalently first use the fixed prime-to-$p$ extension for the old refinement and descend its normalized trace. For a compensator regular and nonzero at the indicated fiber, the equality $S_w(F_s^2\widetilde A)/S_w(\widetilde A)=\rho_w(F_s^2\widetilde A-\widetilde A)$ proves
$
 G_w(A)^{(s^2-1)/m}
    =e_m\!\left(w,Q(F_s^2\widetilde A-\widetilde A)\right).
 \tag{5}
$
This fixes the order $e_m(w,\cdot)$; the opposite ordering in a gluing formula inverts both readings. The same character can be evaluated on the actual curve by the Tate–Lichtenbaum divisor formula. Take a rational divisor $V$ representing the polarized dual class corresponding to $\rho_w$, disjoint from the degree-corrected marked divisor, and $f\in\mathbf F_s(X_t)^\times$ with $\operatorname{div}f=mV$. Over a finite field the Brauer obstruction vanishes and divisors may be moved away from finitely many points. In the corresponding Weil convention (5) is
$
 f(D)^{(s^2-1)/m}=\bigl(f(F_sD)/f(D)\bigr)^{(s+1)/m},
 \tag{6}
$
up to simultaneous inversion if the two duality conventions are interchanged. For completeness the divisor expression can be checked directly. Over the algebraic closure choose a degree-zero divisor $\widetilde D$ representing $\widetilde A$, move its support away from $V$, and choose $h$ with $\operatorname{div}h=m\widetilde D-D$. Move all divisors away from the finitely many further supports needed for evaluation. Weil reciprocity gives
$
 f(D)=\frac{f(\widetilde D)^m}{f(\operatorname{div}h)}
     =\left(\frac{f(\widetilde D)}{h(V)}\right)^m.
$
Thus $\alpha=f(\widetilde D)/h(V)$ is an $m$th root of $f(D)$. For $\sigma=F_s^2$, the divisor of $\sigma h/h$ is $m(\sigma\widetilde D-\widetilde D)$, and
$
 \frac{\sigma\alpha}{\alpha}
 =\frac{f(\sigma\widetilde D-\widetilde D)}
        {(\sigma h/h)(V)}
 =e_m^J\!\left([V],\,\sigma\widetilde A-\widetilde A\right)
 =e_m\!\left(w,Q(\sigma\widetilde A-\widetilde A)\right).
$
The middle equality fixes the Weil convention for the polarized dual class. The first quotient is $f(D)^{(s^2-1)/m}$ since $\sigma$ is the $s^2$-power Frobenius on the common finite field of definition. This proves the equality with (5) and the first expression of (6) without a nondegeneracy assumption.

Since $f$ is defined over $\mathbf F_s$, the equality $f(F_sD)=f(D)^s$ holds term by term at that same $\mathbf F_{s^2}$-level and gives the second expression in (6). This formula keeps every CM mark and every Hecke term in the degree correction. A change of $V$ alters $f(D)$ by an $m$th power, by Weil reciprocity; multiplication of $f$ by a constant has no effect. The known node/finite-Kummer equality for the original two primes identifies this reading, up to the chosen generator unit, with the true two-support genus evaluation. Neither the Gaussian resolvent alone nor a general nonzero rational function determines (5) on the selected $A$.

Finally let $U_d=F_d(O)^{-2\chi_d(2)}$ be the fixed Robert/Pell cross-ratio, with $F_{137}(O)=(1744+149\sqrt{137})^{32}$ and $F_{219}(O)=(74+5\sqrt{219})^{192}$. For each weak prime $s$ just used, $(d/s)=(-d/s)(-1/s)=1$. Hence both embeddings of the real old unit lie in $\mathbf Z_s^\times$, where raising to $m$ is an automorphism. Its angular Kummer reading is zero. Multiplication by this fixed unit also leaves the Frobenius ratio in (6) unchanged. The same conclusion holds at $t$, where the original one-prime class is strict. A general $\bar{\mathbf Q}$-morphism $X_t\to E$ is constant: its induced Jacobian map is zero because $J_t$ has totally toric reduction at $t$ and $E$ has good reduction there, which persist after finite extension. Equivalently the monodromy operator on the rational Tate module of $J_t$ has rank $\dim J_t$ and its toric and period pieces have distinct Frobenius weights from the good elliptic target. The finite quotient and visibility graph in (3) provide the necessary coupled characters without such a morphism.

Sources: the original marked Cerednik--Drinfeld Frobenius equality in R57.33, formula (4), and R57.35; the fixed Robert/Pell evaluation in [R57.38](R57-thirty-eighth-supplement-the-full-old-robert-product-and-its-two-native-pell-values.md); G. Frey and H.-G. Rück, A remark concerning $m$-divisibility and the discrete logarithm in the divisor class group of curves, Math. Comp. 62 (1994), 865–874, Proposition 2.5; the Cartier duality of the multiplication isogeny on a principally polarized abelian variety.