# 目标跟踪

> 多维预测、校正协方差分别记为 $P_i^-$、$P_i^+$，过程噪声与观测噪声协方差分别记为 $Q_i$、$R_i$。

## 1. Tracking 的定义与任务

**Tracking（目标跟踪）**：在视频的连续帧中持续估计目标的状态，并将各帧中的观测与被跟踪目标关联起来。目标状态可以是位置、速度、尺度、姿态等。

课件列出的任务包括 **Point Tracking**（点跟踪）、**Template Tracking**（模板跟踪）、**Changing Template Tracking**（变化模板跟踪）和人体等多部件的跟踪；实现路径包括 **Tracking by Detection**（检测后关联）与 **Tracking by Matching**（依据特征/模板匹配）。

跟踪有三个核心问题：

1. **Prediction（预测）**：利用历史信息预测当前状态。
2. **Data Association（数据关联）**：判断当前帧的哪些观测属于已有目标。
3. **Correction（校正）**：利用已关联的当前观测更新状态估计。

本讲的概率滤波公式默认已经确定了相关观测；多目标场景下的数据关联仍需额外处理。

---

## 2. Bayesian Filtering（贝叶斯滤波）

### 定义与假设

- $X_i$：第 $i$ 时刻的隐藏状态随机变量；$x_i$：其取值。
- $Y_i$：第 $i$ 时刻观测随机变量；$y_i$：实际观测值。
- $y_{0:i}$：从第 $0$ 到第 $i$ 时刻的全部观测值。

目标是递归求得后验分布：

$$
p(X_i\mid y_{0:i}).
$$

**一阶 Markov 假设**：

$$
p(X_i\mid X_0,\ldots,X_{i-1})=p(X_i\mid X_{i-1}).
$$

**观测条件独立假设**：给定当前状态，当前观测与过去观测独立：

$$
p(Y_i\mid X_i,Y_0,\ldots,Y_{i-1})=p(Y_i\mid X_i).
$$

状态—观测图模型为 $X_1\to X_2\to X_3$，每个 $X_i$ 均指向其观测 $Y_i$。相应联合分布因子化：

$$
p(x_{1:T},y_{1:T})=p(x_1)\prod_{i=1}^{T}p(y_i\mid x_i)\prod_{i=2}^{T}p(x_i\mid x_{i-1}).
$$

### Prediction：由上一时刻后验得到当前先验

由全概率公式：

$$
\begin{aligned}
p(x_i\mid y_{0:i-1})
&=\int p(x_i,x_{i-1}\mid y_{0:i-1})\,dx_{i-1}\\
&=\int p(x_i\mid x_{i-1})\,p(x_{i-1}\mid y_{0:i-1})\,dx_{i-1}.
\end{aligned}
$$

其中 $p(x_i\mid x_{i-1})$ 是 **Transition Model（状态转移模型）**。

### Correction：根据当前观测更新后验

由 Bayes 定理与观测条件独立性：

$$
\begin{aligned}
p(x_i\mid y_{0:i})
&=\frac{p(y_i\mid x_i)p(x_i\mid y_{0:i-1})}{p(y_i\mid y_{0:i-1})}\\
&=\frac{p(y_i\mid x_i)p(x_i\mid y_{0:i-1})}
{\int p(y_i\mid x_i)p(x_i\mid y_{0:i-1})\,dx_i}.
\end{aligned}
$$

其中 $p(y_i\mid x_i)$ 是 **Likelihood（观测似然）**。两步递归重复进行，避免每次重新处理所有历史观测。

---

## 3. Kalman Filter（卡尔曼滤波）

**Kalman Filter（KF）**是线性高斯条件下的贝叶斯滤波：高斯分布由均值和方差/协方差确定，因此递归估计只需更新这些参数。

统一约定：上标 $-$ 代表**当前观测更新前的预测量**，$+$ 代表**当前观测更新后的校正量**。

### 一维状态与观测模型

$$
X_i=d_iX_{i-1}+w_i,\qquad w_i\sim\mathcal N(0,\sigma_{d_i}^2)
$$

