clear; clc; close all;

here = fileparts(mfilename('fullpath'));

lambda  = 0.6;
mu      = 0.4;
T       = 2000;
warm    = 0.1;
reps    = 100;
windows = [2 3];

nc = numel(windows);
Wq_sim = zeros(nc,1); Wq_ci = zeros(nc,1); rho_sim = zeros(nc,1); Lq_sim = zeros(nc,1); Pw_sim = zeros(nc,1);
Wq_th  = zeros(nc,1); rho_th  = zeros(nc,1); Lq_th  = zeros(nc,1); Pw_th  = zeros(nc,1);

fprintf('\n银行排队系统仿真（M/M/c）\n');
fprintf('到达率 lambda = %.2f 人/min，单窗口服务率 mu = %.2f 人/min，系统总服务能力 c*mu = %.2f 人/min\n', lambda, mu, 2*mu);
fprintf('单次仿真时长 %d min，重复 %d 次，前 %.0f%% 作为预热期丢弃\n\n', T, reps, warm*100);

for k = 1:nc
    c = windows(k);
    w = zeros(reps,1); u = zeros(reps,1); l = zeros(reps,1); p = zeros(reps,1);
    for r = 1:reps
        [w(r), u(r), l(r), p(r)] = simq(lambda, mu, c, T, warm, 7919*r);
    end
    Wq_sim(k)  = mean(w);
    Wq_ci(k)   = 1.96*std(w)/sqrt(reps);
    rho_sim(k) = mean(u);
    Lq_sim(k)  = mean(l);
    Pw_sim(k)  = mean(p);
    [rho_th(k), Lq_th(k), Wq_th(k), Pw_th(k)] = mmc(lambda, mu, c);
end

fprintf('             平均等待时间 Wq / min        平均排队长度 Lq / 人      单窗口利用率 rho          排队概率\n');
fprintf(' 窗口数     仿真值(95%%半宽)   理论值     仿真      理论       仿真      理论        仿真     理论\n');
for k = 1:nc
    fprintf('   %d        %7.3f(+-%.3f)   %7.3f   %7.3f   %7.3f    %7.4f   %7.4f    %6.3f   %6.3f\n', ...
        windows(k), Wq_sim(k), Wq_ci(k), Wq_th(k), Lq_sim(k), Lq_th(k), rho_sim(k), rho_th(k), Pw_sim(k), Pw_th(k));
end

fprintf('\n仿真可信度校验：\n');
for k = 1:nc
    d = abs(Wq_sim(k) - Wq_th(k));
    if d <= Wq_ci(k)
        fprintf('  %d 个窗口：仿真值与理论值之差 %.3f min，在 95%% 置信半宽 %.3f min 之内，验证通过\n', windows(k), d, Wq_ci(k));
    else
        fprintf('  %d 个窗口：仿真值与理论值相差 %.1f%%，建议增大 reps 或 T 后重跑\n', windows(k), 100*d/Wq_th(k));
    end
end

fprintf('\n窗口数由 2 增加到 3 的变化：\n');
fprintf('  平均等待时间   %.3f  ->  %.3f min   降低 %.1f%%\n', Wq_sim(1), Wq_sim(2), 100*(Wq_sim(1)-Wq_sim(2))/Wq_sim(1));
fprintf('  平均排队长度   %.3f  ->  %.3f 人    降低 %.1f%%\n', Lq_sim(1), Lq_sim(2), 100*(Lq_sim(1)-Lq_sim(2))/Lq_sim(1));
fprintf('  单窗口利用率   %.4f ->  %.4f      降低 %.1f 个百分点\n', rho_sim(1), rho_sim(2), 100*(rho_sim(1)-rho_sim(2)));
fprintf('  总服务能力     %.2f  ->  %.2f 人/min   （lambda = %.2f 人/min 不变）\n', 2*mu, 3*mu, lambda);

lbl = arrayfun(@(c) sprintf('%d 个窗口', c), windows, 'UniformOutput', false);

