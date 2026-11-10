# Shape from X：三维形状恢复

## 1. Shape from X 概述

**Shape from X** 指利用图像中的某种线索（X）推断三维形状或深度。课件重点介绍：

| 方法 | 利用的线索 | 主要输出 |
|---|---|---|
| Photometric Stereo（光度立体视觉） | 固定视角、不同光照下的亮度变化 | 表面法向量、形状 |
| Shape from Shading（明暗恢复形状） | 单幅图像的明暗变化 | 表面法向量、形状 |
| Shape from Motion（运动恢复形状） | 不同帧的特征对应与运动 | 三维运动、形状 |
| Shape from Focus / Defocus（聚焦／离焦恢复形状） | 清晰度或离焦模糊 | 深度 |
| Depth from Diffusion（光扩散恢复深度） | 扩散片引入的深度相关模糊 | 深度 |

课件还列出 Stereo Vision、Shape from Contour、Shape from Texture 等三维线索，但未在本讲展开。

---

## 2. Photometric Stereo（光度立体视觉）

### 定义与原理

在**相机和物体保持不动**时改变光照方向，利用多张图像的亮度恢复表面法向量。采用 Lambertian（朗伯）漫反射、已知光照以及适当的线性相机响应等简化假设。

在一个像素位置，可写为：

$$
I_j=\rho\,\mathbf l_j^\mathsf T\mathbf n,\qquad j=1,\ldots,m
$$

- $I_j$：第 $j$ 次照明下的像素亮度。
- $\rho$：表面漫反射系数（albedo），并将已知光源强度归一化。
- $\mathbf l_j$：第 $j$ 次光照的单位方向向量。
- $\mathbf n$：单位表面法向量。
- $m$：照明次数。

设 $\mathbf g=\rho\mathbf n$，将多次观测合并：

$$
\mathbf I=\mathbf L\mathbf g
$$

其中 $\mathbf I\in\mathbb R^m$，$\mathbf L\in\mathbb R^{m\times3}$ 的第 $j$ 行为 $\mathbf l_j^\mathsf T$。当 $\mathbf L$ 列满秩时，最小二乘解为：

$$
\mathbf g=(\mathbf L^\mathsf T\mathbf L)^{-1}\mathbf L^\mathsf T\mathbf I
$$

随后：

$$
\rho=\|\mathbf g\|_2,\qquad \mathbf n=\frac{\mathbf g}{\|\mathbf g\|_2}
$$

通常至少需要三个**线性独立**的光照方向；阴影、高光、噪声会破坏理想模型。

### 由法向量恢复表面深度

设表面为 $z=z(x,y)$，法向量 $\mathbf n=(n_1,n_2,n_3)^\mathsf T$，且 $n_3\ne0$。定义坡度：

$$
p=\frac{\partial z}{\partial x}=-\frac{n_1}{n_3},\qquad
q=\frac{\partial z}{\partial y}=-\frac{n_2}{n_3}
$$

**方法一：路径积分。** 已知参考点 $(x_0,y_0)$ 处深度 $z_0$：

$$
z(x,y)=z_0+\int_{(x_0,y_0)}^{(x,y)}(p\,dx+q\,dy)
$$

问题：对噪声敏感，且不同积分路径可能给出不同结果。

**方法二：变分优化。** 寻找与估计坡度最接近的深度场：

$$
z^*=\arg\min_z\iint_\Omega\left[(z_x-p)^2+(z_y-q)^2\right]dx\,dy
$$

令被积函数为 $F=(z_x-p)^2+(z_y-q)^2$，Euler–Lagrange 方程为：

$$
\frac{\partial}{\partial x}\left(\frac{\partial F}{\partial z_x}\right)
+\frac{\partial}{\partial y}\left(\frac{\partial F}{\partial z_y}\right)=0
$$

代入 $\partial F/\partial z_x=2(z_x-p)$、$\partial F/\partial z_y=2(z_y-q)$：

$$
2(z_{xx}-p_x)+2(z_{yy}-q_y)=0
$$

得到 **Poisson 方程**：

$$
\boxed{\nabla^2z=\frac{\partial p}{\partial x}+\frac{\partial q}{\partial y}}
$$

其中 $\nabla^2z=z_{xx}+z_{yy}$。需要结合边界条件或深度基准确定解。

**可积性（Integrability）约束**是另一个条件：若 $p=z_x$、$q=z_y$ 且二阶混合偏导连续，则