$$
Y_i=m_iX_i+v_i,\qquad v_i\sim\mathcal N(0,\sigma_{m_i}^2)
$$

其中 $d_i$ 是状态转移系数，$m_i$ 是观测系数，$w_i$ 为过程噪声、$v_i$ 为观测噪声；噪声按标准 KF 假设相互独立且与先前估计误差独立。

### 一维 Prediction

根据线性期望与独立噪声的方差相加性质：

$$
\boxed{\mu_i^-=d_i\mu_{i-1}^+}
$$

$$
\boxed{(\sigma_i^-)^2=d_i^2(\sigma_{i-1}^+)^2+\sigma_{d_i}^2}
$$

这里 $\mu_i^-$、$(\sigma_i^-)^2$ 分别是预测均值、预测方差。

### 一维 Correction：高斯后验的来源

根据贝叶斯公式：

$$
p(x_i\mid y_{0:i})\propto
\exp\left[-\frac12\left(\frac{(x_i-\mu_i^-)^2}{(\sigma_i^-)^2}
+\frac{(y_i-m_ix_i)^2}{\sigma_{m_i}^2}\right)\right].
$$

展开指数中的二次型，并与高斯形式 $\exp[-(x_i-\mu_i^+)^2/(2(\sigma_i^+)^2)]$ 比较系数，得：

$$
\frac{1}{(\sigma_i^+)^2}=\frac{1}{(\sigma_i^-)^2}+\frac{m_i^2}{\sigma_{m_i}^2}
$$

$$
\frac{\mu_i^+}{(\sigma_i^+)^2}=\frac{\mu_i^-}{(\sigma_i^-)^2}+\frac{m_iy_i}{\sigma_{m_i}^2}.
$$

因此：

$$
\boxed{(\sigma_i^+)^2=\frac{\sigma_{m_i}^2(\sigma_i^-)^2}{\sigma_{m_i}^2+m_i^2(\sigma_i^-)^2}}
$$

$$
\boxed{\mu_i^+=\frac{\mu_i^-\sigma_{m_i}^2+m_iy_i(\sigma_i^-)^2}{\sigma_{m_i}^2+m_i^2(\sigma_i^-)^2}}
$$

定义 **Kalman Gain（卡尔曼增益）**：

$$
\boxed{K_i=\frac{m_i(\sigma_i^-)^2}{m_i^2(\sigma_i^-)^2+\sigma_{m_i}^2}}
$$

则校正可以更紧凑地写成：

$$
\boxed{\mu_i^+=\mu_i^-+K_i(y_i-m_i\mu_i^-)}
$$

$$
\boxed{(\sigma_i^+)^2=(1-K_im_i)(\sigma_i^-)^2}.
$$

这里 $y_i-m_i\mu_i^-$ 叫 **Innovation（新息）**，即实际观测减去预测观测。测量噪声越小，通常越依赖观测；预测不确定性越小，通常越依赖预测。

### Kalman Filter 特殊情况：在线均值与过程噪声

课件设 $d_i=m_i=1$，测量噪声方差 $\sigma_{m_i}^2=1$，初始先验方差趋于无穷大（无信息先验）。

**情况 A：过程噪声方差 $\sigma_{d_i}^2=0$。** 初次校正后 $\mu_0^+=y_0$，其后得到 $K_i=1/(i+1)$，从而：

$$
\boxed{\mu_i^+=\frac{1}{i+1}\sum_{j=0}^{i}y_j}.
$$

即 KF 退化为**所有观测的在线算术平均**。

**情况 B：过程噪声方差 $\sigma_{d_i}^2=1$。** 第一次校正仍有 $\mu_0^+=y_0$、$(\sigma_0^+)^2=1$；第二次预测方差为 $2$，故：

$$
K_1=\frac{2}{3},\qquad
\boxed{\mu_1^+=\frac{y_0+2y_1}{3}}.
$$

