# Five new bounded meridian pairs close their physical endpoints on one prescribed radius per pair

The best independently measured four-column quarter-frame excess fell from 1.83095 to 0.16655. Both endpoint coordinate errors were below $7.3\times10^{-10}$ for that pair. Its two-column and Spin excesses remain positive in the same interior interval. These meridians do not yet give a completed polar surface.

## Construction

The old 7509-byte file supplied the two physical rim positions, headings and transverse curvatures. We generated new radial accelerations and new meridians. Each acceleration $\mu=-P''$ is the sum of two regular end terms, a positive interior floor and one or two compact symmetric densities. Their masses and centroids give $P(R)=P_j$ and $P'(R)=-v_j$. The meridian turning rates range between $K/B$ and $B$. On the polar collar the two prescribed rates have product $K$. On the rim collar each rate equals $K/\ell_i$. The terminal values of the transverse curvature therefore agree with the saved boundary.

For each meridian the two monotone turning families first attain the component of the displacement perpendicular to the mean endpoint heading. A second scalar root then attains the component parallel to that heading. Averaging the switching positions with a positive beta density gives smooth candidate turn-rate fields with the same bounds. The averaging width $4\epsilon z(1-z)$ vanishes at both extreme parameter values, so each interpolated family has identical lower and upper endpoint envelopes. [Two-coordinate reachability](../results/R938-two-monotone-heading-families-give-the-entire-plane-of-reachable-polar-meridian-endpoints-at-a-variable-curvature-budget.md)

Of 328 radii admitted to the working window test, 13 had positive endpoint room for both meridians. Five distinct choices were taken through both physical root solves and two independent quadrature layouts. The optional search after an empty working window did not run.

| Pair | $H$ | $R$ | Common coordinate room | Largest endpoint error, finer layout | Finer four-column excess | Peak $s$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1.245 | 1.559434225 | 0.00673663 | 8.8808e-10 | 0.94959222 | 0.81403018 |
| 1 | 1.245 | 1.559434225 | 0.00334252 | 7.2352e-10 | 0.16654681 | 0.78647833 |
| 2 | 1.225 | 1.541192961 | 0.00269985 | 6.3223e-10 | 1.43529966 | 0.82084591 |
| 3 | 1.225 | 1.541192961 | 0.00114354 | 2.0691e-10 | 0.53369018 | 0.80450817 |
| 4 | 1.245 | 1.572691832 | 0.00087841 | 1.5774e-9 | 1.45450114 | 0.82095069 |

Pair 1 has $B=4.011064257028112$, a single central density of half-width $0.13R$, shoulder fraction 0.78 and $\max K=5.27883717$. Its two meridional curvature maxima were 3.82641375 and 3.99606399. Both transverse curvature maxima were 4.01106426. The two independent four-column excesses were 0.16651932 and 0.16654681. The finer test also gave chord excess $-0.08480085$, two-column excess 0.16396128 and Spin excess 0.13007618. All four rim-only excesses were negative, the largest being $-0.08619543$. These are measurements of the same saved finite functions. The working roots were held fixed on both finer integrations. Other radii and other meridians at the same radius remain open.

## Records

Run 47347085620, job 145089490565, trigger `58108a346405fb6b066f30ab8ee5ef48c525efb6`. The core, entry, configuration and workflow Git blobs are `e503ae24f25dccef28f694eda872f15a41074b8d`, `e8e7cbfbfa6e8e35d32332c15d7847dd42fa0441`, `8e91a1bc7bf8f146327899b6bee739fc75a780cb` and `87d5b010db8ca97f5c31c1c0b2ee53e23e8512ae`. The source endpoint object has SHA-256 `5a7c8f9fcfcdad9506eed5ce4f5596dbdcbe672666fbcf501fc74741a7c2ca2b`.

| Pair | Definition SHA-256 | First held field SHA-256 | Second held field SHA-256 |
| --- | --- | --- | --- |
| 0 | `216dfa75e733ab8b2d563da251b67128a06fc05d7c95e5fbed143f922031732c` | `37fff22665eaaa96682a462b7f0efb8c5dae5f75a2f63e564d890d21ae5e740f` | `84feafa849a4b7b785363fd1b9d3893aa88b49e870564ca5951efd88a14b1c66` |
| 1 | `299da91150c8fe8aa32ac4254ec16aad429c2d97edaebbb3f811d489c7c5be80` | `42eb6453a2d8fd49c97e14be006fb197504b196a1a976659eab5ad610f72e5c7` | `e597d04f94cce6716e6d1117c31ea2711b696fb49147fa2f6a80fdf34fe3ef50` |
| 2 | `b8002813a84c880675b87dd502044eca3fb317d435d0a6f7e0e90669b6894863` | `c2133f7677bdb914794388de8fb6d347850a6f0c89dfd1485d8e50784e6b65c0` | `38d2e0264b56ea1f16637d340fa0f96b7bd3dceb65509ad876a3a2be09973436` |
| 3 | `7c610622c8d8188e5a03690a1234696f6a60f5be7b8fd7430b1536316c0ec6e4` | `0d276094a3bbe776aedf9c8273edd78b9005cc44f08d205d40d6f608fdcb8021` | `2de2ffe97baaf93c6d7e6e046d0b63b02c1d37af30071f5ab7960ec58298157d` |
| 4 | `20da5f3f539793bf03c5bf6e69779684a6b87c60806dae8077d11e7cd508865f` | `db04787933e170cfa4a0d6091b83c1303edae59cd956bc39cb2ab0042f3492b2` | `6189bae2eb24ae13990f8432691d5b41b0d25858bb44a77d6162b6e85be02f8e` |

Artifact 15845364933 is 519381 bytes with SHA-256 `6868055e65ebee0181e93b2ef5ba7545d1b6c40cf74f336f0c7ce0cf24f988c2`. The 186406-byte summary has SHA-256 `5919e9cac3a49a15d55fc87caa9cdc41c5b640055ccde4c6a23f77aab6a450c3`. The outer wall time was 5.950560426 s, including imports and 5.108384021 s of inner computation. The run restored no previous meridian fits or radius optimizations.
