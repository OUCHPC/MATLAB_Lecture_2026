%% Parallel Computing Example - Serial Version
f = @(x) exp(-x.^2); % Define the function
a = 0; b = 1; % Define the limits
n = 1000000; % Number of intervals
h = (b - a) / n; % Calculate the width

tic; % Start the timer
sum1 = 0; % Initialize the sum
for i = 1:n
    x = a + (i - 0.5) * h;
    sum1 = sum1 + f(x);
end
result1 = h * sum1; % Calculate the result
time_serial = toc; % Stop the timer

fprintf('Serial result: %.10f\n', result1);
fprintf('Serial time:   %.4f seconds\n', time_serial);
