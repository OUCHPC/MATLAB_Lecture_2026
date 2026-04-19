%% Visualization: 2D Plotting Fundamentals
x = 0:0.1:2*pi;
y1 = sin(x); 
y2 = cos(x);

figure;
plot(x, y1, '-r', 'LineWidth', 2);
hold on; % Layer multiple plots
plot(x, y2, '--b', 'LineWidth', 2);

% Labelling and styling
xlabel('x-axis'); ylabel('Amplitude');
title('Sine and Cosine');
legend('sin(x)', 'cos(x)');
grid on;
