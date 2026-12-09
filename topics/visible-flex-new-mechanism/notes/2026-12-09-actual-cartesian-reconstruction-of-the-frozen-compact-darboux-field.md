# Reconstruction of the actual frozen compact Darboux field

Implementation brief only. Restore the actual K12,N224 file from 48402228538/art16334580345 and preserve beta=.09176558865438002. Recompute the reference height with m_beta and upper waist height1/40. No original reference diameter or tube certificate transfers.

```text
For one frozen positive-horizontal-metric height z=h+q u on g=Ey dy²+r²dθ², with mirror axis θ=0:
Pyy=ry²-2q hy uy-q²uy², Ptt=r²-q²ut², Pyt=-(hy+q uy)q ut, Δ=Pyy Ptt-Pyt².
b=sqrt(Ptt), aT=Pyt/b, aN=-sqrt(Δ)/b.
T=(cosα,sinα), N=(sinα,-cosα), Xθ=bT, Xy=aT T+aN N.
αθ=(b_y-aT_θ)/aN=-(r ry+zy ztt r²/Ptt)/sqrt(Δ).
α_y=(aT αθ-aN_θ)/b, but for reconstructed angle differentiate αθ and integrate, do not silently impose this compatibility.
At the mirror axis α(y,0)=π/2. To obtain the basepoint integrate in physical radius:
J_axis=1-q m s UY6 -q² s y6 UY6²/4, UY6=uy/y6.
UY6=Σ[7s^k V_k+y s^k V'_k-4k y4 s^(k-1)V_k]cos2kθ.
X_axis(r)=∫_0^r sqrt(J_axis(v))dv, Y_axis=0. This fixes the genuine common pole at X=Y=0.
Integrate αθ and bT in θ with their actual mean terms; retain the full 2π angular-return and position-return defects, never subtract them as a closure fix.
Stable derivative for reconstruction:
K=r ry+zy ztt s/Ptt,
Ky=ry²+r ryy+(zyy ztt+zy ztty)s/Ptt
 +zy ztt*(2r ry/Ptt-s Ptt_y/Ptt²).
Δy=Pyy_y Ptt+Pyy Ptt_y-2Pyt Pyt_y;
αθ_y=-Ky/sqrtΔ+K Δy/(2Δ^(3/2)).
Then α_y from θ-integral of αθ_y (axis derivative zero); actual Xy is axis derivative plus θ-integral of b_yT+bα_y(-N). Compare with aT T+aN N and audit all three Gram entries of this actual reconstructed position.
At y=0, J(θ)=1-7q m0 V(0,θ), b=1, and κwaist=αθ=1/sqrtJ. Its total turning must actually tend to2π.
A Fourier primitive can preserve actual mean via mean*θ plus sum c_n/(in)(e^(inθ)-1). Both angular and spatial mean defects must be reported. Imaginary roundoff should be discarded only for real-input Fourier outputs, never for a complex-step derivative.
No frozen β change, no re-solving of the nonlinear construction in the reconstruction audit.

```

Measure angular and positional returns without subtracting either to force closure. Include the exact waist and pole limits. Audit the actual reconstructed three Gram entries on a second grid. The conditional reflected phase paired-chord witness is |abs(z(y,0))-abs(z(y,pi/2))|, presently much smaller than the macro target. Source and exact input identities, failed steps and native artifacts must be preserved.
