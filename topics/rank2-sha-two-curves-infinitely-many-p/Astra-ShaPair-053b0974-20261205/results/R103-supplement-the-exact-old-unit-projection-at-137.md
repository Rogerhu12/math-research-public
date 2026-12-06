# R103 supplement: the exact old unit projection at 137

**Proved intermediate result.** This computes the exact projection required by the two-source addition test. The Haar factor below is the complete compact unit factor of the original old torus; its fixed uniformizer values remain those of R100.

Put $l=137$, $e=219$, $K=\mathbf Q(i)$ and $\rho=11+4i$. Select the Gaussian factor over $l$ in which $v(\rho)=1$ and normalize $v(l)=1$. Write $\chi$ for the quadratic character of $\mathbf F_l^\times$, extended to the units by reduction. The additive measure and the ratio character at the varying study prime retain the normalizations of R87 and R100. This calculation concerns the old local factor at $l$.

**The actual vector.** Formula (3) in §1 of [R43](R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md) gives the old split-position vector of the first unary factor, up to one nonzero constant, as
$$
 t\longmapsto 1_{l^{-1}\mathbf Z_l}(t)\,\chi(lt\bmod l),
$$
where $\chi(0)=0$. The second unary factor is spherical at $l$. In R100's dual position $X$, the old real Fourier coefficient is labelled using $D_d t$, with $D_d=4d$ in the doubled-period convention; the powers of 2 are units here. In particular the old shell for $X$ is the unit shell. The sign introduced by a fixed unit multiple of $X$ is a single constant. Switching both split polarizations gives the same description: the finite Fourier transform of the quadratic line at conductor $l$ is again that line up to its quadratic Gauss scalar, and the other lattice is self-dual for its unit additive character. Thus in the dual positions the old test is proportional to
$$
 \Phi_0(X,Y)=\chi(X)\,1_{v(X)=0}\,1_{v(Y)\ge0}.
 \tag{1}
$$

Use the determinant-one action $T_g\Phi(z)=\Phi(g^{-1}z)$. Extend it on position space to unit-determinant-norm diagonal matrices via the same formula. The character of $\Phi_0$ under $\operatorname{diag}(t_1,t_2)$ for units is $\chi(t_1)$. This physical character suffices to compute the full automorphic projector, including its original quartic character.

Indeed let $F_\lambda$ be the old $\lambda_0$-projection of the R100 lift, with $\lambda_0=\tau_{137\cdot219}^{-1}(\chi_{137}\circ N)$, and put $G=B^1$. Its restriction to $G$ is the theta function of the original finite vector. At every tested cofinal split level this follows pointwise by all-even Fourier inversion, since both slope tables are unchanged by $c\mapsto-c$. At one fixed good split place the cofinal nonbacktracking paths visit all classes at the joint stabilizer of the two functions, as in [the R100 supplement on two inert first stars](R100-supplement-two-inert-first-stars-on-the-signed-genus.md), §Full conjugate symmetry. Thus the equality holds on all $G$. For $x\in G(\mathbf A)$ and $g\in G(\mathbf Q_l)$ the full old average of $R(g)F_\lambda$ at $x$ is
$$
  \int F_\lambda(x\,tgt^{-1})\,dt .
 \tag{2}
$$
Here $t$ runs through the compact split torus modulo centre with Haar probability. The eigenvalue of $F_\lambda$ on the final right translate by $t$ cancels its inverse in the projector. The torus can equivalently be integrated over both unit positions independently, since the central subgroup acts trivially by conjugation. In (2), $tgt^{-1}\in G(\mathbf Q_l)$. The determinant-one oscillator action on position space is literal change of variable. Conjugation by the two-coordinate dilation implements this same conjugation. Therefore a genuine local Schwartz representative of (2) is the $\chi\boxtimes1$ projection of $T_g\Phi_0$. In particular this step does not require extending the oscillator action with a prescribed quartic splitting on $B^\times$. It identifies the representative of the original period and makes no injectivity assertion about restriction of arbitrary Schwartz vectors to $G$.

**The old-only rotation.** Take $\beta=\rho,\ \alpha=164+219i,\ \lambda=2\rho^4$, and
$$
 g=\operatorname{diag}(\lambda^{-1},\bar\lambda^{-1})
 \begin{pmatrix}137\alpha&137\beta\\-219\bar\beta&137\bar\alpha\end{pmatrix}
   =\begin{pmatrix}a&b\\c&d\end{pmatrix}.
