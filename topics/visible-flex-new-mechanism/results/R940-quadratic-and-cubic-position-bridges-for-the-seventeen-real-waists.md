# Every single quadratic bridge misses one ppm on the seventeen waists, and a cubic passes

**Proved.** Keep the [actual seventeen positions](../notes/R940-varying-the-reference-and-the-normal-velocity-of-real-closed-disks-through-the-nearby-poses.md#seventeen-whole-maps-after-the-waist-repair) with their original middle metric. In each of the sixteen successive gaps, no single arc quadratic in the **physical positions** can give relative error at most $10^{-6}$ throughout, even with a completely free midpoint. This already follows from one waist tangent. A cubic construction on exactly the same intervals, with the same endpoints, gives at the waist a full two-direction relative Gram error less than $1.177\cdot10^{-8}$. We give the precise terms to control off the waist as well. This result supplies neither the outer-cap bound nor an obstruction to using more subintervals.

## The quadratic restriction

Use time coordinate $u\in[-1,1]$ in one interval. Test the angular derivative divided by $\sigma C$ on the equator. Call the two endpoint vectors $L-D,L+D$. Both have length one. Write $\delta$ for half the signed difference of normal angles, $c=\cos\delta>0$, $d=\sin\delta$, so $|L|=c$. A quadratic has derivative vector in this material direction
$$
                  L+uD+(1-u^2)A
$$
for some vector $A$. If its squared norm is within $\epsilon$ of one, $|A|\ge\sqrt{1-\epsilon}-c$. The average squared norm at $u=\pm1/\sqrt2$ is exactly
$$
             \tfrac12(1+|L+A|^2)-\tfrac14 |A|^2.
$$
Hence $|A|^2\le6\epsilon$. The data below give a point in each gap with $.07065<|\delta|<.131$. There $1-c\ge .07065^2/2-.07065^4/24>.0024946$. For $\epsilon=10^{-6}$ this gives $|A|>.0024936>\sqrt{6\epsilon}$. This excludes the full quadratic independently of how the Cartesian normal is chosen at intermediate times.

## A cubic retaining both positions

Use $T$ at the mean normal angle and its angle derivative $N$, the inward unit normal. The angular derivative in the same units is prescribed by
$$
          (1-(1-c)u^2)T+\big[du+\beta u(1-u^2)\big]N,
 \qquad \beta=\frac{(1-c)^2}{2d} .
$$
Use the smooth removable value at zero, equivalently $\beta=\frac12 d\tan^2(\delta/2)$. This agrees exactly at both ends. The squared length minus one is **exactly**
$$
                  \beta^2 u^2(1-u^2)^2 .
$$
For $|\delta|<.131$, $|\beta|\le .131^3/[8(1-.131^2/6)]$, so $4\beta^2/27<1.177\cdot10^{-8}$. These vector fields are antiperiodic under the material half-turn. Their primitives in $\phi$, multiplied by $\sigma C$ and given zero mean, are closed cubics in $u$ with the two mirrors. The primitives agree with the actual endpoint waist positions by central symmetry. Use the original common vertical derivative. Thus both other Gram entries are exact at the equator. The position itself can be extended by adding a smooth radial cutoff times the difference from the linear waist interpolation, constant one near the equator and zero near the poles, to the linear full-map interpolation. This proves compatibility with $C^2$ maps of the closed material sphere, with no assertion about immersion in the transition.

## Matrix equations for the entire disk

For full maps put $L=(F_++F_-)/2$, $D=(F_+-F_-)/2$, $A=M-L$ where $M$ is the physical midpoint. Use the cubic
$$
          F(u)=L+uD+(1-u^2)(A+uB).
$$
Let $G(X)=dX^tdX$, $S(X,Y)=\operatorname{sym}(dX^tdY)$ and $E_\pm=G(F_\pm)-g$, $E_M=G(M)-g$. Write $w=1-u^2$. Direct expansion gives
$$
\begin{aligned}
 G(F(u))-g={}& wE_M+u^2(E_++E_-)/2+u(E_+-E_-)/2\\
 &+u^2w\,[2S(D,B)-G(A)+wG(B)]\\
 &+2uw\,[S(D,A)+S(M,B)-u^2 S(A,B)].
\end{aligned}
$$
For fixed $M$ the two leading cancellations $2S(D,B)=G(A)$ and $S(M,B)=-S(D,A)$ are linear in the odd correction $B$. At the waist the cubic just constructed gives both cancellations in the angular direction and $S(A,B)=0$ there. This motivates solving for an actual odd field on the disk while keeping the exact angular law.

## Integer reproduction

Use [script](https://github.com/Rogerhu12/math-research-public/blob/eb0f8d5d9d1c2079766b7ba762477e2dd6704178/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/eb0f8d5d9d1c2079766b7ba762477e2dd6704178/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48932042987, archive 16600086573 SHA-256 fad7e5d01e0619bb986432f6276e5362b39d607fcd2115370d8d4a848a382ea7, pivot-3.npz, SHA-256 3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a. Read the exact turn vectors $w_i$ as in the [diagonal test](./R940-a-local-half-derivative-right-inverse-at-the-actual-crossing-waist-directions.md). For each successive pair let $a_j$ be the difference of their $j$th coefficients. Then
$$
             \delta(\phi)=\sum_{j=1}^{12} a_j\sin(2j\phi)/(4j).
$$
Sample $\phi=i/1024$, $0\le i\le1610$. The grid includes a point past $\pi/2$. The absolute derivative is at most $\sum |a_j|/2$. The columns are the maximizing grid index, the integer part of the computed maximum times $10^6$, and the integer part after adding $\sum|a_j|/4096$ before scaling.

|left position|index|grid|with distance allowance|
|---:|---:|---:|---:|
|0|176|130216|130968|
|2|276|86084|86662|
|4|384|74576|74961|
|6|443|70657|71061|
|9|535|124857|125482|
|11|550|120468|121059|
|14|668|123551|124125|
|16|752|120747|121318|

For reproduction use the following inside the diagonal test's function immediately after reading the dictionary of turns, only for the seventeen-position input.

```python
    S=1<<100
    ids=sorted(w)
    V=[]
    for i in range(1611):
        s=c=0
        t=S
        for k in range(51):
            if k%2: s+=t if k%4==1 else -t
            else: c+=t if k%4==0 else -t
            t=t*i//(512*(k+1))
        u,v=0,S
        row=[]
        for j in range(1,13):
            u,v=int(Q(u*c+v*s,S)),int(Q(v*c-u*s,S))
            row.append(u)
        V.append(row)
    for a,b in zip(ids,ids[1:]):
        z=[int((x-y)*S) for x,y in zip(w[b],w[a])]
        assert all(Q(t,S)==x-y for t,x,y in zip(z,w[b],w[a]))
        assert sum(map(abs,z))<4*S
        g=[abs(sum(int(Q(x*y,4*j*S)) for j,(x,y) in
                   enumerate(zip(z,row),1))) for row in V]
        h=max(g)
        print(a,g.index(h),h*10**6//S,(h+sum(map(abs,z))//4096)*10**6//S)
```

Each initial sine and cosine uses argument at most 3.145. The tail is bounded by $3.145^{51}/51!<10^{-39}$. The propagation of one unit truncation error in the positive Taylor recurrence summed over all later terms is at most $\exp(3.145)/S<24/S$. Hence each sine and cosine error is below $1300/S$. Multiplying the complex unit vector up to twelve times incurs norm error below $40000/S$, by the triangle inequality with factor $1+2000/S$ and per-product rounding below $2/S$. Since $\sum |a_j|<4$, the final absolute errors, including division rounding, are below $10^{-20}$. This proves the quoted strict bounds with room, using mirrors for the remainder of the angle and clock.