$$
\boxed{\frac{\partial p}{\partial y}=\frac{\partial q}{\partial x}}
$$

实际估计的 $p,q$ 可能因噪声不满足该条件；Poisson 优化可寻找最接近这些坡度的深度场。

---

## 3. Shape from Shading（明暗恢复形状）

### 定义

利用**单张图像**的明暗变化推断表面朝向与三维形状。若光照方向已知，亮度可以约束法向量与光照方向的夹角，但**单个亮度值不足以唯一决定三维法向量**。

因此，需要额外假设，例如法向量平滑、边界法向量已知或坡度场满足可积性。

### 正则化方法

课件给出“亮度拟合 + 邻域连续性”的目标。用统一的形式表示为：

$$
E=\sum_{x,y}\left[I(x,y)-\mathbf n(x,y)^\mathsf T\mathbf l\right]^2
+\lambda\sum_{x,y}F(x,y)
$$

其中光照强度与反射系数已按课件的简化模型归一化；$\lambda$ 为平滑权重。连续性惩罚为：

$$
\begin{aligned}
F(x,y)={}&[p(x+1,y)-p(x,y)]^2\\
&+[q(x+1,y)-q(x,y)]^2\\
&+[p(x,y+1)-p(x,y)]^2\\
&+[q(x,y+1)-q(x,y)]^2
\end{aligned}
$$

其中 $p=-n_1/n_3$，$q=-n_2/n_3$。

### 局限

- 单张图像约束不足，解可能不唯一。
- 连续性假设不适合跨越物体轮廓或不同物体直接使用。
- 仅进行平滑优化可能忽略可积性条件；其离散形式为：

$$
p(x,y+1)-p(x,y)=q(x+1,y)-q(x,y)
$$

- 实际场景的反射系数通常不恒定，也可能存在阴影和高光。

**与 Photometric Stereo 的区别：** 前者利用多次已知光照降低法向量估计歧义；Shape from Shading 主要依靠单幅亮度图像与额外先验。

---

## 4. Shape from Motion（运动恢复形状）

### 定义与流程

利用运动前后的多帧图像，通过**特征点匹配**联合推断刚体运动及三维结构。课件先分析正交投影，再分析透视投影。

刚体运动：

$$
\mathbf P'=\mathbf R\mathbf P+\mathbf T
$$

- $\mathbf P=(X,Y,Z)^\mathsf T$：运动前的三维点。
- $\mathbf P'$：运动后的三维点。
- $\mathbf R$：旋转矩阵。
- $\mathbf T$：平移向量。

### 正交投影（Orthographic Projection）

课件采用：

$$
x=X,\qquad y=Y
$$

观测到的二维坐标只能直接提供三维点的前两个分量，因此需利用跨帧对应关系估计运动与深度。课件逐步消除不必要的未知量，并通过引入参考点改用相对坐标；其中的对应点数量计数是课件特定方程设置下的未知数计数，**不应直接当作通用 SfM 的最小点数结论**。

### 透视投影（Perspective Projection）

$$
x=f\frac{X}{Z},\qquad y=f\frac{Y}{Z}
$$

