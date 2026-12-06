# Half-period translations of the complete original odd Robert functions

**Status.** A proved identity for the complete original source. This specializes the general old-translate calculation in [R102](R102-exact-endpoints-and-explicit-primitives-of-the-first-division-digit.md) and applies to the original [second-derivative row](R104-the-second-derivative-row-and-nonzero-original-correlations.md).

For $d=137,219$ work on $E_d:y^2=x^3-d^2x$ with the original Néron period lattice $\Omega_d^+\mathbf Z[i]$. Write $T_+=(d,0)$, $T_-=(-d,0)=iT_+$ and $T_0=(0,0)=T_++T_-$. Let $f$ denote the original smoothed, ray-kernel-normed, twelfth-power odd Robert function used in the integral second-derivative row. In particular its actual conductor generator $F=f_d$ and its positive integral smoother $v\equiv1\bmod F$ are kept.

**Old conductor and orientation.** Write $\varpi=1+i$, and $u(b)\in\mu_4$ for the representative of an odd Gaussian integer $b$ modulo $\varpi^3$. In the arithmetic CM embedding for which $\psi_1((b))$ is the primary generator,
$$
 \eta(b):=\frac b{\psi_d((b))}=u(b)\left(\frac{Nb}{d}\right),
 \qquad (b,2d)=1.                                                     \tag{1}
$$
The fraction on the right is the quadratic Jacobi symbol. For the basic character, the explicit primary generator and finite character are given in C. David, L. Devin and E. Waxman, *One-level densities in families of Grössencharakters associated to CM elliptic curves*, equations (2.5), (2.7), (2.13)–(2.15) at parameter $1$, [author text](https://www-lmpa.univ-littoral.fr/~ldevin/OLD.pdf), [published-version preprint](https://arxiv.org/html/2405.15597v3), [publisher](https://doi.org/10.1112/mtk.70067). For the present $E_d$ the quadratic twist of $E_1$ multiplies the CM character on an ideal by the quadratic character of its norm. Since $Nb\equiv1\bmod4$ for odd $b$, quadratic reciprocity reduces this to the symbol in (1) for both values of $d$. At 2 the primary character is primitive of conductor $\varpi^3$: its restriction to $-1\equiv1\bmod\varpi^2$ is nontrivial. Each prime of $\mathbf Z[i]$ over an odd divisor of $d$ is required to exponent one. At a split divisor this follows by varying just one of the two residue units, and at an inert divisor by surjectivity of the finite-field norm onto the rational residue units. Chinese remaindering separates these local tests. Thus $(F)=(\varpi^3d)$. In particular one may write $F=\varepsilon\,2(1+i)d$ with the actual unit $\varepsilon$; it controls the signs below.

The original positive ray packet consists of the normalized generator classes $H=\ker\eta$ and the negative packet consists of $-H$. This is precisely the primitive ray enumeration in the second-derivative theorem. Before smoothing, the signed multiplicity on the primitive class $b$ is consequently proportional to
$$
 1_H(b)-1_{-H}(b)=\Re\eta(b).                                         \tag{2}
$$
A simultaneous reversal of the two old packets multiplies every multiplicity by $-1$ and preserves all identities below.

**Translation law.** For $X=T_\pm$, put $\delta_X=FX/\Omega_d^+$ as a residue modulo $F$. Thus $\delta_{T_+}=F/2$ and $\delta_{T_-}=iF/2$. Translation by $X$ leaves the residue modulo $d$ fixed and permutes the dyadic units. If $\delta_X\equiv1+i\bmod\varpi^3$, direct evaluation on $1,i,-1,-i$ gives $u\mapsto-i/u$; if $\delta_X\equiv i(1+i)\bmod\varpi^3$, the rule is $u\mapsto i/u$. These are the two possible cases, since the signs of the increments coincide modulo $\varpi^3$. Define $s_X=-1$ in the first case and $s_X=1$ in the second. Then $s_{T_-}=-s_{T_+}$, and (1) gives
$$
 \eta(b+\delta_X)=s_X i\overline{\eta(b)},\qquad
 \Re\eta(b+\delta_X)=-s_X\Re\eta(ib).                                  \tag{3}
$$
The finite supports on nonprimitive classes are respected as well: the odd component is fixed, and adding a multiple of $\varpi$ preserves divisibility by $\varpi$. By composition, translation by $T_0$ negates the signed multiplicity.

For any divisor let $\tau_X$ denote translation by $X$. Since $v$ is odd, $[v]X=X$. Thus pullback by $[v]$ and $\tau_X^*$ commute, as do $[v]^*$ and $[i]^*$. Applying the original operator $v^2-[v]^*$ and the twelfth-power multiplicity to (2) and (3) gives the identities for the **complete** divisor,
$$
 \tau_X^*\operatorname{div}(f)=-s_X[i]^*\operatorname{div}(f)
 \quad(X=T_\pm),\qquad
 \tau_{T_0}^*\operatorname{div}(f)=-\operatorname{div}(f).              \tag{4}
$$
The sign choice is unchanged if the original point label is $-\Omega_d^+ b/F$, since both $X$ have order two. Consequently some constants $c_X\ne0$ give $f(P+X)=c_X f(iP)^{-s_X}$, and the invariant second derivative $b_2=D^2\log f$ satisfies
$$
 b_2(P+T_\pm)=s_{T_\pm}b_2(iP),\qquad b_2(P+T_0)=-b_2(P).             \tag{5}
$$
Likewise, if $b=D\log f$, then $b(P+T_\pm)=-s_{T_\pm}i\,b(iP)$ and hence the earlier $b^\sharp=(b(P+T_+)+b(P+T_-))/2$ is identically zero for these actual sources. No evaluation of the constants is needed for the original derivatives. In particular the sum of the two translated divisor weights $e_{Q+T_+}+e_{Q+T_-}$ is zero. Any auxiliary term defined from that sum disappears for these two original functions. Formula (4) is a one-argument identity and preserves the conductor of the old modulus. A two-variable sum over $(Q,X-Q)$ still has a correlated old label in its first coordinate.