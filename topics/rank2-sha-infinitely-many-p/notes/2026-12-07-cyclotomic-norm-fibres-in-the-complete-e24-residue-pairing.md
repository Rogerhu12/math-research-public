# Cyclotomic norm fibres in the complete $E_{24}$ residue pairing

Use the curves, orientation, marked $72$-torsion, and point $R$ of [the six fixed division sequences](2026-12-07-six-fixed-elliptic-divisibility-sequences-for-the-whole-e24-residue-sum.md). Write $E=E':y^2=x^3-648$, $K=\mathbf Q(\omega)$, $\delta=\sqrt{-3}$, $p>3$ sufficiently large inert, $N=p^m$, $L_m=K(E[N])$, $C_m=K(\mu_N)$, $M=p^2-1$. Choose a primitive point $P_m$, $S=p^{m-1}P_m$ and $\zeta=e_N(P_m,\omega P_m)$.

## A fixed double product

Write $V_B(X)=\prod_{\epsilon\in\mu_6} U(X-\epsilon B)$ and $W=y^2/x^3$, $h=(9-8W)(1-W)/W$. For variable $B$ one has exactly
$$
                  \prod_T V_B(T)^{m_T}=h(B)^{5184}.                 \tag{1}
$$
For the finite additive Fourier proof use [the level-$18$ computation, (2)](2026-12-07-the-positive-return-from-a-primitive-level-eighteen-function-for-e24.md). The spectrum of $m=\operatorname{div}U$ is supported on primitive frequencies $t$, where it is $g_+ w(t)^{-1}+g_-w(t)$ with $g_+g_-=-5184$. By $U(-X)=U(X)^{-1}$ the divisor on the left of (1) is the negative sum of the six rotations of $m*m$. In the six squared transforms the nonconstant powers $w^{\pm2}$ sum to zero. The transform is thus $-12g_+g_-$ on the primitive frequencies and zero elsewhere. Directly
$$
 \operatorname{div}h=([E[2]]-4[O])*([E[\delta]]-3[O]),
$$
so its transform is $12$ on exactly this support. To fix the multiplicative constant take the two kernel norms in $B$. The left side has norm one under each kernel by the corresponding identities for $U$. For $h$ both norms are constants by the divisor displayed above. At $O$, $h\sim648z^6$ in the Néron parameter. At a nonzero $E[2]$ point $T$, it has leading term $z^{-2}/x_T$, and $\prod x_T=648$. At the two nonzero $E[\delta]$ points it has leading term $z^{-3}/y_T$, whose two coefficients have product $1/648$. Thus both norms are $1$. The quotient constant has fourth and third powers $1$. This proves (1), in particular $\prod_T V_R(T)^{m_T}=1$ since $W(R)=3/2$.

## A polynomial over the cyclotomic field

The Weil fibre of $\zeta$ is one orbit of the kernel of the norm $(\mathcal O_K/N)^\times\to(\mathbf Z/N)^\times$ and has $d_m=(p+1)p^{m-1}$ elements. Define
$$
 F_{m,\zeta}(P)=\prod_{\{\pm Q\}:\,e_N(Q,\omega Q)=\zeta}(x(P)-x(Q)),
 \qquad {\cal F}_{m,\zeta}(P)=F_{m,\zeta}(P)/F_{m,\zeta}(D),         \tag{2}
$$
where $D$ is either nonzero $\delta$-torsion point, $x(D)=0$. These functions belong to $C_m(E)$, their common divisor is the Weil orbit minus $d_m[O]$, and the second function has value $1$ at both choices of $D$.

Let $1\leq s\leq m$, $r=m-s$, $b=p^r$, and $\zeta_s=e_{p^s}(bP_m,\omega bP_m)=\zeta^{b}$. With the ordinary odd division polynomial $\Psi_b$ of leading term $b z^{1-b^2}$ at $O$, one has the identity of functions
$$
 N_{C_m/C_s}{\cal F}_{m,\zeta}(P)
 =\left(\frac{\Psi_b(P)}{\Psi_b(D)}\right)^{d_s}
           {\cal F}_{s,\zeta_s}([b]P).                               \tag{3}
$$
On the left of the unnormalised identity the zeros are exactly the inverse images under $[b]$ of the lower Weil fibre, all simple. On the right $d_s\operatorname{div}\Psi_b$ cancels the poles at all the nonzero $b$-division points. The leading coefficients of the two unnormalised sides at $O$ are both $1$ since $x\sim z^{-2}$. Evaluate also at $D$, using $[b]D=\pm D$, to get (3).

## Transfer of the original symbol

