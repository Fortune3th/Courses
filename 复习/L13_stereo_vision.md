# 双目立体视觉

> 采用常见的**校正后平行双目**坐标约定。有的图使用相反的水平轴或视差符号，计算时须保持约定一致。

## 1. 深度感知（Depth Perception）

### 定义与困难

三维场景经相机投影为二维图像，投影过程会丢失深度。对于针孔相机，位于同一条光心射线上的不同三维点，可投影到同一个像素，因此**单幅图像不能仅凭投影坐标唯一恢复三维点**。

单目深度线索包括透视、遮挡、相对大小、纹理梯度和空气透视等。它们可辅助判断远近，但通常不能仅依靠这些线索获得精确的度量深度。

- **Absolute Depth**：相机与物体之间的实际距离或在相机坐标系下的深度。
- **Relative Depth**：场景中不同物体的相对远近或深度比例关系。

## 2. 针孔相机模型（Pinhole Camera Model）

### 投影公式

以相机光心为原点、光轴为正 $Z$ 轴，空间点为 $P=(X,Y,Z)$。采用光心前方的**虚拟成像平面**，由相似三角形：

$$
\frac{x}{f}=\frac{X}{Z},\qquad \frac{y}{f}=\frac{Y}{Z}
$$

从物理成像平面坐标换算为像素坐标，并计入主点偏移，得到：

$$
\boxed{u=f_x\frac{X}{Z}+c_x,\qquad v=f_y\frac{Y}{Z}+c_y}
$$

- $(X,Y,Z)$：三维点在相机坐标系中的坐标；$Z$ 是光轴方向的深度。
- $(u,v)$：像素坐标。
- $f_x,f_y$：以像素为单位的水平和垂直焦距。
- $(c_x,c_y)$：主点的像素坐标。

若已知深度 $Z$，则可反投影为：

$$
X=\frac{(u-c_x)Z}{f_x},\qquad Y=\frac{(v-c_y)Z}{f_y}.
$$

以上假定零斜切（skew），且忽略或已校正镜头畸变。课件主要通过针孔投影示意图讲解深度丢失；包含像素焦距与主点的式子是对其标准化展开。

## 3. 双目立体视觉（Stereo Vision）

### 基本原理与流程

两个不同位置的相机观测同一个三维点，会得到不同的投影位置。已知两相机的内参、相对位置与朝向，并找到左右图像中同一三维点的对应像素，就可以通过 **Triangulation（三角测量）** 恢复三维位置。

典型流程：

```text
Camera Calibration（标定）
          ↓
Image Capture（采集左右图像）
          ↓
Stereo Rectification（立体校正）
          ↓
Stereo Matching（寻找对应点）
          ↓
Disparity Map（视差图）
          ↓
Triangulation / Depth Recovery（深度恢复）
          ↓
Post-processing / 3D Construction（后处理与三维重建）
```

课件列出的总体流程还包含 Feature Extraction（特征提取）；立体校正是其后续专门讨论的重要预处理步骤。

### 视差与深度关系（重点）

考虑已标定、已校正、光轴平行的双目系统，设：

- $B$：左右相机光心间距离（Baseline，基线）；
- $f$：以像素为单位的共同水平焦距；
- $Z$：三维点在相机坐标系中的深度；
- $u_L,u_R$：三维点在左右图像中的水平像素坐标；
- $d=u_L-u_R$：视差（Disparity），假设左右校正图像的主点水平坐标相同。

以左相机光心为坐标原点，右相机沿水平轴位移 $B$，由针孔投影：

$$
u_L=f\frac{X}{Z}+c_x,\qquad
u_R=f\frac{X-B}{Z}+c_x.
$$

两式相减：

$$
d=u_L-u_R=\frac{fX}{Z}-\frac{f(X-B)}{Z}=\frac{fB}{Z}.
$$

所以：

$$
\boxed{Z=\frac{fB}{d}}
$$

**结论**：在相同相机配置下，视差越大，目标越近；视差越小，目标越远。若左右图像校正后的主点不同，应先考虑主点偏移，不能直接套用未经修正的式子。

### 深度误差

从 $Z=fB/d$ 对 $d$ 求导：

$$
\frac{\mathrm dZ}{\mathrm dd}=-\frac{fB}{d^2}=-\frac{Z^2}{fB}.
$$

当视差误差 $\Delta d$ 较小时：

$$
\boxed{\Delta Z\approx-\frac{Z^2}{fB}\Delta d}
$$

因此，在相同的视差误差下，**距离越远，深度误差的绝对值通常越大**；增加基线或焦距可改善一定距离范围内的深度分辨能力，但会受到视场、遮挡及相机配置限制。

课件还介绍了光轴会聚的双目几何，此时需要考虑相机夹角与各自投影方向，不能直接使用未经校正的平行双目公式。

## 4. 极线几何（Epipolar Geometry）

### 基本概念

- **Baseline（基线）**：连接左右相机光心的直线。
- **Epipolar Plane（极平面）**：由两个光心与一个场景三维点确定的平面（非退化情况）。
- **Epipolar Line（极线）**：极平面与相应图像平面的交线。
- **Epipole（极点）**：基线与相应图像平面的交点；也可能是无穷远点。

