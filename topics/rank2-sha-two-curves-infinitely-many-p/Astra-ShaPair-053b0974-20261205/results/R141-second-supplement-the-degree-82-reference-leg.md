# The degree-82 reference leg and the exact old projection between the two positive sections

Keep both signed positive sections $P_{137},P_{219}$ of R43, the rank-zero reference $U$, the characteristic of $P_3=U^3t$, and all R139 choices. Write $\delta=3-8i,\ I=E[\delta],\ I^\vee=E[\bar\delta]$, $B_0=P_3(\delta z), C_0=P_3(\bar\delta z)$. For either $\gamma=9+i,9-i$ put $F_\gamma(z)=P_{137}(z)U(\gamma z)$. The ordered old operators on sections are
$$
 (\mathcal T_s F)(z)=B_0(z)\frac{F(z+s)}{B_0(z+s)},\quad
 (\mathcal T_t^\vee F)(z)=C_0(z)\frac{F(z+t)}{C_0(z+t)},\quad
 \Theta=\sum_{s\in I}\chi(s)\mathcal T_s,\quad
 {\cal S}^\vee=\sum_{t\in I^\vee}\mathcal T_t^\vee .
$$
Both stabilizing legs give exactly
$$
  {\cal S}^\vee F_\gamma=2\bar\delta\, C_0,\qquad
  P_{219}=\frac{\kappa}{2\bar\delta}\,\Theta{\cal S}^\vee F_\gamma,        \tag{1}
$$
where $\kappa$ is the same signed scalar as in R139. In particular ${\cal S}^\vee(P_{137}(U((9+i)z)-U((9-i)z)))=0$ identically. This is a fixed nonzero map on the stated original input after multiplication by the extra reference section.

## The section space and scalar

The degree is $137+N\gamma=219$. At the two-primary marks the valuation of $\gamma$ at $1+i$ is exactly one. Thus $[\gamma]$ sends both nonzero half periods other than $T_0=(0,0)$ to $T_0$, and sends $T_0$ to $O$. Equivalently write $\gamma=(1+i)\beta$ with $\beta$ odd and use $U((1+i)z)=U(z)^2t(z)$. The old multiplier of $t(\beta z)$ is the multiplier of $t(z)$, since the Gaussian action of $\beta$ on periods modulo 2 preserves the coordinate-sum character. The quotient $U(\beta z)/U^{41}$ has the original trivial extra characteristic. The resulting even section has exactly the R139 ternary multiplier. With $X=1/x^2=s^4$ the ratio
$$
 E_\gamma(X)=\frac{U(\gamma z)}{U(z)^{82}t(z)}
$$
is invariant under $i$ and lies in $K(X)$, $K=\mathbf Q(i)$. Its only possible pole is at $T_0$, of exact order 80. The denominator has simple zeros at the two other nonzero half periods, both cancelled by the numerator. Thus $E_\gamma$ is a polynomial of degree 20, with value 1 at the origin $X=0$.

The even $I^\vee$-invariant subspace of this degree-219 section space is the even part of the descent by $[\bar\delta]$. This is the degree-three space with the original characteristic. Its even part is the line of $P_3$, since each even section vanishes at all three nonzero half periods (R139). Its pullback is $C_0$. The group sum ${\cal S}^\vee$ has image in that line on even inputs. Its scalar at $O$ is $\sum_{t\in I^\vee}(F_\gamma/C_0)(t)$; the $t=O$ term is zero. The lifts above are the canonical odd Weyl lifts (the divisor, odd-order group law and reflection fix the character as in R139). The subsequent signed projection is the original R139 operator giving $P_{219}=\kappa\Theta C_0$; the original even multiplicity includes both the ternary and dyadic marks.

Here is an exact calculation of the two scalars. Put $D(X)=U(\bar\delta z)/U^{73}$, $L_X=-4X/(1-X)^2$, and $C(X)=D(X)(1-X)^{36}D(L_X)$. Then $C_0=U^{219}tC(X)$, so
$$
 \frac{F_\gamma}{C_0}(z)=\frac{A_{137}(X)E_\gamma(X)}{C(X)}.              \tag{2}