$$
Here $137N\alpha+219N\beta=4\cdot137^3$. The determinant of the unnormalized matrix is $N\lambda$, and $g$ belongs to the norm-one group for the dual Hermitian form. In the chosen split factor
$$
 (v(a),v(b),v(c),v(d))=(-3,-2,0,1).
$$
The image under $g$ of any point in the support of (1) has $v(x)=-3$, $v(y)=0$. In that rectangle, evaluating $T_g\Phi_0(t_1 x,t_2 y)$ amounts to testing
$$
 \delta=-c t_1 x+a t_2y\in\mathbf Z_l
 \quad\Longleftrightarrow\quad
 t_1/t_2\equiv ay/(cx)\pmod {l^3}.
$$
The first inverse position then equals $(t_2y-d\delta)/c$. Its reduction is $t_2y/c$ because $v(d/c)=1$. Consequently for any two finite unit characters $\xi_1,\xi_2$ the integral of this value against $\xi_1(t_1)^{-1}\xi_2(t_2)^{-1}\,dt_1dt_2$ is zero unless
$$
 \xi_1\xi_2=\chi,\qquad
 \xi_1|_{1+l^3\mathbf Z_l}=1 .
 \tag{3}
$$
For each such pair it equals, throughout the stated rectangle,
$$
 \frac{\chi(y/c)\,\xi_1(ay/(cx))^{-1}}{\varphi(l^3)}.
 \tag{4}
$$
The character in (2) is self-inverse. Equations (3) and (4) yield the exact old factor
$$
 \frac{1}{\varphi(l^3)}\,
      \chi(x/a)\,1_{v(x)=-3}\,1_{v(y)=0}.
 \tag{5}
$$
In particular both the original character and many other unit characters occur before the projection. Formula (5) includes the denominator of the actual Haar average.

**A specialization with a separated full representative.** One may alternatively replace $\lambda$ by $2\cdot137^2$ in both diagonal denominators above, obtaining $g_0\in G(\mathbf Q)$. It has trace $164/137$. Away from $2,137$ it preserves the good lattice; at other old places a sufficiently large fixed power belongs to the open stabilizer of the old vector. At 2 the trace is integral and the determinant is one: by Cayley–Hamilton the powers are contained in a fixed compact subgroup, since the lattice $L+g_0L$ is preserved in both directions. A fixed power $g_0^n$ can consequently be chosen in the required open stabilizers at all places except $137$. The true involutive or right-action convention can be recorded by using $g_0^n$ in $T_g$ as just defined.

At 137 the entries $a_n,b_n,c_n,d_n$ of $g_0^n$ have valuations $(-n,1-n,-n-1,-n)$. Indeed $v(\operatorname{tr}g_0)=-1$ and the leading powers in the monic trace polynomials for $g_0^n$ dominate the lower ones. The calculation of (4) now has rectangle $v(x)=-n,\ v(y)=-n-1$, congruence modulus $l^{2n+1}$ and $v(d_n/c_n)=1$. Thus the selected local factor is exactly
$$
 \frac{\chi(x/a_n)}{\varphi(l^{2n+1})}
       1_{v(x)=-n}\,1_{v(y)=-n-1}.
 \tag{6}
$$
The conjugation formula (2) at all remaining fixed old places leaves the original tensor there: the old unit torus is compact, so we can choose $n$ with $g_0^n$ in the intersection of the conjugates of the original stabilizer by its compact torus, which is still open. The archimedean Gaussian is unchanged by $G(\mathbf R)$. Formula (6) is a product of two nonzero unary test functions and all other finite-place factors already separate. Thus the complete projected period has a physical Jacobi representative of tensor rank one. Nonvanishing of its entire separated kernel follows from the original theta-comb injectivity in R43 §2. This does not assert that the projected period evaluated at an individual point is nonzero. The distinction between the sphere $v(y)=-n-1$ and the ball $v(y)\ge-n-1$ in (6) matters.

More generally the canonical representative (2) always transforms under dilation of the first old position by its original nontrivial quadratic character and under the second by the trivial character. Contractions in the second coordinate retain this first character. A degree-four theta of purely dyadic level has the spherical vector at $137$; its pullbacks by split Gaussian dilations are centred lattice indicators there and have trivial physical unit character. Thus their differences cannot supply a first-axis contraction of this representative. This locates the old projection needed before using a ratio of the two new coordinates. The original principal nonvanishing problem remains.