同一张图像中的所有极线经过该图像的极点。**Epipolar Constraint（极线约束）**意味着：给定左图像一个点，右图像的对应点必须落在对应极线上，从而将二维搜索减少为一维搜索。

常用齐次坐标表达为：

$$
\boxed{\tilde{\mathbf p}_R^{\mathsf T}\mathbf F\tilde{\mathbf p}_L=0}
$$

其中 $\tilde{\mathbf p}_L,\tilde{\mathbf p}_R$ 为左右图像点的齐次像素坐标，$\mathbf F$ 是 Fundamental Matrix（基础矩阵）。该矩阵表达式属于极线约束的标准数学写法；**课件主要采用几何图示说明极线约束，未系统推导 $\mathbf F$**。

### Stereo Rectification（立体校正）

一般双目相机的极线未必水平。立体校正通过对左右图像分别进行几何变换，使对应极线变为水平、行对齐：

$$
\tilde{\mathbf p}'_L\sim\mathbf H_L\tilde{\mathbf p}_L,
\qquad
\tilde{\mathbf p}'_R\sim\mathbf H_R\tilde{\mathbf p}_R.
$$

其中 $\mathbf H_L,\mathbf H_R$ 是分别作用于两幅图像的 $3\times3$ 单应变换，$\sim$ 表示齐次坐标在尺度意义下相等。校正后理想对应点满足：

$$
\boxed{v'_L=v'_R}
$$

因此只需沿同一图像行寻找对应点。课件所说的 **“Put the Epipole at Infinity”** 是指在校正后的投影几何中，极点位于水平无穷远方向，极线因而互相平行。

## 5. 立体匹配（Stereo Matching）

### 定义与难点

立体匹配是寻找左右图像中源于同一三维点的像素对应关系，之后计算视差图 $D(x,y)$。

主要困难：图像噪声、反射与非 Lambertian 表面、透视缩短、视角造成的外观变化、低纹理、重复纹理、透明物体、遮挡与深度不连续。

课件概述的匹配约束包括：唯一性、连续性/平滑性、特征相容性、顺序一致性、左右对应一致性、视差范围限制和极线约束。这些约束有适用条件，尤其遮挡与深度边界会破坏简单的唯一或连续假设。

### 稠密与稀疏匹配

| 类型 | 主要方式 | 通常的输出 |
|---|---|---|
| Correlation-based / Region-based | 沿极线比较局部窗口的亮度或纹理 | 稠密对应与视差 |
| Feature-based | 检测特征点、描述并匹配 | 稀疏对应 |

### Window Matching（窗口匹配）

直接比较单个像素容易产生歧义，因此对像素周围的窗口计算匹配代价。设 $I_L,I_R$ 分别为左右图像，$(x,y)$ 是左图像中的像素，$W$ 是窗口内相对偏移 $(i,j)$ 的集合，候选视差为 $d$。

**SSD（Sum of Squared Differences）**：

$$
C_{\mathrm{SSD}}(x,y,d)=\sum_{(i,j)\in W}
\left[I_L(x+i,y+j)-I_R(x-d+i,y+j)\right]^2.
$$

选择最小代价：

$$
\boxed{D(x,y)=\arg\min_d C_{\mathrm{SSD}}(x,y,d)}
$$

**SAD（Sum of Absolute Differences）**：

$$
C_{\mathrm{SAD}}(x,y,d)=\sum_{(i,j)\in W}
\left|I_L(x+i,y+j)-I_R(x-d+i,y+j)\right|.
$$

**NCC（Normalized Cross-Correlation）**：把两个窗口展平为 $N$ 维亮度向量 $a,b$，其均值为 $\bar a,\bar b$：

$$
\operatorname{NCC}(a,b)=\frac{
\sum_{k=1}^{N}(a_k-\bar a)(b_k-\bar b)
}{
\sqrt{\sum_{k=1}^{N}(a_k-\bar a)^2}\,
\sqrt{\sum_{k=1}^{N}(b_k-\bar b)^2}
}.
$$

NCC **越大**表示相关程度越高，SSD、SAD **越小**表示差异越小。NCC 对窗口内统一的亮度偏移和正比例缩放相对更稳健，但在纹理不足、强反射及严重视角变化时仍可能失效。

### 窗口大小的权衡

- **小窗口**：保留物体边界细节，但对噪声与纹理不足更敏感。
- **大窗口**：局部统计更稳定，但可能跨越深度边界，造成过度平滑。
- **Adaptive Window**：根据局部图像、视差变化自适应调整窗口的大小或形状。

## 6. 基于能量最小化的视差估计

仅对每个像素独立最小化匹配代价，容易产生噪声或错误视差。课件引入全局能量模型，联合考虑**匹配误差**与**邻域平滑性**。

$$
\boxed{E(D)=\alpha E_{\mathrm{data}}(D)+\beta E_{\mathrm{smooth}}(D)}
$$

其中 $\alpha,\beta$ 为权重，$D$ 为完整视差图。

**数据项**（课件以窗口平方误差表示；采用 $x-d$ 的视差约定）：

