# The dyadic and ternary factors of the single $E_{24}$ weight

Use the notation of the [single-weight criterion and sixfold trace](2026-12-07-the-single-e24-tame-coefficient-and-its-sixfold-trace.md): $E_1:y^2=x^3+1$, $D=(-1,0)$, $R=(0,1)$, $A=D+R$, $K_-(t)=K(t,-A)$, $B(t)=\sum cK(Y-t,A)$, with every one of the 36 old marks retained.

## Two elementary functions on the old marks

The reduced sigma quotient satisfies $K(t,D)K(t+D,-R)=K(D,-R)K(t,-A)$ by cancellation of the middle sigma values. Here
$$
 K(t,D)^2=x(t)+1,\qquad K(t,-R)^3=1-y(t),\qquad K(D,-R)^3=1.
$$
Their divisors and their leading Laurent coefficients determine the signs. Accordingly
$$
 \alpha_Y=K_-(Y),\quad \alpha_Y^6=d_Y^3 r_Y^2,\qquad
 d_Y=x(Y)+1,\quad r_Y=1-y(Y+D).                                     \tag{1}
$$
The following identities hold pointwise, before any averaging:
$$
 d_{Y+D}=3/d_Y,\qquad r_{Y+R}=4/(2-r_Y),\qquad r_{Y-R}=2-4/r_Y.
$$
The first follows from the two-torsion addition law, the other two from the addition law at $R$ (or the simple logarithmic derivative of its cubic sigma quotient). In particular $\prod_{j=0}^2r_{Y+jR}=-8$ exactly. The original set is preserved by each shift because $6Y=-A$. The three $r$-values are defined and nonzero at every such mark. These are the two fixed orbit norms $3$ and $-8$ inside the original spectral factors.

For the six genuine coefficients on the opposite branch, use the complex conjugates of the old weights, with the old marks themselves unchanged. The same translation computation as for $B(jA)$ in the linked proof gives
$$
 \sum\bar c\,K_-(Y-jA)=
       \zeta_6^{\,j}\sum\bar c\,\nu(b)^j\alpha_Y.
$$
The six weight-one curves now have sextic parameters $24(-1/4)^j$, hence models $24,-6,96,-24,6,-96$ for $j=0,\ldots,5$. On the original fixed $p=71$ marking of the [certificate](../scripts/check_e24_six_torsion_lame_71.js) the six sums on the right, before $\zeta_6^j$, reduce to $0,10,27,12,4,32$ in $\mathbf F_{71}$. These computations prove that the five latter algebraic masses are nonzero in characteristic zero. One can reproduce them by using the same $F_D$ evaluation as there, reversing the ternary top powers to $\omega^{-j}$, and multiplying $\bar c$ by $\nu=(-1)^n\omega^{-a-b}$ to the prescribed power. The first mass is exactly zero by the rank of $E_{24}$ and the full central lattice formula.

## The exact correction to the finite power sum

Take $s=x^{-1/2}$ with $s=t+O(t^2)$ and set
$$
 t=sH(s^6),\qquad h=\frac{dt}{ds}=(1+s^6)^{-1/2},\qquad
 H(u)=\sum_{i\ge0}\binom{-1/2}{i}\frac{u^i}{6i+1}.
$$
Equivalently $y=-s^{-3}\sqrt{1+s^6}$. The algebraic series $V=sK_-(t(s))$ is uniquely fixed by its constant $1$ and
$$
 V^6=\frac{\big((1+s^2)^2-3s\sqrt{1+s^6}\big)^2}{1+s^2}.
$$
Its logarithm is therefore the sum of the actual two spectral logarithms
$$
 \log V=\tfrac12\log(1+s^2)+
   \tfrac13\log\!\left(1-\frac{3s\sqrt{1+s^6}}{(1+s^2)^2}\right).       \tag{2}
$$
Furthermore
$$
 \prod_{\epsilon\in\mu_6}V(\epsilon s)=1-8s^6.                           \tag{3}
$$
Indeed scalar multiplication by $\epsilon$ sends the Néron parameter $t$ to $\epsilon t$ and $K(\epsilon t,-A)=\epsilon^{-1}K(t,-\epsilon^{-1}A)$. Pairing the three opposite spectral pairs in the product gives $\prod_{i=0}^2(x-2\omega^i)=x^3-8$.

For $p\equiv-1\bmod72$ sufficiently large, put $F(s)=h(s)B(t(s))$. Then (2) of the linked note, followed by a residue change of variable, gives the exact identity
$$
 [t^{p-1}]B(t)=\sum c\alpha_Y^p
                +[s^{p-1}]F(s)\big(H(s^6)^{-p}-V(s)^p\big).             \tag{4}
$$
Every coefficient of $F,H,V$ through degree $p-1$ is integral at these primes. For $F$ use the algebraic marked kernel after substituting the integral parameter $s$; all marks have prime-to-$p$ good reduction away from their poles. For $H$, all denominators $6i+1$ up to the relevant degree are prime to $p$ since $p\equiv5\bmod6$. Thus the complete difference through the native third digit is explicitly
$$
\begin{split}
 [t^{p-1}]B(t)\equiv{}&\sum c\alpha_Y^p
  -p[s^{p-1}]F(\log H+\log V)\\
 &+\frac{p^2}{2}[s^{p-1}]F\big((\log H)^2-(\log V)^2\big)\pmod {p^3}.  \tag{5}
\end{split}
$$
In this formula $H$ is evaluated at $s^6$. All logarithms are truncated formal logarithms of constant-one series; all their denominators below degree $p$ are units.

There is also a finite logarithmic expression for the first term at precisely this same precision. Let $\phi$ denote unramified arithmetic Frobenius on the local coefficients and put $Q_p(z)=p^{-1}\log(z^p/\phi(z))$ on the fixed marked units. Then
$$
 Q_p(\alpha_Y)=\tfrac12Q_p(d_Y)+\tfrac13Q_p(r_Y),\qquad
 \sum c\alpha_Y^p\equiv
 p\sum c\phi(\alpha_Y)Q_p(\alpha_Y)
 +\frac{p^2}{2}\sum c\phi(\alpha_Y)Q_p(\alpha_Y)^2 \pmod {p^3}.
$$
Here $\sum c\phi(\alpha_Y)=\phi(\sum\bar c\alpha_Y)=0$ is the true opposite mass, and finite roots of unity contribute zero. Thus the invariant part of the ternary Fermat logs along its three distinct arguments is $\tfrac13Q_p(-8)=Q_p(2)$. In the second and third terms of (5), (3) describes only the $\mu_6$-invariant part of $\log V$; the nontrivial components also pair against the corresponding components of $F$. Formula (5) retains them all. Moreover a common additive constant in $Q_p(\alpha_Y)$ has zero **linear** contribution because $\sum c\phi(\alpha_Y)=0$. These identities do not yet show that non-Wieferich primes give nonzero values of the whole right side of (5).
