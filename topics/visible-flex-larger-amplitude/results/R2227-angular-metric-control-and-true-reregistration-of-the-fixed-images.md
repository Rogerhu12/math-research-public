# R2219/R2227. Angular metric control and true re-registration of the fixed images

The actual R2151 initial metric has $\sup\|\partial_q g_*\|_{\rm op}/m<150.947055$ on the shoulder and $<51.858210$ on the polar disk, where $m=.22777^2,.86250^2$ respectively in the R2159 regular frames. This controls any smooth longitude re-registration $\psi(s,q)=(s,q+\eta(s,q))$. Put $a=\sup|\eta|$, $d=\sup\sqrt{\eta_q^2+\eta_x^2}$ on the shoulder and replace $\eta_x$ by $r\eta_r$ on the disk. Then
$$
\|\psi^*g_*-g_*\|_{g_*}\le A a+(M/m)(2d+d^2),
$$
with $A$ the corresponding displayed constant and $M=1.554^2,3.084^2$. Indeed the coordinate change has tangent matrix $I+T$, $\|T\|\le d$. Compare $g_*(s,q+\eta)$ to $g_*(s,q)$ and expand the two tangent factors.

**Initial metric proof.** In the original R2118 initial tangent matrix $P$ subtract the generator $\Omega(x,y,z)=(-y,x,0)$ from its longitude derivative as $P_q-\Omega P$. For each original Fourier position triple $(X_m,Y_m,Z_m)$ the coefficient absolute values of this difference are controlled by $|Y_m-mX_m|,|mY_m-X_m|,|mZ_m|$, applied to radial derivatives in the radial column and multiplied by $m$ in the angular column. On each native interval take maxima of the quintic Hermite Bernstein controls or their radial derivative controls, then sum over $m$ before taking the Frobenius bound. For the first disk interval use $B_i^5(z)/z=5B_{i-1}^4(z)/i$ for $i>0$ on the nonconstant modes; elsewhere divide by the left radius. The exact rational computation, including the seam jets, gives $2.348840101,5.641082151$ for the old difference. The fine tangent correction has uniform norm $E<.002372074,.008519443$ by R2159 and angular degree at most 71. Bernstein's inequality gives an additional $72E$. For the fine matrix $P_*$ the skew part cancels identically in $\partial_q(P_*^TP_*)$, yielding the stated constants.

**Physical movies.** On R2195's actual images fit compact radial cubics times $\sin(2mq)$ at $(24,12),(48,24),(96,48)$ radial/angular resolutions. The first construction integrates the discrepancy in normalized latitude speed. The second fits all three linearized Gram rows. The registration is even across the waist, fixes neighborhoods of the pole and seam, and is a $C^2$ diffeomorphism: the acceptance bound above forces $|\eta_q|<1$. Coefficients are continuous in time and vanish initially. The $50\cdot10^{-9}$ angle cap and $R<2$ from R2175 cost less than $3.1\cdot10^{-7}$ in material displacement. Reach and the rigid-motion-quotient image discrepancy are preserved exactly. Combining the displayed estimate with the actual R2150/R2171 spectral weight and R2195 Fourier bounds gives full Gram error $<.998$ ppm.

On the same 48 times and independent $(241,171,173,.683)$ material grid, the initial $1.635641229$ ppb peak at $5/256$ becomes $1.633156613$ for the coarse arclength rule and $1.635617648$ for the coarse three-row rule. Both finer rules retain the original overall peak. At $15/32$ the fine arclength rule lowers $1.091111857$ to $1.011882907$ ppb. These tested markings do not give convergence to $.01$ ppb.

[Arclength source](https://github.com/Rogerhu12/math-research-public/blob/f9aa264d99db808c33cb30e5098826fa94b6238f/.github/workflows/larger-6b811939-continuous-latitude-registration.yml) · [Run 48899775559](https://github.com/Rogerhu12/math-research-public/actions/runs/48899775559) · [Three-row fit and exact static certificate](https://github.com/Rogerhu12/math-research-public/blob/1d5ff993787a061f94c6e0dbdb7b243ee446a5a7/.github/workflows/larger-6b811939-angular-metric-and-full-registration.yml) · [Run 48900371259](https://github.com/Rogerhu12/math-research-public/actions/runs/48900371259). JSON SHA-256 by section, arclength then three-row.

```
8ac7bf712267875d787873331abc1c1cdfab2965b3fb1cd2db24bcba5d759547 eeca6e795962732f523537529ba80f0a2ac6fb35484b7a9ce3909232a9b66ad0
c1aac43f769fe1a91e206f5b6ee32fd2da259d0d8c63e3e1688d6c8407eb60b6 dd15848e402459ddf8de7515468882e30e64d222ab1755e34715cb413dcc8f04
7cdc84457a735a0d1cb9f39250331f846790c0c249decc0fc13e56ac2d4aeeae 2ab6a89d14919d1a5c614015069b14c3d49b34789b49883ab53344b724163add
2ef51915e8c5bb820f4d1cebc29c971abf3e92fb1c4776a31a59bfc1f5e01b42 08eb00de5071a4c55dad62fb2fd15eefa774000103d5c0d0f65d9cb7686636f1
fed75a254944fe98cb0af22fcd96ab13bb38de47863e7943fd77c4a28b53cf07 1fe6b27409a6f49fdcb9b6745e337f4916d0b2e3ef5e3b826e3ec005a37021ec
9ed283e464a4e5c804f4fba7fcc7f19d145d123344da74c0c16b03b90158fae5 8512822a1f4733de6359e45b2b39b76b3b1341663d5ceb83a2184efef9f7119e
9e331303a53dde5e64f5bd8a30c544fb833d3b859b5586526d6097f0affae819 82e6e76ebdbfde5a57da056b1ca986b0afe0f63a9fc141acc1f7f800f795b7fd
de56e9b95ff4d6fdbec9fc196acbe23c9815dcee3da05eb0cd717168cd94d0af 14367d736fd2e373f2af84d7e4b8475139393456b64417b6b2369c8ff40f0254
```