Fix $\alpha\in\mathbf F_{p^2}^\times$ and choose an algebraic integer $a\in\mathcal O_K$ with residues $\alpha\bmod p$ and $1\bmod72$. Put $b_a=p^{m-1}a$, $V=V_R$, $U_a(P)=U([b_a]P)$. In $K_2^M(C_m)$ the original transfer is
$$
 \begin{aligned}
 \operatorname{cor}_{L_m/C_m}\{V(P_m),U(\alpha S)\}
   ={}& \sum_{A=T+\epsilon R}m_T
         \{ {\cal F}_{m,\zeta}(A),U_a(A)\}\\
      &-\sum_{[b_a]Z=T}m_T
         \{ {\cal F}_{m,\zeta}(Z),V(Z)\}.                            \tag{4}
 \end{aligned}
$$
Each sum means one term for each **closed point** in its support, followed by the transfer from its residue field to $C_m$. Equivalently form the indicated Galois-stable geometric cycle, group the components into orbits, and transfer one representative of each orbit. The second line includes the full prime-to-$p$ part of $a$ and the entire $p^{m-1}$-division fibre. The first line is disjoint from all torsion points since $R$ is nontorsion. The second line is disjoint from $O$ and the Weil fibre, since its image under $[b_a]$ is primitive at $72$.

Apply the proper-curve transfer law to the Milnor symbol $\{{\cal F}_{m,\zeta},V,U_a\}$ on $E/C_m$. With residue convention $\partial\{t,u,v\}=\{\bar u,\bar v\}$, a zero or pole in the second entry has negative sign and one in the third has positive sign. The point $O$ contributes zero because $V(O)=U_a(O)=1$. The Weil fibre is one closed point over $C_m$, with residue field $L_m$. Moving the remaining contributions to the other side gives (4). This uses the complete regular curve law in A. A. Suslin, *Algebraic $K$-theory of fields*, ICM 1986, (4.4) and (4.5.1), pp. 232–233 ([proceedings](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1986.1/ICM1986.1.ocr.pdf#page=335)).

Changing $F_{m,\zeta}$ by its constant normalisation in (2) cancels *between* the two lines of (4). Indeed Weil reciprocity gives $U_a(\operatorname{div}V)=V(\operatorname{div}U_a)$, using the same closed-point norms. Either product is exactly $h([b_a]R)^{5184(-1)^{m-1}}$. For the first side, $[b_a]$ permutes the $72$-marks with $w(b_a)=(-1)^{m-1}$ and (1) applies at $[b_a]R$. This calculation retains the nonconstant value for the actual representative $a$.

For $k\le m$ take the $p^k$-Hilbert exponents after completion, in the fixed basis $\zeta^{N/p^k}$, with unramified coefficient extension for the Teichmüller scalars. The actual pairing of $e_pV(P_m)$ with $e_1 U(S)$ is the sum of (4) with coefficients $\widetilde\alpha^{-1}/M$. Indeed a common Teichmüller Galois rotation $\eta$ in the two input points acts on the value group through $\eta^{p+1}$. Applying the projector $e_p$ to the first slot contributes $\eta^{-p}$, and moving $\eta$ to the second slot and relabelling $\alpha=\eta^{-1}$ gives $\alpha^{-1}$. The second projector consequently acts as the identity in this pairing. Transfer preserves the local invariant with this common basis.

Finally the field norm of the *whole* transfer down one cyclotomic layer, $m\ge2$, equals
$$
 -\operatorname{cor}_{L_{m-1}/C_{m-1}}
       \{V_{[p]R}([p]P_m),U(\alpha S)\}.                             \tag{5}
$$
Indeed the second slot already lies in $L_1$. The conjugates of $P_m$ over $L_{m-1}$ are precisely all its $p^2$ division siblings. The $[p]$-norm of $U$ is $U^{-1}$ since $w(p)=-1$ on the $72$-divisor and at $O$ the nonzero $p$-points cancel in opposite pairs. The same norm on $V_R$ gives $V_{[p]R}^{-1}$. The transfer tower now gives (5). For a comparison at the level of the two closed-point sums, the local coordinates of the second-line points $Z$ lie in the compositum of the unramified extension and $L_{m-1}$, because the remaining division is prime to $p$. The final cyclotomic layer stays of degree $p$ over that compositum. Thus (3) applies before grouping the points over $[p]Z$; the product of the second entries over each of the $p^2$ preimages is $V_{[p]R}^{-1}$. The division-polynomial correction in (3) cannot be used separately from these closed-point sums.

The terminal $p^k$ digit of the pairing still requires a coefficient field containing $\mu_{p^k}$. Equations (3)–(5) give exact reductions above that layer. The horizontal nonvanishing of the sum in (4), with all its second-line points and the original Teichmüller projection, remains open.
