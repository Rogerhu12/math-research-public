# Two terminal data of the shared polar radius on the returned meridians

[Official run 47361492162](https://github.com/Rogerhu12/math-research-public/actions/runs/47361492162) restored the radius and its derivative while keeping the two real meridian curves of run 47360039655. The pole height is $H=1.4170125348966192$, the common physical meridian length is $R=1.7535184666163277$, and the rolling radius is $r=0.29295095348083805$.

The relative-arclength windows are $[.12,.31]$ and $[.35,.55]$. In each window use the local coordinate $t$ and $\chi=64t^3(1-t)^3$, continued by zero. The changed multiplier is $w+w(1-w)(a\chi_1+b\chi_2)$. Three independent fourth-order integrations gave the following numerical roots.

| Radial cells | $a$ | $b$ | Largest terminal error |
|---:|---:|---:|---:|
| 3,079 | .00009171034226 | −.00085786338668 | $7.64\,10^{-17}$ |
| 7,919 | .00009173645310 | −.00085681563710 | $4.17\,10^{-17}$ |
| 18,041 | .00009154404465 | −.00085665558645 | $6.94\,10^{-17}$ |

The separate 10,697-midpoint read of the last parameters gave physical endpoint discrepancies $8.04\,10^{-9}$ and $1.46\,10^{-9}$. The held meridians had equal length and spatial endpoint residual at most $4.45\,10^{-16}$. Their largest transverse principal curvatures were 3.408117 and 3.409388 against $1/r=3.413541$. The sampled four quarter-circle excesses were −.08164867, −.01517462, −.00001993286 and −.00641557. The signed normal-ball maxima were $-4.40\,10^{-8}$ and $-6.49\,10^{-7}$. Twice the largest sampled radius was 2.927332795. These quantities are measurements of the stored meridians and retained hard points. A full angular disk and a continuous reach certificate remain open.

The original 16,384-mode ruled-shoulder data were evaluated at 32,768 and 49,152 shifted native angles for each of $s=0,.004,.008,.0087$. The largest sampled principal curvature was 3.39103628. For a quarter orbit and its reflected partners the eight-point optimal Euclidean registration gives squared separation $|A_h|^2+|B_h|^2-2|A_h\mathbin{\times} B_h|+(|A_z|-|B_z|)^2$. The largest observed shoulder lower bound from these orbits was .72726305. The largest mirror-only bound was .72428473. The full material amplitude and the complete shoulder tube at this larger radius still require separate estimates.

The two parent histories contained nine accepted proposals out of eleven and eight accepted proposals out of nine recorded directions respectively. The final direction in the second history lacks retained coordinates. This calculation restored the common radius on the first pair.

Job 145139921666, trigger `35770201e6ca0f220c7bddb7235780d30c2650ab`, source `c332197e3cef0bc0cd1bcc4a11c5522d19048d9a`, configuration `1e6ceaf2bc0ca54b6ae71c1852946bd3b59c6156`, workflow `c621bd291c650dfd544a16749d64b197a043fc6e`. The 11,894-byte summary has SHA-256 `17068dab0ea227242b495de2e1c3524e5e9685b81f4d1a05e0eb94f3064ed437`. The 4,798-byte definition `registered-joint-polar-clock-restored-in-two-interior-curvature-windows.npz` has SHA-256 `d41f40c6ab3d42a1d6256aed53203a5279f71762fe40559adc6b3458b3f22acd`. The two retained fields have SHA-256 `a46ef1607f1bcb38e1751eb8ea63798fd1993670d430c53d370b6776605c4674` and `43eeff40721934237446960ec7296e22f8aad023aeb55579efa7d30bf3de2db7`. Archive 15855116208 has 101,621 bytes and SHA-256 `8d6fe9e709ffec57938470776138e0c9134a16f8da2974ffdea465e695361e86`. The recorded inner and enclosing times were 3.645900739 and 4.426816426 seconds.
