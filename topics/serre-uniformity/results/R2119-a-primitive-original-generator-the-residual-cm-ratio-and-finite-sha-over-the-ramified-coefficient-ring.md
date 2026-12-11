# A primitive original generator, its exact residual CM ratio and finite Sha over the ramified coefficient ring

Let $p>67$, and let $F$ be a cubic field of signature $(1,1)$ with $S_3$ closure $L$ unramified at $p$. Suppose $F$ has one place above two. Use $Y,J,D,t$ of [the two-detection theorem](R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md) and the unique binary orbit $f$, completed ring $R$, uniformizer $\pi$ and idempotent $e_{\mathfrak m}$ of [the two lattices theorem](R2119-the-two-integral-lattices-the-ramification-criterion-and-one-binary-factor-for-all-detections.md). Put
$$
              e^0=1-\tfrac13\operatorname{res}\operatorname{cor},
       \qquad \mathcal M=e^0 e_{\mathfrak m}(J(F)\otimes\mathbf Z_p).
$$
Choose an ordinary fundamental unit $\varepsilon_F>1$ in the real embedding. Suppose an actual trace-zero class $b\in J(F)$ has
$$
                     \langle b,D\rangle=[\varepsilon_F^{\,a}],
                         \qquad a\not\equiv0\bmod p .                 \tag{1}
$$
For the integral original binary class $2P_0-P_1-P_2$ this is supplied for sufficiently large $p$ by [the absolute exponent theorem](R2119-an-absolute-exponent-bound-for-the-original-binary-unit.md), with $a=3m$ when $t(P_0)$ is $\varepsilon_F^m$ up to sign.

**Theorem.** There is no auxiliary non-Wieferich hypothesis. If any integral standard CM divisor has nontorsion projection on this orbit, then $\mathcal M$ is free of rank one over $R$ with generator $b_* =e_{\mathfrak m}b$. In that case there is an injection
$$
             \operatorname{Hom}(\operatorname{Cl}(F),\mathbf F_p)
                     \hookrightarrow
                     (e^0 e_{\mathfrak m}\Sha(J/F)[p])[\pi]           \tag{2}
$$
into a finite standard Tate–Shafarevich component. For every integral standard CM divisor $z$ with $t(z)=\pm\varepsilon_F^{\,a_z}$ one has
$$
         e_{\mathfrak m}z=\alpha_z b_*,
               \quad \alpha_z\in R,\qquad
               \alpha_z\bmod\pi=a_z/a\pmod p .                      \tag{3}
$$
If $p\nmid h_F$, the CM hypothesis holds and the explicit divisor of [the cubic unit construction](R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md) is itself a generator, with
$$
              \alpha_{\rm CM}\equiv
                     \frac{\pm12 e_{\rm lift}w_c h_F}{a}\pmod\pi .
$$
Here $e_{\rm lift}$ is the prime-to-$p$ multiplicity of the chosen CM lift, unrelated to the coefficient ramification index. If $p\mid h_F$, all the integral standard CM divisors lie in $\pi\mathcal M$ after applying $e_{\mathfrak m}$, even without a nonzero CM hypothesis.

## 1. The actual rank and the generator

By §1 of [the class-group subspace theorem](R2119-an-actual-ordinary-class-group-subspace-of-finite-sha-from-a-nonzero-cm-projection.md), a nonzero CM projection gives standard multiplicity one over $K_f$ and finite standard Tate–Shafarevich component. That step there is independent of the congruence condition on two. The localized standard Mordell–Weil module has no torsion by §5 of the two-detection theorem. It follows that $\mathcal M$ is free over the DVR $R$ with rank the standard multiplicity. Indeed in characteristic zero the one coefficient place gives the completion of $K_f$, the two-line stabilizer has a one-dimensional invariant in the standard representation, and the Jacobian multiplicity is one. There is no $R$-torsion since any nonzero ideal contains a power of $p$.

