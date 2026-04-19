%% Visualization: Specialized Charts & Subplots
figure;
% 2x2 grid, position 1
subplot(2, 2, 1);  
plot(rand(1,10)); title('Line');

% 2x2 grid, position 2
subplot(2, 2, 2); 
scatter(rand(1,20), rand(1,20)); 
title('Scatter');

% 2x2 grid, position 3
subplot(2, 2, 3);
bar([3, 7, 2, 5]); title('Bar');

% 2x2 grid, position 4
subplot(2, 2, 4);
histogram(randn(1,500), 15);
title('Histogram');
