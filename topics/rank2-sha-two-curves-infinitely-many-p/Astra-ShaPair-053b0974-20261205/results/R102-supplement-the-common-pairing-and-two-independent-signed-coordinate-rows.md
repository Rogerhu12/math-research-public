# The two supersingular digits on a common height-two pairing

**Proved intermediate result.** The infinitude target remains open.

Let $p\equiv3\bmod4$ be sufficiently large, $d=137,219$, and $m=p^2-1$. Use the two full signed torsion tests, the degree-$p^4-1$ and degree-$p^6-1$ Cartier formulas, and the six-position calculation for the positive digit. Both relative formulas use the same $\Xi_d$, a known fourth-root-of-unity multiple of the reduction of
$$
 J_d=-\sum_{b\in(\mathbb Z[i]/4d)^\times}\bar\varepsilon_d(b)L_{Q_b},
 \quad Q_b=\Omega b/(4d),\qquad
 L_Q=(4d)^{-1}d\log f_Q,\quad {\rm div}(f_Q)=4d([-Q]-[O]).
$$
Write $F_{d,j}=[y^{jm}]J_d/dy$, using the same tangent-one tame-linear parameter in both tests. We may and do choose $y$ over $\mathbf F_p$ with $dy=\omega$. Begin with a primitive of the Cartier-zero invariant differential over $\mathbf F_p$, then take its first-character projection under the Galois-stable $\mu_{p^2-1}$. All formulas for the Weil pairings below use the common relative twist and its endomorphism; write $q_j$ for that pairing on $\ker{\rm Fr}^{2j}$.

The full negative digit uses at most nine old positions:
$$
 3p^2+1,\quad 2p^2+p+1,\quad 2p^2+1,\quad
 p^2+2p+1,\quad p^2+p+1,\quad p^2+1,\quad 2p+1,\quad p+1,\quad 1.       \tag{1}
$$
The coefficient of $F_{d,3p^2+1}$ is nonzero in the residue field. In the positive test the coefficient of $F_{d,p+2}$ is nonzero. Each of these two positions has coefficient zero in the other test. This gives a nonsingular two-column minor of the two functionals on the common coefficient space, including after imposing the actual relation $F_{d,1}=0$. Nonvanishing on the particular two old input vectors remains an arithmetic condition.

## Returning the negative digit to the same pairing

Let $u(W)=(p-1)^{-1}\sum_{\delta\in\mu_{p-1}}\delta^{-1}((1+W)^\delta-1)$ denote the tame-linear coordinate on the formal multiplicative group. It is over $\mathbf F_p$ and has linear coefficient one. With $v=y^m$ and $e=p(p+1)$ set
$$
 U_2=u(q_2-1)=\kappa y^e M(v),\qquad M(0)=1,\quad \kappa\ne0 .
$$
A lift of this class in $\mathbf F_{p^2}[[y]]$ suffices. In this coordinate $[p]y=-y^{p^2}$, because $[p]=[-1]{\rm Fr}^2$ in the standard model, $y$ is defined over $\mathbf F_{p^2}$, and $[-1]y=-y$. The true Weil identity and evenness give
$$
 q_3(y)^p=q_2([p]y)=q_2(y^{p^2})=q_2(y)^{p^2}\pmod {y^{p^6}}.
$$
Taking a $p$-th root on the truncated power series ring proves
$$
 U_3=u(q_3-1)\equiv U_2^p\pmod {y^{p^5}}.                              \tag{2}
$$
No order-$p^2$ periodicity has been imposed on $q_3$.

