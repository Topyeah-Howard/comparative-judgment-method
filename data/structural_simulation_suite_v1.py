# -*- coding: utf-8 -*-
"""
比较级判断法 · 结构级验证测试套件 v1.0（2026-11-08）
按第 6 章"首跑计划"设计：假设先行，结果回填。
三个模拟测试 + 随机种子固定，可复现。
"""
import numpy as np

SEED = 20261108
rng = np.random.default_rng(SEED)

print("=" * 72)
print("比较级判断法 · 结构级验证测试")
print("随机种子:", SEED, "（固定，可复现）")
print("=" * 72)

# =====================================================================
# 测试一：规则聚合（一票否决）vs 算术聚合（加权平均）
# 假设 H1：在相等误杀率（false-fail）下，否决制的漏放率（false-pass）显著更低，
#          且差距集中在"单组件灾难性失败"（道具形态）层。
# 场景：合格体 = 4 组件全部 ≥ 0.5；观测 = 真值 + 噪声。
# =====================================================================
print("\n【测试一】规则聚合（一票否决）vs 算术聚合（加权平均）")
N1 = 40000
q = np.clip(rng.normal(0.62, 0.15, size=(N1, 4)), 0.01, 0.99)
truth_pass = q.min(axis=1) >= 0.5
obs = q + rng.normal(0, 0.08, size=(N1, 4))

# 方法 B：否决制（每组件独立阈值，任一不过即否决）
veto_pass = obs.min(axis=1) >= 0.5
ff_veto = ((~veto_pass) & truth_pass).mean()      # 误杀率
fp_veto = (veto_pass & (~truth_pass)).mean()      # 漏放率

# 方法 A：加权平均（等权），调阈值使误杀率与否决制相同（公平对照）
wmean = obs.mean(axis=1)
grid = np.linspace(0.40, 0.70, 3001)
best_t, best_ff = None, None
for t in grid:
    fp_pass = wmean >= t
    ff = ((~fp_pass) & truth_pass).mean()
    if best_ff is None or abs(ff - ff_veto) < abs(best_ff - ff_veto):
        best_ff, best_t = ff, t
wmean_pass = wmean >= best_t
ff_wmean = ((~wmean_pass) & truth_pass).mean()
fp_wmean = (wmean_pass & (~truth_pass)).mean()

# 道具形态层：恰有一个组件灾难性失败（≤0.30），其余全部 ≥0.70
cat = (q.min(axis=1) <= 0.30) & (np.sort(q, axis=1)[:, 2] >= 0.70)
fp_veto_cat = (veto_pass & cat).sum() / cat.sum()
fp_wmean_cat = (wmean_pass & cat).sum() / cat.sum()

print(f"  样本量 N={N1}，合格基率={truth_pass.mean():.3f}")
print(f"  误杀率（对齐）：否决制={ff_veto:.4f}  加权平均={ff_wmean:.4f}")
print(f"  漏放率：       否决制={fp_veto:.4f}  加权平均={fp_wmean:.4f}"
      f"   （比值 {fp_wmean/max(fp_veto,1e-9):.1f}x）")
print(f"  道具形态层（单组件灾难失败，n={cat.sum()}）漏放率："
      f"否决制={fp_veto_cat:.4f}  加权平均={fp_wmean_cat:.4f}")
print("  → H1", "成立" if fp_wmean > 2 * max(fp_veto, 1e-4) else "不成立",
      f"（加权平均漏放率为否决制的 {fp_wmean/max(fp_veto,1e-9):.1f} 倍）")

# =====================================================================
# 测试二：ε 失配短路 vs 永远硬判
# 假设 H2a：短路制的"承诺内错误率" ≈ 显著性水平 α（不因硬判而虚假精确）；
#      H2b：弃权集中于真值不可分辨层（|δ| 小），且总损失低于硬判。
# 场景：两候选真值差 δ（一半大差距、一半近平局），M 次带噪比较。
# =====================================================================
print("\n【测试二】ε 失配短路 vs 永远硬判")
N2, M, SIGMA, ALPHA, ABSTAIN_COST = 40000, 12, 0.5, 0.05, 0.3
delta = np.where(rng.random(N2) < 0.5,
                 rng.uniform(0.40, 0.60, N2),      # 大差距层
                 rng.uniform(0.00, 0.05, N2))      # 近平局层
obs2 = delta[:, None] + rng.normal(0, SIGMA, size=(N2, M))
mean_d = obs2.mean(axis=1)

# 短路制：从对分一致性估计 ε_max（=z·SE），ε_max < |观测差| 才承诺
half = M // 2
halves = obs2[:, :half].mean(1) - obs2[:, half:].mean(1)
sigma_hat = halves.std() * np.sqrt(half / 2.0)
se = sigma_hat / np.sqrt(M)
eps_max = 1.96 * se
commit = eps_max < np.abs(mean_d)
choice = np.sign(mean_d)
truth_sign = np.sign(delta)
err_short = (choice[commit] != truth_sign[commit]).mean()
abstain_rate = 1 - commit.mean()
abst_small = (~commit)[np.abs(delta) < 0.1].mean()
abst_large = (~commit)[np.abs(delta) >= 0.4].mean()
loss_short = (~commit & (truth_sign != 0)).sum() * ABSTAIN_COST + \
             (choice[commit] != truth_sign[commit]).sum()

