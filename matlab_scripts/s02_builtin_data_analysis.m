%% Common Built-in & Data Analysis Functions
% Standard Math Functions
val_sin = sin(pi/4);
val_log = log(exp(2));     % Natural log: ln(e^2) = 2
val_rd  = round(3.7);      % Round to nearest integer (= 4)

% Statistical & Data Analysis (Column-wise by default for matrices)
data = [1, 5, 3; 
        2, 4, 6];
        
sys_mean  = mean(data);    % Mean of each column: [1.5, 4.5, 4.5]
sys_max   = max(data(:));  % Maximum of entire matrix (= 6)
sys_sum   = sum(data, 2);  % Sum along rows (Dimension 2)
sys_std   = std(data);     % Standard deviation column-wise

disp('val_sin ='); disp(val_sin);
disp('val_log ='); disp(val_log);
disp('val_rd =');  disp(val_rd);
disp('sys_mean ='); disp(sys_mean);
disp('sys_max =');  disp(sys_max);
disp('sys_sum =');  disp(sys_sum);
disp('sys_std =');  disp(sys_std);
