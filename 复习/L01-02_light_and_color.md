# 光与颜色：计算机视觉课程笔记

> **贯穿全章的问题：** 光源如何发光、光如何与物体作用、相机如何获得像素值，以及如何根据图像反推出表面形状与材质。

## 1. 图像形成与光的相互作用

### 图像形成（Image Formation）

光源发光 → 光在场景传播 → 与表面相互作用 → 部分光进入相机 → 镜头/快门/传感器/数模转换与后处理 → 像素值。

影响图像的主要因素：**照明强度与方向、表面几何、表面材料、周围表面、相机曝光与增益**。

### 光与物体的相互作用

| 现象 | 英文 | 含义 |
|---|---|---|
| 吸收 | Absorption | 光能被材料吸收。 |
| 漫反射 | Diffuse Reflection | 入射光沿多个方向离开表面。 |
| 镜面反射 | Specular Reflection | 光集中在镜面反射方向附近。 |
| 透射 | Transmission | 光穿过物体。 |
| 折射 | Refraction | 光通过介质界面时传播方向改变。 |
| 荧光 | Fluorescence | 吸收激发光后较快发射光，发射波长通常不同。 |
| 次表面散射 | Subsurface Scattering | 光进入材料内部、散射，再从表面射出。 |
| 磷光 | Phosphorescence | 激发停止后仍可延迟发光。 |
| 相互反射 | Interreflection | 光在场景中不同表面之间多次反射。 |

## 2. 辐射度量学（Radiometry）

**核心：用功率、方向和面积描述光的能量分布。**

### 透视缩短（Foreshortening）

表面在**垂直于观察/传播方向的平面上**的投影面积：

$$
A_{\mathrm{proj}}=A\cos\theta
$$

- $A$：实际面积；$A_{\mathrm{proj}}$：有效投影面积；$\theta$：表面法线与观察/传播方向的夹角。
- 正对时 $\theta=0$，投影最大；倾斜越大，投影越小。

### 立体角（Solid Angle）

**定义：** 从一个点观察，物体占据的三维方向范围。平面角用圆弧长度除以半径，立体角用球面面积除以半径平方。

$$
\theta_{\mathrm{plane}}=\frac{l}{r},\qquad \omega=\frac{A_{\mathrm{sphere}}}{r^2}
$$

对于距离 $r$ 处的微小平面：

$$
d\omega=\frac{dA\cos\theta}{r^2}
$$

这里 $\theta$ 是**该微小平面的法线与观察方向的夹角**，与球坐标的极角不是同一个定义。

球坐标中：$\theta$ 为从正 $z$ 轴起算的**极角**，$\phi$ 为绕 $z$ 轴的**方位角**；$d\theta,d\phi$ 分别为两个角度的微小变化。球面上的两条微小边长是 $r\,d\theta$ 和 $r\sin\theta\,d\phi$，所以

$$
dA=r^2\sin\theta\,d\theta\,d\phi
$$

$$
d\omega=\frac{dA}{r^2}=\sin\theta\,d\theta\,d\phi
$$

整个球面与半球的立体角：

$$
\Omega_{\mathrm{sphere}}=\int_0^{2\pi}\int_0^\pi\sin\theta\,d\theta\,d\phi=4\pi\ \mathrm{sr},\qquad
\Omega_{\mathrm{hemisphere}}=2\pi\ \mathrm{sr}
$$

### 四个容易混淆的物理量

| 量 | 英文 | 定义 | 单位 | 关注的问题 |
|---|---|---|---|---|
| 辐射功率 $\psi$ | Radiant Power | 单位时间传递的辐射能量 | W | 总共多少光功率？ |
| 辐射强度 $I$ | Radiant Intensity | $d\psi/d\omega$ | W/sr | 某个方向单位立体角发多少功率？ |
| 辐射亮度 $L$ | Radiance | $d\psi/(dA\cos\theta\,d\omega)$ | W/(m²·sr) | 某位置单位投影面积、单位立体角的光功率？ |
| 辐照度 $E$ | Irradiance | $d\psi/dA$ | W/m² | 某表面单位面积总共接收多少功率？ |

**辐射强度用于点光源模型**：点光源没有可分辨的发光面积，故定义中不除以光源的投影面积。