# 硬判基线：永远按观测均值方向承诺
err_hard = (np.sign(mean_d) != truth_sign).mean()
err_hard_small = (np.sign(mean_d) != truth_sign)[np.abs(delta) < 0.1].mean()
loss_hard = (np.sign(mean_d) != truth_sign).sum()

print(f"  样本量 N={N2}，每次比较噪声 σ={SIGMA}，比较次数 M={M}")
print(f"  短路制：承诺内错误率={err_short:.4f}（α={ALPHA}）  弃权率={abstain_rate:.3f}")
print(f"    弃权分布：近平局层(|δ|<0.1)弃权率={abst_small:.3f}  "
      f"大差距层(|δ|≥0.4)弃权率={abst_large:.3f}")
print(f"  硬判基线：总错误率={err_hard:.4f}  其中近平局层错误率={err_hard_small:.4f}")
print(f"  总损失（错误=1，弃权={ABSTAIN_COST}）：短路制={loss_short:.0f}  硬判={loss_hard:.0f}")
h2a = abs(err_short - ALPHA) < 0.02
h2b = abst_small > abst_large * 3 and loss_short < loss_hard
print("  → H2a", "成立" if h2a else "不成立",
      f"；H2b", "成立" if h2b else "不成立")

# =====================================================================
# 测试三：差分原理（共模抑制）vs 绝对值合并
# 假设 H3a：跨语境全局排名中，比较链法显著优于绝对值直接合并；
#      H3b：比较链法残余误差 > 0（候选特异性偏差不被差分消除——"部分免疫"）。
# 场景：6 个候选，2 个语境（共享语境偏置 c 逐语境独立抽取），
#       候选特异性偏差 b（逐候选固定，比较与绝对法都无法消除），
#       锚点候选 0、1 同时出现在两个语境。比较法仅用语境内两两对决并经锚点链接。
# =====================================================================
print("\n【测试三】差分原理（共模抑制）vs 绝对值合并")
N3, R = 3000, 15
CTX = [np.array([0, 1, 2, 3]), np.array([0, 1, 4, 5])]  # 锚点 0,1
taus_abs, tau_pair, taus_anchor, taus_naive = [], [], [], []

def kendall_tau(order, truth_order):
    # order: 候选索引序列（优→劣）；truth_order 同
    rank = {c: i for i, c in enumerate(order)}
    trank = {c: i for i, c in enumerate(truth_order)}
    pairs = [(i, j) for i in range(len(order)) for j in range(i + 1, len(order))]
    agree = sum(1 for i, j in pairs
                if (rank[i] - rank[j]) * (trank[i] - trank[j]) > 0)
    dis = len(pairs) - agree
    return (agree - dis) / len(pairs)

for _ in range(N3):
    q3 = rng.normal(0, 1, 6)
    b = rng.normal(0, 0.35, 6)                 # 候选特异性偏差（不消除）
    c = rng.normal(0, 1.2, 2)                  # 语境偏置（比较法可消除）
    truth_order = list(np.argsort(-q3))

    # 绝对值法：原始分数直接跨语境合并
    s = np.empty(6)
    for k, members in enumerate(CTX):
        s[members] = q3[members] + b[members] + c[k]
    taus_abs.append(kendall_tau(list(np.argsort(-s)), truth_order))

    # 比较链法：语境内两两对决多数表决 → 语境内序 → 锚点链接合并
    ctx_rank, ctx_score = {}, {}
    for k, members in enumerate(CTX):
        wins = np.zeros(len(members))
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                dij = (q3[members[i]] + b[members[i]]) - (q3[members[j]] + b[members[j]])
                for _ in range(R):
                    if dij + rng.normal(0, 0.5) > 0:
                        wins[i] += 1
                    else:
                        wins[j] += 1
        wr = wins / (R * (len(members) - 1))
        ctx_score[k] = wr
        ctx_rank[k] = members[np.argsort(-wr)]

    # 锚点链接：用锚点在两语境的得分差求偏移
    a = list(CTX[0][:2])
    offset = np.mean([ctx_score[1][list(CTX[1]).index(x)] - ctx_score[0][i]
                      for i, x in enumerate(a)])
    merged = {x: ctx_score[0][i] for i, x in enumerate(CTX[0])}
    for i, x in enumerate(CTX[1]):
        merged[x] = ctx_score[1][i] - offset
    taus_anchor.append(kendall_tau(list(np.argsort([-merged[x] for x in range(6)])),
                                   truth_order))

    # 朴素比较（无锚点，直接拼接两语境排名——超额发行形态，作对照）
    naive = list(ctx_rank[0]) + [x for x in ctx_rank[1] if x not in CTX[0]]
    taus_naive.append(kendall_tau(naive, truth_order))

print(f"  场景数 N={N3}，语境偏置 σ_c=1.2，候选特异偏差 σ_b=0.35，每对决重复 R={R}")
print(f"  Kendall τ（对真值全局排名）：")
print(f"    绝对值直接合并 = {np.mean(taus_abs):.3f}")
print(f"    比较链法（锚点链接）= {np.mean(taus_anchor):.3f}")
print(f"    朴素拼接（无锚点）= {np.mean(taus_naive):.3f}（对照：违反同维度化的形态）")
print("  → H3a", "成立" if np.mean(taus_anchor) > np.mean(taus_abs) + 0.05 else "不成立",
      f"；H3b", "成立" if 0.3 < np.mean(taus_anchor) < 0.95 else "复核")

print("\n" + "=" * 72)
print("三项结构级测试完毕。执行者湿跑（测试四）在文档第 6 章以判例形式记录。")