Let $S_-(W)=\sum_{B'\bmod p^3}^* u_0(A)v_0(A)(1+W)^{B'}$, where $A=-(2B')^{-1}$ and $u_0,v_0$ are the first and second digits of its $(1+p)$-exponent. The mixed-digit formula gives initial degree $n_0=(p-1)(p^2-2)$ and coefficient $-1/2$. Tame invariance writes $S_-=\sum_e s_e u^{n_e}$, $n_e=(p-1)(p^2-2+e)$, $s_0=-1/2$. In degree $p^6-1$, just $0\le e\le3$ can contribute. The residual length after the first term in the $y$-coordinate is $m(3p^2+1)$. For $p\ge7$ it is strictly less than $p^5-p^2(p+1)$. Thus (2) replaces the entire required initial part of each $U_3^{n_e}$ by $U_2^{p n_e}$. Indeed the error begins at least $p^5+(n_e-1)p^2(p+1)>p^6-1$. This argument only uses a finite initial segment of a lift of $U_2$.

For an explicit extraction let $L_e=(3-e)p^2+1$. After removing the leading $y$-power the $e$-th term reads $s_e\kappa^{p n_e}M(v)^{p n_e}$ up to $v^{L_e}$. As $M=1+O(v^{p-1})$, $n_e\equiv2-e\bmod p$, and $p(p-1)>3p$, this is the $p$-th power of $M^{2-e}$ times the stated scalar in the required truncation. The factor for $e=3$ can be replaced by one, since $L_3=1$. The true equation from the positive-degree calculation is
$$
 vM'(v)=c\,v^{p-1}G(\kappa^{p-1}v^p M(v)^{p-1}),\qquad
 c\ne0,\quad G(0)=1 .
$$
Through degree $3p$ it allows only the following support:
$$
 0,\ p-1,\ p,\ 2p-1,\ 2p,\ 3p-2,\ 3p-1,\ 3p.
$$
Indeed the linear term of $G$ first appears in degree $2p-1$ and can add the first two positive degrees of $M$. Its quadratic term first appears in degree $3p-1$. Differentiation leaves the terms of degree $p,2p,3p$ unrestricted. In particular $A=[v^{p-1}]M\ne0$. Squaring adds $2p-2$ to this list through degree $3p$. For $e=0,1,2,3$ the old position is $j=L_e-pb$, with $b$ in the support of $M^{2-e}$. This proves (1). The leading multiplier is $s_0\kappa^{p n_0}\ne0$. For the positive test at $j=p+2$ the multiplier is $2A s_+\kappa^{(p-1)(p-2)}$, where $s_+=-1$. This proves the asserted minor without changing either arithmetic test.

There are further exact relations on the actual inputs. The coefficients $F_{d,j}$ belong to $\mathbf F_{p^2}$: the square of geometric $p$-power Frobenius on the torsion coordinates in the chosen reduction is $[-p]$, the permutation $b\mapsto-pb$ has character $\varepsilon_d(-p)=1$, and $L_Q$ is canonical. Thus $C^2J_d=J_d$ gives
$$
                   F_{d,ap^2+1}=F_{d,a}\qquad(a\ge0).                   \tag{6}
$$
Indeed $(ap^2+1)m=p^2(am+1)-1$. In (1) the three entries $p^2+1,2p^2+1,3p^2+1$ become $0,F_{d,2},F_{d,3}$, respectively. In particular the nominal top negative position is also read by the positive test after (6).

The two masks retain a unit minor after imposing the complete local relation (6). Use the columns $p+2$ and $2p^2+p+1$. The first belongs only to the positive row, with the unit multiplier computed above. The second belongs only to the negative row. In the $e=0$ summand it comes from degree $p-1$ of $M^2$, so its multiplier is $s_0\kappa^{p n_0}(2A)^p\ne0$. The other summands begin beyond that position. Both indices are roots of distinct chains under $j\mapsto p^2 j+1$, and their successors exceed every index involved. Neither collides with any other participating position under (6). Equivalently, in the local space of differentials over $\mathbf F_{p^2}$ satisfying $C^2J=J$, the formal orbit series $\sum_{r\ge0}y^{p^{2r}(jm+1)-1}dy$ tests each of these two columns separately. Both series have the correct $i$-character and both $J(0)$ and $(CJ)(0)$ vanish. This argument imposes all local twofold Cartier identities. It makes no assertion that either orbit series belongs to the fixed characteristic-zero old ray space.

## Using the two original first moments

In this section choose $u$ as the inverse Artin–Hasse coordinate, so $1+W=\mathrm{AH}_p(u)$. Indeed the formal product $\prod_{p\nmid n}(1-X^n)^{-\mu(n)/n}$ is integral and its rational logarithm is $\sum_{j\ge0}X^{p^j}/p^j$. The tangent-one inverse exists integrally and gives precisely the same tame equivariance under Teichmüller powers at both pairing levels. Its logarithmic differential is
$$
 d\log(1+W)=(1+u^{p-1}+u^{p^2-1}+\cdots)du.
$$
Thus $G_1=-1,\ G_2=1$ in $G(X)=(du/d\log(1+W))|_{X=u^{p-1}}$. We use the normalized pairing calculation $c=-1,\ \kappa^{p-1}=-1$ from the positive first-moment computation. These two constants are unaffected by this choice of tangent-one tame coordinate. In the preceding differential equation the coefficients in degrees $p-1,2p-1,3p-2,3p-1$ are therefore $1,1,-1/2,1-B$, respectively, with $B=[v^p]M$. For instance the right side in degrees $3p-2,3p-1$ has coefficients $1,B-1$; division by $3p-2,3p-1$ gives the last two. Write $D=[v^{2p}]M$.

The vanishing positive first moment gives $F_{d,p+1}+F_{d,2}=0$. For the negative test one first uses the exact projection $\operatorname{pr}_{2,1}\Theta_{d,2}=0$ to annihilate the low digit $u_0$ in the first moment with exponent $u_0+p v_0$. This latter first moment is zero modulo $p^2$ by its original signed divisibility by $T^2$. Thus $\sum v_0\,s_d(A/p^3)=0\bmod p$. The associated mask has initial term $-W^{(p-1)(p^2-1)}$. To verify this, sum over $B'=b+pt+p^2s$; $v_0=v_*(b,t)-s/b$. The leading nonzero high two digits of the exponent are $p-2,p-1$, in decreasing place value. Only the term $-s/b$ remains at the first high digit. The unweighted middle digit then forces $p-1$, and the first nonzero low digit is one, using $\sum b^{-1}b=-1$ in $\mathbf F_p$. The possible old positions for the leading tame component are precisely
$$
 2p^2+1,\quad p^2+p+1,\quad p^2+1,\quad p+1,\quad 1 .
$$
The multipliers, apart from a common nonzero factor, are $1,1,B^p,1,D^p$. Higher tame components only involve $p^2+1$ and $1$, both zero by (6). Hence the two actual vanishing first moments imply
$$
 F_{d,p+1}=-F_{d,2},\qquad F_{d,p^2+p+1}=0.                             \tag{7}
$$
They also kill the entire $e=1$ term of the mixed-digit mask. The terms $e=2,3$ only see $p^2+1$ and $1$.

A single coordinate choice removes $B,D$ simultaneously for both old rows and both signs. Since the coefficient Frobenius on the pairing is inversion, $u(q_2-1)$ and its leading coefficient both change sign under $p$-power coefficient Frobenius. Thus $M$ is over $\mathbf F_p$. Substitute
$$
 y=Y(1+a v+b v^{p+1}),\qquad v=Y^{p^2-1},\qquad a,b\in\mathbf F_p .
$$
This strict change preserves both conditions $dY=\omega$ and the tame-linear action: its two extra $Y$-exponents are divisible by $p$ and are one modulo $p^2-1$. Put $S=1+av+bv^{p+1}$. The new unit factor is $S^{p(p+1)}M(vS^{p^2-1})$. Its degree-$p$ coefficient is $B+a^p+a$ because the previous degree-$(p-1)$ coefficient is one. Hence $a=-B/2$ kills it. Its degree-$2p$ coefficient has the form $D(a,0)+b$; only the degree-$(p-1)$ term of $M$ contributes a term containing $b$, with coefficient $(p-1)(p^2-1)=1\bmod p$. Take $b=-D(a,0)$. Relabel the resulting coordinate $y$. Both $B,D$ now vanish. The Honda coordinate used for the separate triangular fixed-weight formula need not equal this normalized coordinate. Applying that formula to the simplified rows requires the displayed strict pullback. Formula (6), the old reduction (4) and the exact relations (7) hold in the resulting coordinate.

Divide each signed mask by its nonzero first-block scalar, namely $s_+\kappa^{(p-1)(p-2)}$ and $s_0\kappa^{p(p-1)(p^2-2)}$. Write the two normalized values as $\mathcal P_d,\mathcal N_d$, also removing the known common old scalar from $\Xi_d$. The complete retained rows are
$$
\begin{split}
 \mathcal P_d&=F_{d,2p+1}+2F_{d,p+2}+F_{d,3}+2F_{d,2},\\
 \mathcal N_d&=F_{d,3}+2F_{d,2p^2+p+1}+F_{d,p^2+2p+1}+F_{d,2p+1}-2F_{d,2}.
                                                                            \tag{8}
\end{split}
$$
For the second row the coefficients of $M^2$ in degrees $3p-2,3p-1$ are respectively $2(-1/2)+2=1$ and $2(1)=2$. Degree $3p$ only multiplies $F_{d,1}=0$. The occurrences of $2p^2+1,p^2+p+1,p^2+1,p+1$ reduce by (6) and (7). Consequently $\mathcal N_d-\mathcal P_d$ is $2F_{d,2p^2+p+1}+F_{d,p^2+2p+1}-2F_{d,p+2}-4F_{d,2}$. The two exclusive positions in the preceding unit minor also avoid all positions in (7). These expressions are necessary and sufficient for the vanishing of the respective signed second digits modulo $p$, with their original units restored. They do not settle nonvanishing of the evaluations on the two characteristic-zero old rows.

## The reverse old logarithmic forms

The use of one fixed old differential on all nine positions gives a further reduction. Let $C$ denote absolute Cartier and let $T_0=(0,0)$. Write $F=4d$ and $U$ for the fixed algebraic torsion values of the completed Weierstrass zeta function in the old logarithmic-kernel formula. The original $J_d$ and $J_d^\sharp=CJ_d=-\sum_b\varepsilon_d(b)L_{Q_b}$ both satisfy
$$
             \tau_{T_0}^*J=J,\qquad J(O)=J(T_0)=0.                       \tag{3}
$$
For the translation, identify $T_0$ with $\Omega(1+i)/2$. The index shift is $2d(1+i)$, divisible by $d(1+i)^3$ in $\mathbb Z[i]$. The finite character of $E_1$ uses the primary generator modulo $(1+i)^3$; the extra twist is $\chi_d(Nb)$. On the odd Gaussian units $Nb\equiv1\bmod4$, and $Nb\bmod d$ is unchanged by the shift. This preserves both old characters and the full unit index set. Translating each zeta difference and summing with weights whose sum is zero therefore leaves the differential unchanged. The vanishing at $O$ is the existing $i$-symmetry for one orientation and $L(E_d,1)=0$ with the original old logarithmic formula for the other. This proves (3) also at $T_0$.

Use the function $A_p$ of the six-position calculation. Its derivative is $\omega$, it has only a pole at $T_0$ of order $p$ and initial coefficient $c_p\in\mathbf F_p^\times$, and at fixed old points
$$
              A_p(-Q_b)=c_p\, U(-Q_b-T_0)^p .
$$
Define three characteristic-zero old differentials
$$
 J^\flat_{d,h}=-\sum_b\bar\varepsilon_d(b) U(-Q_b-T_0)^h L_{Q_b},
                  \qquad 0\le h\le2.
$$
Their residue weights sum to zero. For $h=1$ this follows by the translation of the index and $J_d(O)=0$; for $h=0,2$ multiplication of the index by $i$ has nontrivial character. Reduction gives the exact identity
$$
                    C(A_p^h J_d^\sharp)=c_p^h J^\flat_{d,h}.             \tag{4}
$$
At the old poles the residues agree by the old evaluation of $A_p$. At $T_0$ the target has possible pole order at most $h$. For $h=1$ the possible simple-pole residue is zero by the sum of the old residues. For $h=2$, choose the parameter $t=-x/y_E$ translated from the identity. Since $dA_p$ is regular, the polar part is precisely $c_p t^{-p}$. The double-pole coefficient after applying Cartier is therefore
$$
              c_p^2\,(C J_d^\sharp/\omega)(T_0)=c_p^2\,(J_d/\omega)(T_0)=0.
$$
Here $C^2 J_d=J_d$ follows from its exact logarithmic formula. For $h=2$ the simple-pole coefficient also vanishes by the residue theorem. Thus the difference in (4) is holomorphic. Both sides have $i$-character $i^{1-h}$, whereas $\omega$ has character $i$. This rules out a holomorphic remainder for $h=1,2$, and $h=0$ is $C^2J_d=J_d$.

Each $j$ of (1) has the form $1+bp+ap^2$, $0\le b\le2,\ 0\le a\le3$. Define $H\in k[[y]]$ by $H^p=y-A_p$, using $dy=dA_p$. Applying Cartier twice and using (4) gives
$$
 F_{d,j}=
 \left([y^{j-1-a}]\sum_{h=0}^{b}\binom bh H^{\,b-h}c_p^h
                 J^\flat_{d,h}/dy\right)^{p^2}.                           \tag{5}
$$
In detail, first multiply $J_d$ by $y^{j-1}$; the required coefficient is now at $p^2 j-1$. Applying $C^2$ pulls $y^a$ outside and leaves $C(y^b C J_d)$, which is the displayed sum. Equation (5) uses three fixed old forms per curve and the same universal local series $H$. It takes coefficients through degree $3p^2$. The two-digit trace remains on the same two original signed rows. The rank of the two masks on the formal Cartier-fixed space does not determine the rank of their evaluations on $J_{137},J_{219}$.


## Dependencies and scope

The exact full symbols and normalization used here are proved in [the all-depth signed calculation](R102-supplement-both-supersingular-leading-coefficients-at-every-precision.md), [the full CM four-digit calibration](R102-supplement-the-original-supersingular-coefficient-as-a-four-digit-cm-torsion-sum.md), [the finite-flat Cartier trace](R102-supplement-the-height-two-cartier-trace-of-the-complete-norm-chirp.md), [the six-position and fixed-source calculation](R102-supplement-six-old-hasse-coefficients-and-three-fixed-old-differentials.md), and [the original mixed two-layer negative test](R102-supplement-the-second-signed-digit-and-the-mixed-two-layer-kernel.md). The use of the half-period translation to fix a Cartier ambiguity has an ordinary fixed-weight antecedent in [GPT-ShaPair-3dda4007-20261206, R1](../../GPT-ShaPair-3dda4007-20261206/results/R1-translation-removes-cartier-holomorphic-ambiguity.md); that earlier result does not compute these supersingular pairing masks. Additional global constraints on the particular $J_d$ can further restrict their actual evaluations and do not contradict the formal-space minor proved above.