**辐射亮度中的投影面积**：在光源 $x_1$ 处计算沿 $x_1\to x_2$ 的辐射亮度，用光源表面 $dA_1\cos\theta_1$；在接收点 $x_2$ 处计算，用接收表面 $dA_2\cos\theta_2$。

### 两个面片间的辐射亮度

设 $dA_1$ 是发光面片，$dA_2$ 是接收面片，$r$ 为距离，$\theta_1,\theta_2$ 分别是两个面片法线与朝向另一面片方向的夹角。$d\psi$ 为从前者到后者传输的微小功率：

$$
d\omega_1=\frac{dA_2\cos\theta_2}{r^2}
$$

$$
L(x_1,x_1\to x_2)
=\frac{d\psi}{dA_1\cos\theta_1\,d\omega_1}
=\frac{r^2d\psi}{dA_1dA_2\cos\theta_1\cos\theta_2}
$$

- $L(\text{位置},\text{传播方向})$ 的第一个参数表示**在哪里测量**，第二个参数表示**光沿哪里传播**。
- 在真空中、光沿直线传播且无吸收/散射时，沿同一光线 **Radiance 不变**：

$$
L(x_1,x_1\to x_2)=L(x_2,x_1\to x_2)
$$

### 辐照度与入射方向

辐照度是**所有入射方向贡献的总功率除以接收面积**，本身不需要一个指定方向；但计算每个方向的贡献时需要考虑入射角。

$$
dE=L_i(x,\omega_i)\cos\theta_i\,d\omega_i
$$

$$
E(x)=\int_{\Omega^+}L_i(x,\omega_i)\cos\theta_i\,d\omega_i
$$

- $L_i$：入射 Radiance；$\omega_i$：入射方向；$\theta_i$：入射方向与表面法线的夹角；$\Omega^+$：表面上方半球。

点光源方向的辐照度：

$$
E=\frac{I\cos\theta}{r^2}
$$

这包含**距离平方反比**和**入射角余弦**两个因素。

### 圆盘面光源

半径 $R$、恒定辐射亮度 $L$ 的圆盘，正下方距离 $h$ 的平行微小接收面 $dA_0$：

$$
\cos\theta=\frac{h}{\sqrt{h^2+r^2}},\qquad dA=r\,dr\,d\phi
$$

这里 $r$ 是圆盘上的径向坐标，$\phi$ 是圆盘平面内的方位角。由 Radiance 定义及立体角关系：

$$
d^2P=L(dA\cos\theta)\frac{dA_0\cos\theta}{h^2+r^2}
=L\frac{rh^2}{(h^2+r^2)^2}\,dr\,d\phi\,dA_0
$$

对圆盘积分：

$$
\begin{aligned}
E&=\frac{1}{dA_0}\int_0^{2\pi}\int_0^R d^2P\\
&=2\pi Lh^2\int_0^R\frac{r}{(h^2+r^2)^2}\,dr\\
&=L\frac{\pi R^2}{h^2+R^2}
\end{aligned}
$$

远距离 $h\gg R$ 时，$E\approx L\pi R^2/h^2$。

### 成像平面辐照度与像素值

课件在理想镜头、无光能损失等假设下推得：

$$
E_{\mathrm{image}}=\frac{\pi}{4}L_{\mathrm{object}}\left(\frac{d}{f}\right)^2\cos^4\theta
$$

其中 $d$ 为镜头直径，$f$ 为焦距，$\theta$ 为相对于光轴的角度。$\cos^4\theta$ 说明离轴成像的辐照度下降。

曝光量与像素值：

$$
X=E\,\Delta t,\qquad Z=f_{\mathrm{camera}}(X)
$$

$\Delta t$ 为曝光时间；$f_{\mathrm{camera}}$ 为相机响应函数（Camera Response Function）。它是估计辐射量及 HDR 成像的基础。

### 光度学（Photometry）

- **Radiometry**：客观测量电磁辐射能量。
- **Photometry**：按照人眼光谱敏感度加权，测量可见光效果。
- 课件给出的基准：波长 $555\,\mathrm{nm}$ 的 $1\,\mathrm W$ 单色辐射对应 $683\,\mathrm{lm}$ 光通量。

## 3. 表面反射：BRDF、Lambertian 与 Phong

### BRDF：双向反射分布函数

**问题：** 光从某个方向照来后，表面向另一个方向反射多少？

