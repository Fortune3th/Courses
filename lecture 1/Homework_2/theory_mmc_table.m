clear; clc;

fprintf('\nM/M/c 理论值表：lambda = 0.6 人/min，mu = 0.4 人/min\n\n');
fprintf('  c     rho       Lq      Wq/min    Pw\n');
for c = 2:8
    [rho, Lq, Wq, Pw] = mmc(0.6, 0.4, c);
    fprintf('%3d  %6.4f  %7.4f  %8.4f  %6.4f\n', c, rho, Lq, Wq, Pw);
end

[~, ~, Wq2, ~] = mmc(0.6, 0.4, 2);
[~, ~, Wq3, ~] = mmc(0.6, 0.4, 3);
fprintf('\n窗口 2 -> 3：平均等待时间 %.4f -> %.4f min，降低 %.1f%%\n', Wq2, Wq3, 100*(Wq2-Wq3)/Wq2);
fprintf('单窗口利用率 %.4f -> %.4f，降低 25.0 个百分点\n\n', 0.75, 0.50);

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
