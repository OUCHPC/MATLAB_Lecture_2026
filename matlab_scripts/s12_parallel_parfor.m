%% Parallel Computing Example - Parallel Version
% Start a parallel pool (if not already running)
if isempty(gcp('nocreate'))
    parpool;
end

f = @(x) exp(-x.^2); % Define the function
a = 0; b = 1; % Define the limits
n = 1000000; % Number of intervals
h = (b - a) / n; % Calculate the width

tic; % Start the timer
sum2 = 0; % Initialize the sum
parfor i = 1:n % Use parfor for parallel loop
    x = a + (i - 0.5) * h;
    sum2 = sum2 + f(x);
end
result2 = h * sum2; % Calculate the result
time_parallel = toc; % Stop the timer

fprintf('Parallel result: %.10f\n', result2);
fprintf('Parallel time:   %.4f seconds\n', time_parallel);