$$
f_r(\omega_i,\omega_o)=\frac{dL_o(\omega_o)}{dE_i(\omega_i)}
$$

- $\omega_i$：入射方向；$\omega_o$：出射方向；$dL_o$：该束入射光导致的出射 Radiance；$dE_i$：该方向的入射 Irradiance。
- 单位：$\mathrm{sr}^{-1}$。

对所有入射方向积分：

$$
L_o(\omega_o)=\int_{\Omega^+}f_r(\omega_i,\omega_o)L_i(\omega_i)\cos\theta_i\,d\omega_i
$$

课件采用局部反射模型：离开一点的反射光只依赖该点入射光；暂不考虑荧光和自行发光等现象。

### Lambertian 漫反射

- **Lambertian Surface** 的 BRDF 为常数。
- 在给定光照下，出射 Radiance **不随观察方向变化**；但随光照方向变化。

课件 Lambert 定律：

$$
B(x)=\rho_d(x)\bigl(N(x)\cdot S_d(x)\bigr)
$$

$B$：课件中的 radiosity（表面出射辐射功率/面积相关量）；$\rho_d$：漫反射反照率；$N$：单位表面法线；$S_d$：光源向量（含强度）。该表达式适用于受光区域，实际应处理负点积与阴影。

### Phong 镜面高光

镜面方向由入射方向关于表面法线反射得到。真实表面的镜面反射常集中在反射方向附近，而非严格单一方向。课件使用 Phong 的镜面项近似：

$$
I_s=k_s\max\bigl(0,\cos\delta\theta\bigr)^n
$$

- $\delta\theta$：**观察方向与理想镜面反射方向的夹角**；$k_s$：镜面项强度系数；$n$：高光指数。
- $n$ 越大，偏离镜面方向时衰减越快，**高光越集中**。
- 光源位置变动主要影响**高光位置**；$n$ 主要影响**高光范围**。

组合模型：

$$
I=I_{\mathrm{diffuse}}+I_{\mathrm{specular}}
$$

严格来说，完整的 Phong Reflection Model 可以包含多个分量；课件此处重点讨论其镜面项。

## 4. 光度立体视觉（Photometric Stereo）

**目标：固定相机和物体，改变已知光照方向，利用多张照片恢复物体的表面法线、反照率和三维形状。**

### 假设

- Lambertian 物体；局部光照模型；光源方向已知。
- 相机/物体相对位置不动，只更换照明。
- 正交投影（Orthographic Projection）。

### 从亮度建立线性方程

课件的像素亮度模型：

$$
I_j(x,y)=k\rho(x,y)\bigl(N(x,y)\cdot S_j\bigr)
$$

- $j$：第 $j$ 个光照条件/第 $j$ 张照片；$(x,y)$：同一像素坐标。
- $I_j$：该像素亮度（已知）；$S_j$：已知光源向量；$N$：未知单位法向量；$\rho$：未知反照率；$k$：假设相机响应为线性比例系数。

定义

$$
g(x,y)=\rho(x,y)N(x,y),\qquad V_j=kS_j
$$

则

$$
I_j(x,y)=V_j^Tg(x,y)
$$

对一个像素把 $n$ 张图像组成方程组：

$$
\mathbf i=Vg
$$

维度：$\mathbf i\in\mathbb R^{n\times1}$；$V\in\mathbb R^{n\times3}$，第 $j$ 行为 $V_j^T$；$g\in\mathbb R^{3\times1}$。

求最小二乘解：

$$
g^*=\arg\min_g\|Vg-\mathbf i\|_2^2
$$

当 $V$ 列满秩：

$$
g^*=(V^TV)^{-1}V^T\mathbf i
$$

由 $\|N\|=1$ 且 $\rho\ge0$，可恢复：

$$
\rho=\|g\|_2,\qquad N=\frac{g}{\|g\|_2}\quad(g\ne0)
$$

### 从法线恢复曲面

把曲面表示为 $z=f(x,y)$，记 $f_x=\partial f/\partial x$，$f_y=\partial f/\partial y$。

**按课件采用的法线符号约定：**

$$
N=\frac{(f_x,f_y,1)^T}{\sqrt{f_x^2+f_y^2+1}}
$$

令 $g=(g_1,g_2,g_3)^T$，在 $g_3\ne0$ 时：

$$
f_x=\frac{g_1}{g_3},\qquad f_y=\frac{g_2}{g_3}
$$