最新观测权重更高，原因是状态本身允许随时间发生随机变化。**过程噪声**衡量动力学预测的不确定性，**观测噪声**衡量传感器的测量不确定性。

### 多维 Kalman Filter

多维线性高斯模型：

$$
\mathbf x_i=D_{i-1}\mathbf x_{i-1}+\mathbf w_i,\qquad \mathbf w_i\sim\mathcal N(\mathbf0,Q_i)
$$

$$
\mathbf y_i=M_i\mathbf x_i+\mathbf v_i,\qquad \mathbf v_i\sim\mathcal N(\mathbf0,R_i).
$$

这里 $\mathbf x_i$ 是状态向量，$D_{i-1}$ 是状态转移矩阵，$\mathbf y_i$ 是观测向量，$M_i$ 是观测矩阵；$Q_i$、$R_i$ 分别为过程噪声与观测噪声协方差矩阵。$P_i^-$、$P_i^+$ 表示预测与校正状态协方差矩阵。

**Prediction：**

$$
\boxed{\boldsymbol\mu_i^-=D_{i-1}\boldsymbol\mu_{i-1}^+}
$$

$$
\boxed{P_i^-=D_{i-1}P_{i-1}^+D_{i-1}^{\top}+Q_i}
$$

**Correction：**

$$
\boxed{K_i=P_i^-M_i^{\top}(M_iP_i^-M_i^{\top}+R_i)^{-1}}
$$

$$
\boxed{\boldsymbol\mu_i^+=\boldsymbol\mu_i^-+K_i(\mathbf y_i-M_i\boldsymbol\mu_i^-)}
$$

$$
\boxed{P_i^+=(I-K_iM_i)P_i^-}.
$$

其中 $I$ 是单位矩阵；求逆要求新息协方差 $M_iP_i^-M_i^\top+R_i$ 可逆。这是标准 KF 的简化协方差更新形式；实际数值计算可以使用 Joseph 形式增强稳定性：

$$
P_i^+=(I-K_iM_i)P_i^-(I-K_iM_i)^\top+K_iR_iK_i^\top.
$$

**计算顺序：**选定 $D,M,Q,R$ → 给定上时刻的 $\boldsymbol\mu^+,P^+$ → 预测均值和协方差 → 获得当前观测 → 计算 $K$ → 校正均值和协方差 → 下一帧。

---

## 4. Linear Dynamic Models（线性动力学模型）

线性状态空间方程已在第 3 节给出。**四种模型不是 KF 的四个步骤**，而是根据目标运动规律选择不同的状态变量和状态转移矩阵 $D$。下面以一维运动为基础。

### Random Walk（随机游走）

$$
u_i=u_{i-1}+\varepsilon_i
$$

$u_i$ 为位置，$\varepsilon_i$ 为过程噪声。只估计位置时：

$$
D=I.
$$

### Constant Velocity（恒定速度，CV）

$$
\begin{aligned}
u_i&=u_{i-1}+\Delta t\,v_{i-1}+\varepsilon_i,\\
v_i&=v_{i-1}+\zeta_i.
\end{aligned}
$$

$u_i$ 是位置，$v_i$ 是速度，$\Delta t$ 是采样间隔。取状态为位置与速度，转移矩阵：

$$
\mathbf x_i=\begin{pmatrix}u_i\\v_i\end{pmatrix},\qquad
D=\begin{pmatrix}1&\Delta t\\0&1\end{pmatrix}.
$$

### Constant Acceleration（恒定加速度，CA）

**课件采用的简化离散模型**：

$$
\begin{aligned}
u_i&=u_{i-1}+\Delta t\,v_{i-1}+\varepsilon_i,\\
v_i&=v_{i-1}+\Delta t\,a_{i-1}+\zeta_i,\\
a_i&=a_{i-1}+\xi_i.
\end{aligned}
$$

状态包括位置、速度和加速度，课件的矩阵为：

$$
\mathbf x_i=\begin{pmatrix}u_i\\v_i\\a_i\end{pmatrix},\qquad
D_{\mathrm{slide}}=\begin{pmatrix}1&\Delta t&0\\0&1&\Delta t\\0&0&1\end{pmatrix}.
$$