The functional given by the $D$-pairing factors through $\mathcal M/\pi\mathcal M$ by §3 of the two lattices theorem. Since $\varepsilon_F$ is nonzero modulo $p$-th powers and (1) holds, $b_*$ generates in rank one. Formula (3) is just evaluation of the equality in this free lattice. The explicit unit formula gives the claimed generator when $p\nmid h_F$. If $p\mid h_F$, [the all-CM evaluation theorem](R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class.md) gives $a_z\equiv0\bmod p$ for every such $z$. Apply (3) when there is a nonzero CM projection. Otherwise every localized CM class is zero by torsion freeness. In particular the argument measures divisibility by $\pi$, without identifying this ideal with $(p)$.

## 2. Realizing the residual Kummer map by an isogeny

Let $\mathbf T$ be the integral self-adjoint good-Hecke algebra including $w_2$ on $J$. Choose $P\in\mathbf T$ approximating a uniformizer at $\mathfrak m$ modulo $\mathfrak m^2$ and a unit at every other place of $\mathbf T\otimes\mathbf Z_p$. This is possible by density in the product of the completed factors. It acts invertibly on the rational Tate module so is an isogeny. Its kernel has $p$-primary part
$$
                 J[P][p^\infty]\simeq G=T/\pi T,\qquad
                       T=e_{\mathfrak m}T_pJ ,
$$
using $T/PT\to (T[1/p]/T)[P]$ by division by $P$. The line of $D$ in this kernel is the constant submodule of the exact sequence $0\to\mathbf F_p\to G\to\mu_p\to0$ of the two lattices theorem. The quotient map on the abstract residual module is the functional induced by pairing against $D$ on $T/pT$.

To check the Kummer identification, $p/P$ belongs to $\mathbf T\otimes\mathbf Z_p$ by the valuation at $\mathfrak m$ and the unit condition elsewhere. Thus $Q=d p/P\in\mathbf T$ for some integer $d$ prime to $p$, since the element is rational and integral in the $p$-completion of this lattice. On $J[p]$ the map $Q$ has image in $J[P]$. It kills the other summands and is $d$ times the natural reduction $T/pT\to T/PT$ in the descriptions by division. For a $p$-division point of $b$, its $Q$-image is a $P$-division point of $d b$, since $PQ=[dp]$. Thus projecting the $P$-Kummer class of $b$ to $H^1(F,\mu_p)$ gives the nonzero (1), up to the common choice of endpoint and pairing convention. This argument uses the quotient map from $T/pT$, which is essential when $v_\pi(p)>1$.

## 3. The class-group injection

Use the isogeny with kernel $\langle D\rangle$ on the rational abelian subvariety supporting $\mathfrak m$ as in §3 of the class-group subspace theorem. The isogeny has Selmer group
$$
                  \operatorname{Hom}(\operatorname{Cl}(F),\mathbf F_p)
$$
by the exact local calculation. The sole dyadic class is killed by an exponent dividing three. The inclusion into $J$ followed by $P$ kills $D$, so factors through that isogeny. The Kummer diagrams therefore put this Selmer group inside the $P$-Selmer group on $G$. The map is injective on global $H^1$ because $\mu_p(F)=1$. The classes are trace zero by unramified corestriction to $\mathbf Q$, and they map to zero in $H^1(F,\mu_p)$.

The trace-zero localized $P$-Kummer image is $\mathcal M/P\mathcal M$, generated by $b_*$ when the CM hypothesis holds. Its image in $H^1(F,\mu_p)$ is nonzero by §2, hence it intersects the class-group subgroup trivially. The exact isogeny Selmer sequence gives (2), since $P$ generates the maximal ideal on this summand. Finiteness of the indicated standard component passes from $A_f$ over $L$ by restriction, isogeny and finite descent as in §4 of the class-group subspace theorem. This proves the injection on the actual Jacobian and completes the proof.