**符号提醒：** 若按通常右手坐标系直接参数化曲面 $(x,y,f(x,y))$，向上法线常写成 $(-f_x,-f_y,1)^T$ 的归一化形式。课件使用正号约定，做题应先确认坐标/法线约定并保持一致。

沿路径 $(0,0)\to(x,0)\to(x,y)$ 积分恢复高度：

$$
f(x,y)=\int_0^x f_x(s,0)\,ds+\int_0^y f_y(x,t)\,dt+C
$$

其中 $s,t$ 为积分变量，$C=f(0,0)$ 是高度常数。**只由法向量恢复高度，整体高度偏置无法确定。**

### 可积性（Integrability）

若梯度来自一个足够光滑的曲面，则混合偏导相等：

$$
\frac{\partial f_x}{\partial y}=\frac{\partial f_y}{\partial x}
$$

代入课件表达式：

$$
\frac{\partial}{\partial y}\left(\frac{g_1}{g_3}\right)=\frac{\partial}{\partial x}\left(\frac{g_2}{g_3}\right)
$$

实测法向量有噪声，往往只能近似满足；因此对不同路径积分或采用整体优化方法恢复曲面并不简单。

### 局限性

正交相机假设、反射与光照模型简化、忽略阴影与相互反射、假设足够有效观测、法线场积分难以抗噪声。

## 5. 反过来估计光源方向

**Photometric Stereo 是已知光源求法线；这里是利用轮廓提供的法线约束来估计光源方向。**

遮挡轮廓（Occluding Contour）是物体可见表面的外边界：球体前表面挡住后表面，最外圈轮廓处的切平面包含观察方向。若观察方向作为 $z$ 轴，在正交投影下：

$$
N_z=0
$$

课件简化光照模型：

$$
I(x,y)=N(x,y)\cdot S=N_xS_x+N_yS_y+N_zS_z
$$

轮廓点上化为：

$$
I(x,y)=N_xS_x+N_yS_y
$$

利用多个轮廓像素的亮度和轮廓法线的二维方向，建立线性方程，最小二乘估计 $S_x,S_y$。**只能直接估计光源在图像平面内的投影分量，单靠这些式子不能确定 $S_z$。**

课件给出的应用：通过照片内不同物体的照明方向不一致，辅助检测合成图片。

## 6. 光谱、人眼与颜色感知

### 光谱（Spectrum）

光可按波长 $\lambda$ 表示为光谱功率分布 $P(\lambda)$。课件主要讨论约 $400\text{–}700\,\mathrm{nm}$ 的可见光范围。

表面反射光谱受**光源光谱与表面反射率**共同影响：

$$
P_{\mathrm{reflected}}(\lambda)=P_{\mathrm{incident}}(\lambda)R(\lambda)
$$

其中 $R(\lambda)$ 为光谱反射率。上式是课件所用的简化局部模型；不含复杂散射和荧光等过程。

### 视杆与视锥细胞

| 细胞 | 英文 | 主要功能 | 主要分布 |
|---|---|---|---|
| 视杆细胞 | Rods | 弱光感知，不能有效区分颜色 | 视网膜外围较多 |
| 视锥细胞 | Cones | 颜色与精细视觉，需要相对较强光照 | 中央凹高度密集 |

视神经盘处缺乏感光细胞，形成盲点。夜间不直接凝视暗星、而让其像落在视网膜偏外围区域，有时更容易看到。

三类视锥细胞的敏感度峰值在课件示意图中约为：S（短波）440 nm，M（中波）530 nm，L（长波）560 nm。**三个通道响应曲线宽且重叠，并非每类只检测一种纯色。**

### 视锥细胞是光谱滤波器

$$
R_i=\int P(\lambda)C_i(\lambda)\,d\lambda,\qquad i\in\{S,M,L\}
$$

- $P(\lambda)$：入射光谱；$C_i(\lambda)$：第 $i$ 类视锥细胞的敏感度曲线；$R_i$：该类视锥的响应值。
- 数学上是**两个函数的内积**：逐波长加权后积分；并不是沿波长滑动的卷积。

人眼把连续光谱映射为三个响应值，丢失大量光谱细节，因此存在**同色异谱（Metamerism）**：

$$
P_1(\lambda)\ne P_2(\lambda),\qquad R_i(P_1)=R_i(P_2)\quad(i=S,M,L)
$$

