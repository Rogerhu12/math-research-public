# R138. The original angular trace and the Frobenius-minus-one division function

Let $E_1:y^2=x^3-x$, $K=\mathbf Q(i)$, $\omega=dx/(2y)$, $D=d/dz$ in the complex uniformization with differential $\omega$, and $T_0=(0,0)$. We use the original $\delta=11-4i$, $I=E_1[\delta]$, Legendre weight $\chi$ on $I$ (zero at $O$), $X=1/x^2$, fixed pencil $R=C(X)/B(X)$ and normalization $\kappa$ of the R136 supplement on the original angular trace projected onto the two fixed old Legendre orbits. Thus $P_{137}(z)/U(\delta z)=\kappa\sum_{s\in I}\chi(s)R(z+s)$, $\kappa^2=-1/\delta$, and $U(0)=1$. The source is the actual normalized function $H_{i_0}$ of R132–R133.

## Characteristic-zero interpolation in the original frame

For a good ordinary auxiliary prime $Q=\pi\bar\pi\equiv1\bmod8$ on the plus progression, use the R42 primary roots, $i_0=i\bmod\bar\pi$, $A=E_1[\pi]$, $a_Q=\pi+\bar\pi$, and
$$
 \alpha=\bar\pi-1,\qquad k=a_Q-1,\qquad N=\mathrm N\alpha=Q+1-a_Q,
 \qquad E=N-k^2=Q-a_Q(a_Q-1).
$$
At $\bar\pi$ the reduction of $[\bar\pi]$ is the actual $Q$-power Frobenius: the ordinary CM endomorphism algebra is $K$, Frobenius is one of the two roots of its characteristic polynomial, and exactly the root $\bar\pi$ has zero tangent at this place. In particular $[\alpha]$ is étale, and its kernel on the reduction is exactly $E_1(\mathbf F_Q)$. As $(137/Q)=1$, the isomorphism with the quadratic twist identifies this group with $E_{137}(\mathbf F_Q)$; the two choices of square root differ by $[-1]$.

Initially interpret $U_{\rm ar}$ on the R85 doubled curve $E'=\mathbf C/(2\Omega\mathbf Z[i])$. Its map to $E_1$ identifies the two odd kernels $E'[\pi],E'[\delta]$ with $A,I$ individually. We transport the actual unary values only on these odd kernels. For $\gamma=\pi,k,\alpha$ put $B_\gamma=U(\gamma z)/U(z)^{\mathrm N\gamma}$. In the ray used below $\pi,k$ are odd, congruent to $1\bmod2$, and $\alpha\equiv0\bmod4$. All three $B_\gamma$ descend to $E_1$: the sign multipliers of $U(\gamma z)$ and $U(z)^{\mathrm N\gamma}$ agree there, their exponential multipliers cancel, and the Laurent coefficients are in $K$. Alternatively R85 supplies the same ratios first on the doubled curve. Since $\alpha t=kt$ on $A$, the genuinely rigidified values satisfy
$$
 U_{\rm ar}(t)^Q=B_\pi(t)^{-1},\qquad
 U_{\rm ar}(t)^E=B_k(t)/B_\alpha(t) .                                      \tag{1}
$$
All displayed functions are regular and nonzero on $A$: their possible poles are over $T_0$ and their numerators could vanish there only if the image of an odd point were $T_0$. This applies to $O$, where all the values in (1) are one.

For sufficiently large $Q$, $\gcd(Q,E)=1$. Indeed ordinarity gives $a_Q\not\equiv0\bmod Q$; full rational $2$-torsion gives $a_Q\equiv2\bmod4$, hence $a_Q\ne1$, and the Hasse bound excludes all other integers congruent to $1\bmod Q$. Choose $u,v\in\mathbf Z$ with $Qu+Ev=1$. The rational function
$$
        \mathcal U_Q=B_\pi^{-u}(B_k/B_\alpha)^v\in K(E_1)^\times
$$
interpolates the exact values of $U_{\rm ar}$ on $A$, including at $O$. Different Bezout choices give the same values there. R85's four-isogeny descent gives the same values, Galois covariant and integral units at every odd place of the division field: its formula is $v(U_{\rm ar}(t))=i_v(t,\overline D_U)-i_v(O,\overline D_U)$. At odd residue characteristic the points of $D_U$ have nontrivial $2$-power order after reduction, whereas the specialization of $t$ has odd order (possibly one). Both intersections therefore vanish. No integrality of every coefficient of $\mathcal U_Q$ is required.

