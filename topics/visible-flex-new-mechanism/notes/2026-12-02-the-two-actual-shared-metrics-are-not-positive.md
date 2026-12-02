# 实际共同连接的两候选 G 均非正定；保留真实场后换保正设计

[首实际共同Γ/G/LC 46983700859 / job143831506589](https://github.com/Rogerhu12/math-research-public/actions/runs/46983700859) 已完成。checkout572c5e726f54a62f04d0961f8d561ab7ce63b0bb，入口SHA256438d455f1d32b312ce82541a8b8ac5ed4d6864551db964f80f5769f5c0763135。使用实际非空affine源5579a531e05e4949f7216bd0d2249b800e783e79f1fbdbe60201e433310936ae，没有把空输入当闭合。

| 不同候选设计 | 实际存节点 min eigenvalue | max eigenvalue | LC行为 |
|---|---:|---:|---|
| J4 | −0.05711393783318518 | 1.1551937312559972 | 拒绝；curvature checkpoint为空 |
| J8 | −0.011769249373282498 | 1.2485475288887218 | 拒绝；curvature checkpoint为空 |

这些是真实保存节点上的浮点读数，不能将任一候选称为合法全材料度量，更不能将没有执行的LC当通过。J4/J8是不同g的设计，未构成同一个固定g的精化。

原affine参考位置在t=1的三Gram读数为[.004778178544030421,.0030564620802969004,.0054402376275978145]、材料位移下/D=.011173072305284039、采样局部半径.20712017056511228。它们仍属于原affine参考，不是本次新共同度量的实际等距族或全域reach。

| 已存真状态 | 字节 | SHA256 |
|---|---:|---|
| t3-material-chart.npz | 9301632 | 9b1e23329fff1fd6af1d10fa907df4c4c49a1342c77659d8dc0b43d7949ca435 |
| t3-connection.npz | 32562394 | 97957f940cef7b44fedaaf6e8a57b964e2dbae3e669e3d2a4c5bbbd4c7acfc2c |
| t3-metric-4.npz | 4120463 | a983cea3b7b6927ebf28ebbe392825240e5dd85775d20c104907a5b4ac772181 |
| t3-metric-8.npz | 4142037 | 944fac92ac2387a95c00db883cef8464f2f1fad58de787a29c9e893dd92539a4 |

下一设计复用这些Γ、图及J8起点，以非负Bernstein partition和矩阵控制保证全S²正性，再验证最终舍入后的实际表示，随后冻结g。不重求原affine/Γ，也不把修改初g冒作原g收敛。

summary15859B/f071170c135e41de9ed72aeaab9ad3d4e7b34ecb96b0ecee3a0fd1ba278f70ab；artifact15667172983/64954351B，ZIP9619d5dbd06db3f58fe7d3d14f17559a3ddef6b27b1819ea324e1a11f3920c12。入口外7967071697ns包含内5013287850ns。root已官方复读，未下载大binary到Git。