即不同光谱可能产生相同颜色感受。相反，相同光谱在相同视觉条件下会产生相同视锥响应。

## 7. 颜色混合与颜色空间

### 加色混合与减色混合

**加色（Additive）**：不同光源的光谱功率相加。

$$
P_{\mathrm{mix}}(\lambda)=P_1(\lambda)+P_2(\lambda)
$$

RGB 光：红+绿→黄；绿+蓝→青；红+蓝→品红。显示器、投影属于典型加色系统。课件写为 $m=Me$：$M$ 的列为原色光谱，$e$ 为强度系数，$m$ 为混合光谱。

**减色（Subtractive）**：材料吸收部分波长；在理想叠放滤光片模型中：

$$
P_{\mathrm{out}}(\lambda)=P_{\mathrm{in}}(\lambda)T_1(\lambda)T_2(\lambda)
$$

$T_i(\lambda)$ 为各层透过率。CMY（青、品红、黄）是常见减色原色；印刷、颜料涉及减色。**真实颜料有散射和多次反射，不能总用简单乘法完全描述。**

### RGB、HSV 与颜色匹配

- **RGB**：以三种原色通道强度表示颜色；适合设备与存储，但其数值距离不直接等于视觉颜色差异。
- **HSV**：Hue（色相角度）、Saturation（饱和度）、Value（明度）；是 RGB 的非线性表示，方便编辑和分割，**不增加颜色信息**。HSV 中的 $V$ 也不等同于物理光功率或人眼感知亮度。

颜色匹配实验把目标颜色与三原色混合比较：

$$
C=p_1P_1+p_2P_2+p_3P_3
$$

某些目标颜色不能由三种固定原色的**非负强度组合**匹配，可能出现 $p_2<0$。这**不是负光强**，实验中把该原色移到目标侧：

$$
C+(-p_2)P_2=p_1P_1+p_3P_3
$$

### CIE XYZ 与 xy 色度图

CIE 1931 XYZ 采用标准颜色匹配函数。常用 xy 色度坐标：

$$
x=\frac{X}{X+Y+Z},\qquad y=\frac{Y}{X+Y+Z}
$$

- $X,Y,Z$：三刺激值；$x,y$：归一化色度坐标，**不携带完整亮度信息**。
- 马蹄形曲边（Spectral Locus）表示单色光的色度；底部直线是非单色的紫红边界（Line of Purples）。
- 黑体轨迹（Black-body Locus）显示黑体温度 $T$ 改变时，光源色度沿图内曲线移动；低色温通常偏暖，高色温通常偏冷。

### 为什么不能直接用 xy 坐标距离衡量颜色差异？

CIE xy **不是感知均匀的颜色空间**。麦克亚当椭圆（MacAdam Ellipses）是在特定实验条件下，围绕基准颜色达到某个小的可辨别差异水平的区域：

- **椭圆小**：人眼对该区域的色度变化较敏感。
- **椭圆大**：达到同一辨别水平需要较大的色度坐标变化。
- **长短轴不同**：即使围绕同一基准颜色，对不同变化方向的敏感度也不同。

**椭圆是相对于中心颜色的辨别阈值区域，不代表椭圆内任意两点都绝对不可区分。**课件图中椭圆为便于观察而放大。

均匀颜色空间（Uniform Color Space）尝试使几何距离更接近人眼视觉差异；课件提到 CIE $u'v'$ 和 Lab。

### Lab 与 YUV

| 空间 | 轴 | 含义 |
|---|---|---|
| Lab | $L^*$ | 感知明度 |
| Lab | $a^*$ | 绿 ↔ 红 |
| Lab | $b^*$ | 蓝 ↔ 黄 |
| YUV | $Y$ | 亮度相关分量 |
| YUV | $U,V$ | 色度相关分量 |

课件给出的 YUV 近似式：

$$
Y\approx0.3R+0.59G+0.11B,\qquad U=B-Y,\qquad V=R-Y
$$

这些关系是课件采用的简化表示，不应不加区分地当作所有视频标准的精确换算式。

## 8. 颜色恒常性、色适应和白平衡

### 颜色恒常性（Color Constancy）

**概念：** 光源变化会改变物体反射到眼睛的光谱，但视觉系统通常仍能相对稳定地判断物体自身的颜色/反射性质。