**补充辨析（非课件原矩阵）**：对连续时间恒定加速度方程进行精确离散化时，位置更新包含 $\tfrac12a_{i-1}\Delta t^2$，相应矩阵为：

$$
D_{\mathrm{exact}}=\begin{pmatrix}1&\Delta t&\tfrac12\Delta t^2\\0&1&\Delta t\\0&0&1\end{pmatrix}.
$$

### Periodic Motion（周期运动）

课件从如下振荡方程出发：

$$
\frac{d^2p}{dt^2}=-p.
$$

令 $v=dp/dt$，连续时间状态取 $\mathbf u=(p,v)^\top$，得到：

$$
\frac{d\mathbf u}{dt}=A\mathbf u,
\qquad
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

使用 **Forward Euler（前向欧拉）** 离散化：

$$
\mathbf u_i\approx\mathbf u_{i-1}+\Delta t A\mathbf u_{i-1}
=(I+\Delta t A)\mathbf u_{i-1}.
$$

因此：

$$
D_{\mathrm{Euler}}=\begin{pmatrix}1&\Delta t\\-\Delta t&1\end{pmatrix}.
$$

**要点：**四种运动模型负责构建 $D$；KF 利用 $D$ 执行 Prediction，再利用观测矩阵 $M$ 和测量值执行 Correction。前向欧拉近似本身不保证长期严格周期性。

---

## 5. Multiple Model Filters（多模型滤波）

### 动机与原理

单一动力学模型在目标突然转向、加速或停下时可能失准。课件提出：**并行测试多个运动模型，根据观测似然更新模型概率，再融合各模型的状态估计**。课件比较了 **P（Position）** 与 **PV（Position + Velocity）** 模型，说明多模型融合可以兼顾运动时的响应速度和静止时的平滑性。

设共有 $r$ 个模型 $\mathcal M_1,\ldots,\mathcal M_r$：

- $\hat{\mathbf x}_i^{(j)}$：第 $j$ 个模型在第 $i$ 时刻的状态估计；
- $p_{i\mid i-1}^{(j)}$：当前观测到来前模型 $j$ 的预测概率；
- $p_i^{(j)}$：结合当前观测后的模型概率；
- $\mathcal L_i^{(j)}=p(\mathbf y_i\mid\mathcal M_j,y_{0:i-1})$：模型 $j$ 的当前观测似然。

模型概率的贝叶斯更新为：

$$
\boxed{p_i^{(j)}=\frac{\mathcal L_i^{(j)}p_{i\mid i-1}^{(j)}}{\sum_{h=1}^{r}\mathcal L_i^{(h)}p_{i\mid i-1}^{(h)}}}
$$

融合状态估计：

$$
\boxed{\hat{\mathbf x}_i=\sum_{j=1}^{r}p_i^{(j)}\hat{\mathbf x}_i^{(j)}}
$$

满足 $p_i^{(j)}\ge0$、$\sum_jp_i^{(j)}=1$。如果模型之间还建立了转移概率，可以据此预测 $p_{i\mid i-1}^{(j)}$；**完整 IMM（交互式多模型）**还包含模型间状态混合，本课件没有详细展开。

---

## 6. Appearance Model（外观模型）

**Motion Model** 主要描述目标如何移动；**Appearance Model（外观模型）**描述目标在图像中如何表现，帮助判断当前观测是否属于正在跟踪的目标。

课件介绍 Jepson、Fleet 与 El-Maraghi 的 **Robust Online Appearance Models for Visual Tracking（CVPR 2001）**，用三个竞争性成分解释目标区域的外观：

1. **Stable Model（稳定外观）**：用具有均值和协方差的高斯模型描述相对稳定的外观。
2. **Wandering Model（变化外观）**：利用相邻两帧的外观/运动信息适应短期变化，并在稳定模型失效后辅助重建。
3. **Outlier / Lost Model（异常外观）**：用均匀分布建模异常观测，避免其直接污染稳定模型。