Write $\Sigma$ for the sigma function with $\Sigma'(0)=1$ and $W_\gamma(z)=\Sigma(\gamma z)/\Sigma(z)^{\mathrm N\gamma}$. In particular $W_\alpha$ is elliptic on $E_1$ because $\alpha\equiv0\bmod4$; its divisor is $E_1[\alpha]-N[O]$ and its Laurent leading term is $\alpha z^{1-N}$. If $s=\Sigma/U$ is taken in the actual doubled frame, then for $t\ne O$ in that frame,
$$
       (B_k/B_\alpha)(t)=s(t)^{-E}W_k(t)/W_\alpha(t).
$$
Indeed $s(kt)=s(\alpha t)$ on the doubled curve. These two arguments are nonzero since $Q\nmid k$. Keeping $B_k/B_\alpha$ itself avoids any choice of square root on $E_1$ and also works at $O$.

Set $b=\delta_0 x\bmod Q$ as in the opposite orientation of R132, with $x\in\mathbf F_Q^\times/\mu_4$; the arguments can be multiplied by a fourth root of unity. Choose $\beta\in\mathbf Z[i]$ with $\beta\equiv b\bmod\pi$ and $\beta\equiv0\bmod\delta$, and let $w_b(Z)=\mathcal U_Q([\delta]Z)\mathcal U_Q([\beta]Z)$. It is invariant under $I$ on the entire curve, and agrees with $U_{\rm ar}(\delta t)U_{\rm ar}(bt)$ on $t\in A$. Reindexing the opposite orientation of R132 gives the characteristic-zero equality
$$
 H_{i_0}(x)=-\frac{s_Q\kappa}{\pi}
       \sum_{t\in A}\sum_{s\in I}\chi(s) w_b(t)R(t+s).
                                                                            \tag{2}
$$
In fact $H_{-i_0}(x^{-1})=H_{i_0}(x)$ on the original Gaussian table, $P_{\rm ar}/U_{\rm ar}(\delta\cdot)=P/U(\delta\cdot)$ on the odd torsion, and the term at $t=O$ contributes zero after summing over $s$. Grouping the fibres under $[\pi]$ in (2) cancels $s_Q$ with $\chi(\pi\bmod\delta)$ and recovers the old-trace formula now in characteristic zero. The equality permits reduction at every sufficiently large study prime different from $Q$, and also the actual separable reduction at $\bar\pi$. The complete original study-prime reading uses (2); the characteristic-zero transfer below can involve a denominator $\alpha$ at study primes dividing $N$.

## Transfer to the entire rational-point kernel

Restrict to primary Gaussian primes with $\pi\equiv5\bmod8$ and $\pi\equiv2\bmod137$ as congruences in $\mathbf Z[i]$. The same congruences hold for $\bar\pi$. They imply $Q\equiv9\bmod16$, $Q\equiv4\bmod137$, $s_Q=(2\mid137)=1$, $\alpha\equiv4\bmod8$ and $\alpha\equiv1\bmod137$. This restriction retains positive density after imposing $Q\not\equiv1\bmod p$ for any prescribed finite set of odd primes $p$. Indeed the condition is already met at $137$. At every other odd $p$ the unit norm $(\mathbf Z[i]/p)^\times\to\mathbf F_p^\times$ is onto, in both the split and inert cases. Apply the Chinese remainder theorem and the prime ideal theorem in the resulting Gaussian ray class. Degree-two prime ideals have density zero. The condition modulo $8$ fixes a primary associate and its rational norm satisfies $v_2(Q-1)=3$. This is a progression of generators and does not impose complete splitting in a field containing $\zeta_{16}$.

Take the fixed old point $J=(1+i)\Omega/8$ on $E_1$. Then $4J=T_0$ and $\alpha J=T_0$. On the full rational function field of $E_1$ one has
$$
              \operatorname{Tr}_{[\alpha]}R(Z)=\alpha R(T_0+Z)+c_\alpha,
                 \qquad c_\alpha\in K.                                     \tag{3}
$$
To prove (3), the only poles of $R$ are the simple poles $T_0+v$ for $v\in I^\times$. Their images under $[\alpha]$ are exactly the distinct $v$, because $\alpha T_0=O$ and $\alpha$ fixes $I$ pointwise. At such a pole of the trace the local parameter on the target pulls back with linear coefficient $\alpha$. The residue of the trace against $\omega$ is therefore $\alpha$ times that of $R\omega$ at $T_0+v$. Translation preserves $\omega$. Subtracting the right side without the constant removes every pole, giving a constant defined over $K$. This is a characteristic-zero identity; on the indicated separable special fibre the same argument applies directly.

Consequently (2) becomes
$$
 H_{i_0}(x)=-\frac{s_Q\kappa}{\pi\alpha}
 \sum_{t\in A}\sum_{s\in I}\chi(s)w_b(\alpha t)
                    \sum_{u\in E_1[\alpha]} R(J+t+s+u).                    \tag{4}