$$
E_{\mathrm{data}}(D)=\sum_{p\in\Omega}
\left\|W_L(p)-W_R(p-(D(p),0))\right\|_2^2.
$$

这里 $p$ 为像素坐标，$\Omega$ 为参与优化的像素集合，$W_L,W_R$ 为左右匹配窗口。

**平滑项**：

$$
E_{\mathrm{smooth}}(D)=\sum_{(p,q)\in\mathcal N}\rho\bigl(D(p)-D(q)\bigr),
$$

其中 $\mathcal N$ 是相邻像素对，$\rho$ 是视差变化惩罚函数。

最终求：

$$
\boxed{D^*=\arg\min_D E(D)}
$$

### MAP（Maximum A Posteriori）解释

利用 Bayes 定理：

$$
p(D\mid I_L,I_R)\propto p(I_L,I_R\mid D)\,p(D).
$$

对后验取负对数：

$$
-\log p(D\mid I_L,I_R)
=-\log p(I_L,I_R\mid D)-\log p(D)+C,
$$

其中 $C$ 与 $D$ 无关。在选定似然和先验模型后，负对数后验可对应匹配项与平滑项。

### Graph Cuts（图割）

课件以 Graph Cuts 为能量优化方法之一：将像素标记与邻域代价表示为图上的边权，通过最小割等操作求解特定形式的能量。对**多视差标签**常需借助 $\alpha$-expansion 等迭代近似方法；并非任意能量都能通过一次最小割获得全局最优解。

## 7. 三角测量与三维重建（3D Construction）

### Triangulation（三角测量）

给定已标定相机，以及左右图像中属于同一场景点的对应像素，可以从两个光心反投影得到两条空间射线。理想无噪声时，三维点为射线交点；实际通常通过误差最小化估计空间点。

对于校正后的标准平行双目：

$$
Z=\frac{f_xB}{d},\qquad
X=\frac{(u_L-c_x)Z}{f_x},\qquad
Y=\frac{(v_L-c_y)Z}{f_y}.
$$

这组公式通过视差与针孔反投影组合得到，是对课件双目几何和三维重建内容的标准推导；课件后半部分以流程和重建结果展示为主。

### 多视角重建

课件介绍两类数据获取方式：

- **Multiple Cameras**：多个不同位置的相机同时采集。
- **Sequence Images**：移动相机拍摄时间序列图像。

典型任务从特征对应与相机几何估计开始，通过三角测量获得三维点，再进行点云处理与表面重建。课件展示了三维物体与场景重建结果，没有系统展开 SfM、BA 等算法的公式与步骤。

## 8. 主动深度测量：结构光与激光扫描

### Structured Light（结构光）

主动投射已知编码图案（如彩色条纹），由相机拍摄物体表面上的图案形变，利用投影仪和相机之间的几何关系建立对应关系，并通过三角测量恢复三维形状。

与被动双目相比，其优势是可以向低纹理区域提供可识别的人工纹理；局限包括对环境光、表面反射特性及遮挡的敏感性。课件介绍 Li Zhang 等人的 **one-shot structured-light stereo** 思路。

### Laser Scanning（激光扫描）

课件重点是**线激光三角测量**：向物体表面投射单条激光线，通过相机识别线的位置，并利用光学三角测量恢复该线上的三维点；移动激光线或物体后，可逐步扫描完整表面。

课件以 **Digital Michelangelo Project** 展示该类扫描应用。并非所有 Laser Scanning 或 LiDAR 都采用三角测量，也存在基于 Time of Flight（飞行时间）的测距方法。

## 9. 核心概念与公式总结

| 知识点 | 关键公式 / 方法 | 主要作用 |
|---|---|---|
| 针孔投影 | $u=f_xX/Z+c_x$，$v=f_yY/Z+c_y$ | 三维到二维 |
| 视差定义 | $d=u_L-u_R$ | 左右对应点的位置差 |
| 视差与深度 | $Z=fB/d$ | 恢复深度 |
| 深度误差 | $\Delta Z\approx-Z^2\Delta d/(fB)$ | 分析深度估计精度 |
| 极线约束 | $\tilde{\mathbf p}_R^{\mathsf T}\mathbf F\tilde{\mathbf p}_L=0$ | 二维匹配搜索降为极线上的一维搜索 |
| 立体校正 | $v'_L=v'_R$ | 在同一图像行匹配 |
| SSD / SAD | 平方差 / 绝对差最小 | 局部窗口匹配 |
| NCC | 归一化相关性最大 | 亮度模式匹配 |
| 能量最小化 | $E=\alpha E_{\mathrm{data}}+\beta E_{\mathrm{smooth}}$ | 优化整张视差图 |
| 三角测量 | 对应像素反投影射线求交 | 恢复三维点 |

### 最终结论

本章的主线是：**二维投影丢失深度 → 双视角建立对应 → 极线约束缩小搜索范围 → 立体匹配得到视差 → 相机几何恢复深度 → 多视角扩展到三维重建**。结构光与线激光扫描则通过主动投射信息辅助建立对应关系，也可利用三角测量恢复三维形状。
