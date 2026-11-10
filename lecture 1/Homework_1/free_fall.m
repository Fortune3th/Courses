clear; clc; close all;

mdl = 'free_fall';
g = 9.8;
k = 0.1;
T1 = 10;
T2 = 50;
vT = g / k;

if ~bdIsLoaded(mdl)
    load_system(mdl);
end

set_param([mdl '/Constant'], 'Value', num2str(g));
set_param([mdl '/Gain'], 'Gain', num2str(k));
set_param([mdl '/Sum'], 'Inputs', '+-');
set_param([mdl '/Integrator'], 'InitialCondition', '0');
set_param(mdl, 'StopTime', num2str(T1), 'SolverType', 'Variable-step', 'Solver', 'ode45');

if getSimulinkBlockHandle([mdl '/v']) < 0
    add_block('simulink/Sinks/To Workspace', [mdl '/v'], 'Position', [420 60 470 100]);
    add_line(mdl, 'Integrator/1', 'v/1', 'autorouting', 'on');
end
set_param([mdl '/v'], 'VariableName', 'v', 'SaveFormat', 'Timeseries');

o1 = sim(mdl);
v1 = o1.get('v');
t1 = v1.Time;
y1 = squeeze(v1.Data);

set_param(mdl, 'StopTime', num2str(T2));
o2 = sim(mdl);
v2 = o2.get('v');
t2 = v2.Time;
y2 = squeeze(v2.Data);

set_param(mdl, 'StopTime', num2str(T1));

tt = 0 : 0.01 : T2;
vex = (g / k) * (1 - exp(-k * tt));

figure('Color', 'w', 'Name', '图1 10s')
plot(tt, vex, 'k-', 'LineWidth', 1.5)
hold on
plot(t1, y1, 'r--', 'LineWidth', 1.5)
yline(vT, 'b:', 'LineWidth', 1.2)
xline(T1, 'Color', [0.5 0.5 0.5], 'LineStyle', '-.')
grid on
box on
xlim([0 T1])
ylim([0 105])
xlabel('t / s')
ylabel('v / (m\cdot s^{-1})')
legend('解析解 v = 98(1-e^{-0.1t})', 'Simulink 仿真', '终端速度 98 m/s', 'Location', 'southeast')
title('图1  自由落体速度-时间曲线（t = 10 s）')

figure('Color', 'w', 'Name', '图2 50s')
plot(tt, vex, 'k-', 'LineWidth', 1.5)
hold on
plot(t2, y2, 'r--', 'LineWidth', 1.5)
yline(vT, 'b:', 'LineWidth', 1.2)
grid on
box on
ylim([0 105])
xlabel('t / s')
ylabel('v / (m\cdot s^{-1})')
legend('解析解 v = 98(1-e^{-0.1t})', 'Simulink 仿真', '终端速度 98 m/s', 'Location', 'southeast')
title('图2  延长至 50 s：速度趋于终端速度 98 m/s')

fprintf('\n')
fprintf('  t/s       仿真值       解析值\n')
for T = [5 10 20 30 40 50]
    if T <= T1
        vs = interp1(t1, y1, T);
    else
        vs = interp1(t2, y2, T);
    end
    va = (g / k) * (1 - exp(-k * T));
    fprintf('%5d %12.4f %12.4f\n', T, vs, va);
end

fprintf('\n')
fprintf('v(10) = %.4f m/s\n', y1(end))
fprintf('v(50) = %.4f m/s\n', y2(end))
fprintf('终端速度 = %.2f m/s\n', g / k)