$$
In the algebra $K[X]/(X^{18}D(1/X))$ of $I^{\vee,\times}/\mu_4$ the denominator is invertible. Four times the regular trace of (2) is $6+16i=2\bar\delta$ for each $\gamma$. The accompanying script uses every published coefficient of $A_{137}$. It reconstructs $D,E_\gamma$ by the Hurwitz recurrences $r''=2-6r^2,\ (\log U)''=r,\ X=r^2,\ t^2=1-X$ with the original leading terms. Division by $U^{73}$, respectively $U^{82}t$, then determines the Gaussian polynomial by the coefficients of orders $4j$. Multiplication in the displayed degree-18 quotient and its regular trace give the scalar. No variable auxiliary-prime fitting is involved.

## The original full angular group ring and its first moment

Use the true $d=219$ auxiliary generator $T=T_{219}$ of R140 and $G=\mathbf F_Q^\times/\mu_4$. For all $a\ne0,\ s\in I^\times,\ t\in I^\vee$, let $Y=aT+s,\ Z=Y+t$ and define
$$
 K_\gamma(a,s,t)
       =P_{3,\rm ar}(\bar\delta Y)\,
            \frac{A_{137}(X(Z))E_\gamma(X(Z))}{C(X(Z))}.
$$
This uses only a pure or primitive mixed arithmetic reference value from R141 and a fixed rational evaluation. At $Z$ neither $U$ nor $t(z)$ has a zero or pole. Also $C_0(Z)$ does not vanish: $\bar\delta Z$ still has nonzero odd auxiliary part, whereas every zero of $P_3$ has order two. These remain valid at the allowed study primes. This order of evaluation avoids independently assigning phases to $P_{137,\rm ar}(Z)$ and $U_{\rm ar}(\gamma Z)$ at a point with both old 73-axes present.

For any choice of $a$, apply (1) first to the underlying rational ratio $P_{219}/B_0$ at $aT$. In the $s$-sum $B_0(aT+s)$ has arithmetic value $P_{3,\rm ar}(\delta aT)$, which cancels against the outside multiplier. The $C_0$ in $\mathcal T^\vee_t$ gives $P_{3,\rm ar}(\bar\delta Y)$ with the same arithmetic ratio rule, since $Y$ has only the single old axis. What remains at $Z$ is precisely (2). Consequently the coefficients and the original full angle satisfy
$$
 \Xi_{219}=\frac{\kappa}{2\bar\delta}
     \sum_{a,s,t}[a]\chi(s)K_\gamma(a,s,t),\qquad
 \mathbf H_{219,Q}=
 \frac{[i_Q/\delta_X]}{2 A_{219}^{\rm H} e s_Q\bar\pi}
            \Xi_{219}{\cal M}_3^\#,                                       \tag{3}
$$
with $A_{219}^{\rm H}=-1$ the R135 Hamilton scalar, $e=(Q/73)$, and the same horizontal sign, reference generator and involution as R140. In particular for every allowed $J:G\to\mathbf Z/m$,
$$
 J(\mathbf H_{219,Q})=
 \frac{\kappa\big((Q/3)\bar\pi-1\big)}
      {4\bar\delta A_{219}^{\rm H} e s_Q\bar\pi}
          \sum_{a,s,t}J(a)\chi(s)K_\gamma(a,s,t)\pmod m.                 \tag{4}
$$
The varying reference Euler numerator is retained, and the angular shift is removed only after using the actual zero augmentation of $\Xi_{219}$.

The original $137$ Hamilton measure takes two independent ray labels $a,b$ of its $P_{137}$ and $U$ factors and pushes them to $a/b$, up to its stated fixed shift. In (3) the two arguments occur on the same input $Z,\gamma Z$ in the ordered old projection. Already without the old translations $J(a/(\gamma a))$ is constant and $J(a)$ varies. Equations (3)–(4) identify a fixed stabilized reading of the $137$ section with the genuine $219$ angular row; a vanishing of the original $137$ quotient first moment alone does not supply that reading.
