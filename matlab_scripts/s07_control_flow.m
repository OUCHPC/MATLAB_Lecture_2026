%% Control Flow & User-Defined Functions
% If-Else Statement
x = 10;
if x > 15
    disp('Large');
elseif x == 10
    disp('Exact Match');
else
    disp('Small');
end

% For and While Loops
for i = 1:5
    fprintf('%d ', i^2); % Prints squares: 1 4 9 16 25
end
fprintf('\n');

% Call the function defined below
[s, d] = myMathOps(8, 3);
fprintf('sum = %d, diff = %d\n', s, d);

%% Function Definition (Typically at EOF or separate file)
function [sum_val, diff_val] = myMathOps(a, b)
    sum_val  = a + b;
    diff_val = a - b;
end
