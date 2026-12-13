# Positive optical coefficients of both resonances and the two meridian gains

**Proved.** Take the [joint second and fourth reference](./R940-two-independent-resonances-of-a-single-thick-rotational-reference-and-a-nonzero-quadratic-coupling.md) sufficiently close to its four-block limit, then take any fixed real nonzero $a,b$ in the [mixed construction](./R940-prescribing-all-resonant-waist-harmonics-at-once-on-genuine-closed-spheres.md). In the free-pole geometric problem at the actual solution with fixed metric and assignment allow the two auxiliary forcings and change the prescribed waist cosine coefficients by $(A,B_*)$. With the sign convention of the [optical proof](./R940-optical-variation-with-two-independent-parabolic-angles.md) we have
$$
       \mathcal D=2e(C_2 a A+C_4 b B_*)+o(|e|)(|A|+|B_*|),\qquad
       18.16<C_2<18.18,\qquad 192.85<C_4<192.86.                        \tag{1}
$$
Here $\mathcal D$ is minus the optical functional. Both coefficients are strictly positive. In particular the physical change in the meridian gain and the fixed optical test can be evaluated on the same reference.

## Diagonal form of the optical quadratic response

Use $x_-,x_+$ for the two simple turning stations, $B=f''/f$ for the profile, $G=1+(f')^2$, $D=f f'$. For $l=2,4$ put $Y=Y_l$ with the same waist normalization, $R=Y'/l$, and
$$
 \begin{aligned}
 &Z'=-D(B Y^2+R^2)/2,\qquad Z(0)=0,\\
 &w=\sqrt{-B},\quad \tau(x)=\int_{x_-}^x w,\qquad
       L=-G(wY-iR)e^{il\tau},\quad J(x)=\int_{x_-}^x L,\quad X+iI=J(x_+).
 \end{aligned}
$$
The second line is on the negative annulus. Then
$$
 \begin{split}
 H_l&=\int_{x_-}^{x_+}
          \{wG(GY^2/2-Z)-(l/2)\Im(L\bar J)\}\,dx,\\
 C_l&=H_l-\tfrac l2(XI+X^2\cot(2l\gamma)).                              \tag{2}
 \end{split}
$$
We justify using the formula separately for each frequency even though each physical shot may excite the other forcing. Write $a_l$ for $a,b$ and $d_l$ for $A,B_*$. In the actual solution the fields have first terms (1) of the mixed construction. In the unit shots, continuity of the normalized augmented inverse gives the same expansion with $e a_l$ replaced by $d_l$ and errors $o(1)$ in the fields. All forcings are outside the negative annulus and only in the second equation. For the mean of the first field variation $P$, integration from the regular pole as in (2) of the optical proof gives
$$
                    \langle P\rangle=2e\sum_l a_l d_l Z_l+o(|e|).
$$
In fact all mixed-frequency products vanish under angular averaging. For each $l$ the mean primitive has the displayed zero initial constant. One can see this directly for each homogeneous mode by differentiating
$$
              ((f')^2Y^2-2ff'Y Y'+f^2(Y')^2/l^2)/(4(l^2-1)).
$$
Its derivative is $-D(BY^2+(Y'/l)^2)/2$ and it vanishes at zero and at the pole. To verify the derivative one uses $Y''=l^2 B Y$ and $f''=Bf$. The unchanged polar rate and smooth dependence of the leading radial factor give the same integrable tail estimates for the first-order product as in the optical proof. The order-$e$ profile change on the outer positive strip enters these products only in higher order.

The positive characteristic in material variables still has velocity $(w-GV)/(1+GU)$ for the actual profile. Throughout the negative interval the profile changes only by $O(e^2)$ since the first-order tuning is beyond it. The first-order displacements at an intermediate $x$ are the sums of $\Re(J_l(x)e^{il\theta})$ with the respective amplitude multipliers $e a_l,d_l$. The fixed-angle part of the velocity differential gives the first term of $H_l$ after averaging and dividing by $2e a_l d_l$ on each diagonal product. For the two path-composition terms the angular derivative now gives $il$. Each contributes $-e a_l d_l(l/2)\Im(L_l\bar J_l)$ before the division. This proves the $H_l$ terms.

The two first-order inverse endpoint assignments are sums of sines. At frequency $l$ with unit amplitude their coefficients on the outgoing and incoming sides, respectively, are
$$
           s_+=-X/\sin(2l\gamma),\qquad s_-=s_+\cos(2l\gamma)-I
$$
by the exact translation identity. Multiplying the two density factors into the shot derivative adds
$e a_l d_l(l/2)[s_-X+s_+(X\cos(2l\gamma)+I\sin(2l\gamma))]$.
This proves (2) and (1) without any mixed term.

## Enclosures at the reference

Use [the two-frequency interval script](../scripts/r940_enclose_two_optical_projections_and_both_meridian_gains.js) with Node. The successive finite blocks have $B=(9/5)^2,-(8/5)^2,-\beta^2$ and lengths $1/2,T_1/(8/5), (2\gamma-T_1)/\beta$ with $T_1=11/40$, $\gamma=\pi\sqrt{2/75}$. Use the positive root in (2) of the joint reference, denoted here by $\beta$ to distinguish it from the mode amplitude. Its proved bounds $.400087709<\beta<.400087710$ are widened outwards in the code.

Use the ten Taylor recurrences of the optical proof separately with $Y'=lR$, $R'=l B Y$, the angle $l\tau$ and the cross term in (2). There are 256 equal steps on each normalized block. At every step the script enlarges the proposed enclosure until the strict first-exit inclusion for all ten entries holds, failing if this is not achieved. It takes initial Taylor terms through order ten with an order-eleven remainder evaluated on that box. All elementary interval operations, root bracketing and the Machin formula use the bounds proved in the optical calculation. Results in the block limit are

| $l$ | $H_l$ | $X$ | $I$ | $C_l$ |
|---|---|---|---|---|
| 2 | $(17.922798,17.922801)$ | $(-6.743440,-6.743439)$ | $(-3.485259,-3.485258)$ | $(18.16863,18.16865)$ |
| 4 | $(475.53088,475.53103)$ | $(-14.572327,-14.572325)$ | $(.447403,.447406)$ | $(192.8534,192.8539)$ |

For later use define $P$ at fraction $165/256$ of the first negative block and $Q$ at fraction $44/256$ of the next. For the radius and height pair
$$
           M_l=(Y_l/((l^2-1)f),\ f'Y_l/((l^2-1)f)-Y_l'/(l^2(l^2-1)))
$$
of the [meridian calculation](./R940-a-monotone-quantity-for-the-meridian-gain-and-the-price-at-the-pole.md) the same enclosures give

| station | frequency | radius coefficient | height coefficient |
|---|---|---|---|
| $P$ | 2 | $(.83902325,.83902327)$ | $(.64665965,.64665967)$ |
| $P$ | 4 | $(1.12716460,1.12716462)$ | $(1.49593334,1.49593336)$ |
| $Q$ | 2 | $(.88704856,.88704857)$ | $(.70504806,.70504807)$ |

Thus the smoothed reference may be fixed with (1) and
$$
 2|M_2(Q)|>2.2661,\quad 2|M_4(P)|>3.74605,\quad
       \sqrt2\, M_2(P)\cdot M_4(P)/|M_4(P)|>1.4443.                     \tag{3}
$$
Indeed all needed first-order pairs and the integrals in (2) converge by bounded $L^1$ convergence on compact intervals and the half-power modulus for the square root. Positions of the two interior stations can be kept fixed or moved by $o(1)$. This uses the arbitrarily close joint-resonance preparations of the reference proof, including the small gap and low-mode corrections. 