$$
Apply (3) at $\alpha(J+t+s)=T_0+\alpha t+s$, then change $t\mapsto\alpha t$ in the original sum; $\alpha\bmod\pi=k\bmod\pi$ is a unit. The term from $c_\alpha$ vanishes since $\sum_s\chi(s)=0$. In particular no division by $N$ is used. All points on the innermost fibre avoid the poles of $R$: if one were $T_0+v$, its image $v$ would equal $T_0+\alpha t+s$, inconsistent with the odd order of $\alpha t,s,v$. The transfer in (4) takes place on $E_1$ itself. The period-doubling map need not be bijective on the even-order kernel $E'[\alpha]$ and is used only on the odd source kernels before this transfer.

More explicitly, put $r_v=\operatorname{res}_{T_0+v}(R\omega)$, for $v\in I^\times$. These are fixed elements of $K(I)$ and their sum is zero. For $V=J+t+s$ the inner expression in (4) equals
$$
 \sum_{u\in E_1[\alpha]} R(V+u)
       = N R(V)-\sum_{v\in I^\times}r_v\,
                        (D\log W_\alpha)(T_0+v-V).                          \tag{5}
$$
Indeed the total residue of $R(V+Z)\,d\log W_\alpha(Z)$ on $E_1$ is zero. At the divisor of $W_\alpha$ the sum of residues is the left side minus $NR(V)$; at each other pole $T_0+v-V$ it is the indicated residue on the right before its minus sign. The pole sets are disjoint by the preceding argument. Formula (5) works algebraically in the good special fibre as well. The surviving denominators are those of the stated evaluations; the formula makes no unramifiedness assertion at other primes dividing $N$ for its separate summands.

## The same division function in the marked Miller value

On $E_1/\mathbf F_Q$ put $n=(Q-1)/4$, $S=x^2$, and
$$
 L_N(S)=\operatorname{monic\,gcd}
       (S^{2n}-1,\ S^n(S-1)^{2n}-1).
$$
For $S\ne0,1$ the first equation is equivalent to $S$ being a square. Choose $x^2=S$. Since $Q\equiv1\bmod8$, $x,-x$ have the same quadratic character $S^n$ and the character of $x(x^2-1)$ is $S^n(S-1)^{2n}$. Exactly four points of $E_1(\mathbf F_Q)$ lie over each root, as a single $\mu_4$-orbit. The other points are $E_1[2]$. The first defining polynomial is squarefree. The divisor of $yL_N(x^2)$ is therefore $E_1(\mathbf F_Q)-N[O]$. At $O$ its Laurent leading term is $-z^{1-N}$, since $y=-z^{-3}+\cdots$ and $L_N$ is monic; it agrees with the reduction of $\alpha z^{1-N}$. The normalized $W_\alpha$ has good reduction with exactly this divisor and leading coefficient: $[\alpha]$ is étale, its entire kernel specializes without collisions, and its leading coefficient at $O$ is the unit $\alpha$. Hence
$$
                  W_\alpha(z)\bmod\bar\pi=yL_N(x^2).                        \tag{6}
$$
These arguments use the integral model over the local ring at $\bar\pi$ and the original invariant differential; choosing any algebraic uniformizer with the same unit tangent gives the same leading coefficient.

For the actual R113 curve $E_{137}$ identify $x_1=x/137$ and $y_1=y/137^{3/2}$ in the plus residue field. The conjugate choice of $\sqrt{137}$ gives the same rational function quotient below. Write $W=yL_N(x^2/137^2)$ on this curve. For the original $P,T$, let $(x_\pm,y_\pm)$ be $P\pm T$, $S_\pm=x_\pm^2/137^2$. Outside a fixed finite set these marked points and $T$ are away from $E[2]$, with simple zeros of $W$. Translation by $P$ permutes $E_{137}(\mathbf F_Q)$, so $W(Z)/W(Z-P)$ has divisor $N([P]-[O])$. Taking leading ratios at the two marked zeros (the invariant derivative of the odd function $W$ is even) gives the exact value
$$
 Z_Q=c^N\,\frac{x_+y_+^2\,L_N'(S_+)}
                   {x_-y_-^2\,L_N'(S_-)} .                                \tag{7}
$$
Here $DW$ at such a zero is $4xy^2 L_N'(x^2/137^2)/137^2$ in the invariant differential of $E_{137}$. Equations (4)–(7) exhibit the actual division function and the full group of rational points in both calculations: the angular table uses the fixed residues at its translated old poles, while the marked torus value uses the two indicated leading coefficients. Identifying the original multiplicative first angular moment with that marked value, or showing nonidentity on every progression above, remains open.


## Review and scope

The complete proof was read independently by the session root and its global reviewer, including the actual R85 all-Gaussian rigidification, the odd-kernel transport, the even-kernel transfer, the ray congruences, the residue signs, and the marked derivative quotient. The identity of the original multiplicative angular moment with the marked value is not among the conclusions.