$$
P_{\mathrm{observed}}(\lambda)=P_{\mathrm{light}}(\lambda)R_{\mathrm{surface}}(\lambda)
$$

上式表明：**观测颜色不等于物体自身反射率**；同样的像素改变可能来自光照，也可能来自物体。课件进一步讨论色适应（Chromatic Adaptation）、明度错觉和颜色恒常性。

### 白平衡（White Balance）

目标：让原本中性的白色或灰色表面，在不同光照下依然被校正为中性色。

**Von Kries 通道增益模型：**

$$
R'=k_RR,\qquad G'=k_GG,\qquad B'=k_BB
$$

有灰卡时，灰卡测量值为 $(r_w,g_w,b_w)$，课件使用：

$$
k_R=\frac1{r_w},\qquad k_G=\frac1{g_w},\qquad k_B=\frac1{b_w}
$$

使校正后的灰卡三个通道相等（若取共同目标值 $c$，增益可写成 $c/r_w,c/g_w,c/b_w$）。

没有灰卡时，课件介绍：

| 方法 | 核心假设 | 局限 |
|---|---|---|
| 灰度世界（Gray World） | 图像 RGB 三通道均值应近似相等，增益与各均值成反比。 | 大面积单色物体会破坏假设。 |
| 最亮像素（Brightest Pixel / White Patch） | 最亮区域的颜色可反映照明颜色。 | 最亮区域未必是中性色，高光和饱和会干扰。 |
| 色域映射（Gamut Mapping） | 当前图像的颜色集合与参考光照下的典型色域可通过变换对应。 | 依赖参考集合与变换约束。 |
| 统计/学习方法 | 利用图像统计或学习模型估计照明颜色。 | 结果取决于数据与模型。 |

### 混合照明

场景受多种不同颜色光源照射时，**全图统一的一组三通道增益往往不足以完成白平衡**。课件展示了基于空间变化的白平衡（Spatially Varying White Balance）方法。

## 9. 颜色在图像理解中的作用

- 颜色可帮助**目标识别（Recognition）和图像分割（Segmentation）**。
- 图像中的**亮度结构**往往保留丰富的物体形状和几何信息；仅保留颜色而抹平亮度，结构可能不清楚。
- 仅保留亮度、移除颜色后，很多形状和边缘仍可识别。

## 10. 公式速查与全章主线

| 主题 | 核心关系 |
|---|---|
| 投影面积 | $A_{\mathrm{proj}}=A\cos\theta$ |
| 立体角 | $d\omega=dA\cos\theta/r^2$ |
| 球坐标立体角 | $d\omega=\sin\theta\,d\theta\,d\phi$ |
| 辐射强度 | $I=d\psi/d\omega$ |
| 辐射亮度 | $L=d\psi/(dA\cos\theta\,d\omega)$ |
| 辐照度 | $E=d\psi/dA$ |
| 点光源辐照度 | $E=I\cos\theta/r^2$ |
| BRDF | $f_r=dL_o/dE_i$ |
| Phong 镜面项 | $I_s\propto\max(0,\cos\delta\theta)^n$ |
| 光度立体视觉 | $\mathbf i=Vg,\quad g=\rho N$ |
| 反照率与法线 | $\rho=\|g\|,\quad N=g/\|g\|$ |
| 曲面梯度（课件约定） | $f_x=g_1/g_3,\quad f_y=g_2/g_3$ |
| 梯度可积性 | $\partial_y f_x=\partial_x f_y$ |
| 感光响应 | $R_i=\int P(\lambda)C_i(\lambda)\,d\lambda$ |
| 光谱加色 | $P_{\mathrm{mix}}=P_1+P_2$ |
| xy 色度 | $x=X/(X+Y+Z),\ y=Y/(X+Y+Z)$ |
| 白平衡 | $(R',G',B')=(k_RR,k_GG,k_BB)$ |

**全章逻辑：**

1. **正向成像**：光源发出辐射 → 在空间传播 → 物体表面吸收/反射 → 镜头将辐射映射到传感器 → 像素亮度与颜色。
2. **逆向理解**：根据多次光照下的亮度，估计反照率、法线、曲面，甚至光照方向。
3. **颜色感知**：光谱通过人眼三类视锥细胞压缩为颜色响应 → 颜色模型与颜色空间 → 颜色差异、颜色恒常性和白平衡。