$$
x'=f\frac{X'}{Z'},\qquad y'=f\frac{Y'}{Z'}
$$

其中 $f$ 为焦距，$Z,Z'$ 为前后两次的相机坐标系深度。将透视投影和刚体运动联立，利用点对应关系估计运动和结构。

**关键：** Shape from Motion 依赖图像间的运动与特征匹配；它并非利用光照变化或模糊程度恢复深度。

---

## 5. Shape from Focus / Defocus（聚焦与离焦恢复形状）

### 5.1 核心区别

- **Shape from Focus（SFF）**：改变对焦位置，寻找场景各区域最清晰时对应的深度。
- **Depth/Shape from Defocus（DFD）**：根据离焦模糊的大小和形状，结合成像模型推断深度。

课件着重讨论离焦模糊，以及 **Coded Aperture（编码孔径）** 图像中的深度图和全聚焦图像恢复。

### 5.2 Thin Lens Equation（薄透镜公式）

$$
\boxed{\frac1f=\frac1{d_o}+\frac1{d_i}}
$$

其中：

- $f$：透镜焦距。
- $d_o$：物体到透镜的距离（物距）。
- $d_i$：该物体清晰成像的位置到透镜的距离（像距）。

整理为：

$$
d_i=\frac{fd_o}{d_o-f}
$$

当物距改变时，清晰成像位置随之改变。**传感器没有位于该物体对应的清晰成像位置时，点光源会形成模糊斑而非理想点。** 模糊斑称为 **Circle of Confusion（CoC，弥散圆）**。

这一部分的因果链：

$$
\text{Depth}\longrightarrow\text{Image Position}\longrightarrow\text{Defocus Blur}
$$

反过来可尝试从模糊反推深度，但焦平面前后可能具有相近模糊量，因此仅凭模糊强度未必能唯一确定深度。

### 5.3 PSF 与深度相关的模糊核

**PSF（Point Spread Function，点扩散函数）** 描述空间中的一个理想点在图像中形成的亮度分布。失焦越明显，PSF 通常越扩散；编码孔径还能改变其形状。

在局部深度近似恒定时，课件使用卷积模型：

$$
\boxed{y=f_k*x}
$$

- $x$：潜在清晰的局部图像。
- $y$：观测到的模糊局部图像。
- $f_k$：深度候选 $k$ 对应的标定模糊核。
- $*$：卷积。

课件中的 **Calibrated Blur Kernels** 指根据相机光学参数或在已知深度下进行**标定**获得的模糊核，并非必须通过神经网络训练得到。

在一组深度候选 $k=1,\ldots,K$ 上尝试不同模糊核、进行反卷积并结合先验评估，可以选择更合理的深度。

### 5.4 两个主要挑战

1. **平滑场景与失焦模糊难以区分**：低纹理区域本身就缺少高频细节，即使清晰对焦也可能显得平滑。
2. **去模糊容易产生伪影**：反卷积可能放大噪声，在边缘周围产生 **Ringing（振铃）**。

另外，即使模糊核已知，图像反卷积仍可能是 **Ill-posed Problem（不适定问题）**：多个清晰图像候选可能与模糊观测相容。

---

## 6. Deconvolution with Prior（带先验的反卷积）

### 自然图像先验

课件指出自然图像的梯度通常较稀疏：大部分位置的梯度较小，明显变化集中在少量边缘或纹理处。利用这一规律，可以给反卷积添加正则化约束。

$$
\boxed{\hat x=\arg\min_x\left[\|f*x-y\|_2^2+\lambda\sum_i\rho(\nabla x_i)\right]}
$$

- $\|f*x-y\|_2^2$：Data Term（数据项），要求恢复图像再次模糊后接近观测。
- $\rho(\nabla x_i)$：Prior / Regularization Term（先验或正则项），约束恢复图像梯度的统计特征。
- $\lambda$：两项之间的权重。
- $\nabla x_i$：像素位置 $i$ 的图像梯度。

### 两种梯度惩罚

**Gaussian Prior（二次惩罚）：**

$$
\rho(\nabla x_i)=\|\nabla x_i\|_2^2
$$

倾向于全面压低梯度，容易使边缘过度平滑。

**Sparse Prior（稀疏梯度先验）：**

$$
\rho(\nabla x_i)=\|\nabla x_i\|_2^{0.8}
$$

更鼓励大部分梯度接近零，同时允许少量明显的梯度存在，因此更有利于保留边缘。

**结论：** 仅要求 $f*x\approx y$ 不够，还需要先验帮助在多个候选清晰图像之间作出选择。

---

## 7. Deep Discriminative Prior（深度判别式先验）

课件介绍将已训练的 **CNN 清晰/模糊二分类器** 嵌入传统盲反卷积（Blind Deconvolution）优化框架的方法，引用 CVPR 2018 和 IJCV 2019 的相关工作。

分类器对模糊图像的响应接近 $1$，对清晰图像的响应接近 $0$。设其输出为 $C(x)$，可以构造具有以下四类约束的目标：

$$
\boxed{\min_{x,k}\left[\|x*k-y\|_2^2+\lambda_k\|k\|_2^2+\lambda_g\|\nabla x\|_0+\lambda_c C(x)\right]}
$$

- $x$：待恢复清晰图像；$k$：未知模糊核；$y$：观测图像。
- 第一项：成像数据一致性。
- 第二项：模糊核的正则化。
- 第三项：$L_0$ 梯度先验，惩罚非零梯度数量。
- 第四项：CNN 判别先验，鼓励结果呈现清晰图像的特征。
- $\lambda_k,\lambda_g,\lambda_c$：相应权重。

**这里的 CNN 并不直接输出去模糊图像，而是提供可用于优化的判别式先验。** 课件展示了运动模糊、离焦模糊、Gaussian 模糊和动态场景模糊等特征响应。

---

## 8. Depth from Diffusion（光扩散恢复深度）

### 8.1 原理

在成像系统中加入 **Optical Diffuser（光扩散片）**，使光线发生散射。不同深度的场景点与扩散片之间存在不同的几何关系，因此其扩散斑大小可能不同。

$$
\text{Depth}\longrightarrow\text{Diffusion PSF}\longrightarrow\text{Blur}
$$

反过来，估计扩散斑大小并结合已知几何参数，即可恢复深度。

**区别：** Shape from Defocus 的模糊由失焦产生；Depth from Diffusion 的模糊主要由额外扩散片的散射产生。这里的 Diffusion 是**光学扩散**，不是图像生成中的 Diffusion Model。

### 8.2 光扩散几何公式

课件在针孔相机几何模型下给出：

$$
\frac1U+\frac1Z=\frac{2\tan\theta}{\cos^2\alpha\,AB}
$$

- $U$：针孔至扩散片的距离。
- $Z$：扩散片至物体点的距离（待求深度）。
- $\theta$：课件所用的散射角。
- $\alpha$：视场角。
- $AB$：扩散片上参与成像的光斑宽度。

令 $V$ 为针孔至传感器的距离，$r$ 为传感器上的扩散斑半径。根据相似三角形：

$$
r=\frac{V}{U}\frac{AB}{2}
$$

由扩散几何方程移项：

$$
AB=\frac{2UZ\tan\theta}{(U+Z)\cos^2\alpha}
$$

代回 $r$：

$$
r=\frac{VZ\tan\theta}{(U+Z)\cos^2\alpha}
$$

两边乘以 $(U+Z)\cos^2\alpha$：

$$
rU\cos^2\alpha+rZ\cos^2\alpha=VZ\tan\theta
$$

整理得到课件的深度公式：

$$
\boxed{Z=\frac{rU\cos^2\alpha}{V\tan\theta-r\cos^2\alpha}}
$$

这属于**课件给定的特定扩散模型与几何假设**；不是所有光扩散系统通用的定律。

### 8.3 扩散的卷积模型

若局部图像区域内视场角与深度近似恒定，可写成：

$$
\boxed{F=F_0\otimes D_r}
$$

- $F$：实际拍摄图像。
- $F_0$：潜在清晰图像。
- $D_r$：扩散斑半径为 $r$ 时对应的 PSF。
- $\otimes$：卷积。

从局部图像估计 $r$，再利用几何公式计算 $Z$，即可构造深度图。课件主要展示实验装置与深度恢复结果。

---

## 9. 总结与对比

| 方法 | 观测条件或附加装置 | 主要线索 | 主要困难 |
|---|---|---|---|
| Photometric Stereo | 固定场景与相机、多种已知光照 | 亮度随光照改变 | 阴影、高光、法向量积分噪声 |
| Shape from Shading | 单张图像、光照及反射假设 | 明暗变化 | 约束不足、反射率变化 |
| Shape from Motion | 多帧图像、特征对应 | 图像运动 | 匹配错误、运动和几何歧义 |
| Shape from Focus / Defocus | 已知对焦条件或标定 PSF | 清晰度与离焦模糊 | 纹理歧义、反卷积不适定 |
| Depth from Diffusion | 光扩散片及已知几何参数 | 深度相关扩散斑 | 光学标定、模糊核估计 |

### 需要掌握的核心公式

1. **光度立体亮度模型**：$I_j=\rho\,\mathbf l_j^\mathsf T\mathbf n$。
2. **由法向量恢复坡度**：$p=-n_1/n_3$，$q=-n_2/n_3$。
3. **Poisson 形状重建**：$\nabla^2z=p_x+q_y$。
4. **可积性约束**：$p_y=q_x$。
5. **三维刚体运动**：$\mathbf P'=\mathbf R\mathbf P+\mathbf T$。
6. **透视投影**：$x=fX/Z$，$y=fY/Z$。
7. **薄透镜公式**：$1/f=1/d_o+1/d_i$。
8. **离焦卷积模型**：$y=f_k*x$。
9. **带先验反卷积**：$\hat x=\arg\min_x[\|f*x-y\|_2^2+\lambda\sum_i\rho(\nabla x_i)]$。
10. **光扩散深度公式**：$Z=rU\cos^2\alpha/(V\tan\theta-r\cos^2\alpha)$。

**整体主线：利用图像中的光照、明暗、运动或模糊线索恢复三维形状；其中模糊类方法通常结合光学成像模型、PSF、卷积／反卷积与先验约束。**