课件提出使用 **Online EM（在线 EM）**，依据最近的外观数据迭代估计模型归属并更新参数；并未推导详细的 EM 更新公式。

---

## 7. Particle Filter（粒子滤波）

### 为什么需要粒子滤波

标准 KF 用单峰高斯近似后验，难以表示明显的多峰分布和更复杂的非线性、非高斯状态估计问题。课件先展示分布传播图，再引出用**一组加权样本**代替固定参数形式的概率分布。

### 加权粒子表示

$$
\boxed{p_f(x)=\sum_{j=1}^{N}w^{(j)}\delta(x-u^{(j)})}
$$

- $N$：粒子数量；
- $u^{(j)}$：第 $j$ 个粒子的状态；
- $w^{(j)}$：该粒子的概率权重，$w^{(j)}\ge0$ 且 $\sum_jw^{(j)}=1$；
- $\delta$：Dirac Delta，用于表示样本位置的点质量。

### Prediction：传播粒子

设动力学为 $x_i=f(x_{i-1})+\varepsilon_i$，其中 $f$ 允许非线性，$\varepsilon_i$ 是过程噪声：

$$
\boxed{x_i^{(j)}=f(x_{i-1}^{(j)})+\varepsilon_i^{(j)}}
$$

### Correction：根据似然更新权重

在**由状态转移分布采样**且尚未重采样的基本情形下：

$$
\tilde w_i^{(j)}=w_{i-1}^{(j)}p(y_i\mid x_i^{(j)})
$$

$$
\boxed{w_i^{(j)}=\frac{\tilde w_i^{(j)}}{\sum_{h=1}^{N}\tilde w_i^{(h)}}}.
$$

越能解释当前观测的粒子，权重越大。

### Resampling（重采样）与粒子退化

多轮迭代后可能出现**权重退化（Weight Degeneracy）**：仅少量粒子拥有较大权重。按权重进行有放回抽样、将新样本权重重置为 $1/N$，可缓解这一问题；但频繁重采样又可能导致粒子多样性不足（Sample Impoverishment，粒子贫化）。

课件给出 **Effective Sample Size（有效粒子数）**：

$$
\boxed{N_{\mathrm{eff}}=\frac{1}{\sum_{j=1}^{N}(w_i^{(j)})^2}}
$$

典型的自适应规则是 $N_{\mathrm{eff}}<N/2$ 时重采样。

### 状态估计与流程

按粒子权重求加权均值：

$$
\boxed{\hat x_i=\sum_{j=1}^{N}w_i^{(j)}x_i^{(j)}}.
$$

基本流程为：**初始化粒子 → Prediction（传播）→ Correction（似然更新、归一化）→ 状态估计 → 检查有效粒子数 → 必要时 Resampling → 下一帧**。

课件最后展示了 **Contour、Head、Leaf、Hand Tracking** 等应用。多峰分布下，简单加权均值未必对应高概率状态；粒子数量较大时也会带来计算开销。

---

## 8. 总结

| 方法 | 概率表示 | 主要功能 | 课件关键点 |
|---|---|---|---|
| Bayesian Filtering | 一般概率密度 | 递归预测与校正 | 转移积分、Bayes 更新 |
| Kalman Filter | 单个高斯（均值、协方差） | 线性高斯状态估计 | Prediction、Kalman Gain、Correction |
| Linear Dynamic Models | 状态方程与转移矩阵 | 描述目标如何运动 | RW、CV、CA、Periodic 的 $D$ |
| Multiple Model Filters | 多模型与模型概率 | 应对运动模式变化 | 似然更新权重、加权融合 |
| Appearance Model | 目标视觉特征的概率模型 | 适应外观变化、拒绝异常 | Stable、Wandering、Outlier、Online EM |
| Particle Filter | 加权样本集合 | 非高斯/多峰的递归估计 | 传播、重加权、重采样、$N_{\mathrm{eff}}$ |