figure('Color', 'w', 'Position', [100 100 660 470])
bar([Wq_sim Wq_th], 0.8)
hold on
errorbar(1:nc, Wq_sim, Wq_ci, 'k', 'LineStyle', 'none', 'LineWidth', 1.1)
grid on
box on
set(gca, 'XTick', 1:nc, 'XTickLabel', lbl)
xlabel('服务窗口数量')
ylabel('平均等待时间 / min')
legend('仿真值', '理论值', 'Location', 'northeast')
title('图1  平均等待时间：2 个窗口与 3 个窗口对比')
exportgraphics(gcf, fullfile(here, 'bank_queue_fig1.png'), 'Resolution', 200)

figure('Color', 'w', 'Position', [100 100 660 470])
bar([rho_sim rho_th], 0.8)
grid on
box on
set(gca, 'XTick', 1:nc, 'XTickLabel', lbl)
xlabel('服务窗口数量')
ylabel('单窗口利用率 \rho')
ylim([0 1])
legend('仿真值', '理论值', 'Location', 'northeast')
title('图2  单窗口利用率：2 个窗口与 3 个窗口对比')
exportgraphics(gcf, fullfile(here, 'bank_queue_fig2.png'), 'Resolution', 200)

cc = 2:8;
Wq_curve = zeros(size(cc));
fprintf('\n不同窗口数下的理论值（说明收益递减，可作报告附录）：\n');
fprintf('   c      rho        Lq       Wq/min\n');
for i = 1:numel(cc)
    [rc, lc, wc] = mmc(lambda, mu, cc(i));
    Wq_curve(i) = wc;
    fprintf('%4d   %6.4f   %7.4f   %8.4f\n', cc(i), rc, lc, wc);
end

figure('Color', 'w', 'Position', [100 100 660 470])
plot(cc, Wq_curve, 'k-o', 'LineWidth', 1.4, 'MarkerFaceColor', 'w')
hold on
plot(windows, Wq_sim, 'rs', 'MarkerSize', 9, 'LineWidth', 1.6)
grid on
box on
xlabel('服务窗口数量 c')
ylabel('平均等待时间 / min')
legend('理论曲线 M/M/c', '仿真实测点', 'Location', 'northeast')
title('图3  平均等待时间随窗口数的变化：收益递减')
exportgraphics(gcf, fullfile(here, 'bank_queue_fig3.png'), 'Resolution', 200)

fprintf('\n三张图已保存到：%s\n\n', here);

function [Wq, util, Lq, Pw] = simq(lambda, mu, c, T, warm, seed)
sa = RandStream('mt19937ar', 'Seed', seed);
ss = RandStream('mt19937ar', 'Seed', seed + 7919);
t0 = warm*T;
idle = nan(1, c);
q = [];
W = [];
busy = 0;
areaQ = 0;
nWait = 0;
t = 0;
nextArr = t - log(rand(sa))/lambda;

while true
    tNext = min([nextArr, idle]);
    if tNext > T
        break
    end
    len = numel(q);
    if len > 0
        span = tNext - max(t, t0);
        if span > 0
            areaQ = areaQ + len*span;
        end
    end
    t = tNext;
    idle(idle <= t) = nan;

    if t == nextArr
        q(end+1) = t;
        nextArr = t - log(rand(sa))/lambda;
    end

    while any(isnan(idle)) && ~isempty(q)
        j = find(isnan(idle), 1);
        arr = q(1);
        q(1) = [];
        if arr >= t0
            W(end+1) = t - arr;
            if t > arr
                nWait = nWait + 1;
            end
        end
        st = -log(rand(ss))/mu;
        idle(j) = t + st;
        busy = busy + max(0, min(t + st, T) - max(t, t0));
    end
end

span2 = T - t0;
Wq = mean(W);
util = busy/(c*span2);
Lq = areaQ/span2;
Pw = nWait/max(numel(W), 1);
end

function [rho, Lq, Wq, Pw] = mmc(lambda, mu, c)
a = lambda/mu;
rho = lambda/(c*mu);
s = 0;
for n = 0:c-1
    s = s + a^n/factorial(n);
end
s = s + a^c/factorial(c)/(1-rho);
P0 = 1/s;
Pw = a^c/(factorial(c)*(1-rho))*P0;
Lq = Pw*rho/(1-rho);
Wq = Lq/lambda;
end
