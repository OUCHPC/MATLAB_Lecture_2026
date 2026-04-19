%% Advanced Array Manipulation
% Concatenation and Reshaping
M1 = [1, 2]; M2 = [3, 4];
H_cat = [M1, M2];        % Horizontal concat: [1, 2, 3, 4]
V_cat = [M1; M2];        % Vertical concat: 2x2 matrix

arr = 1:6;               % [1, 2, 3, 4, 5, 6]
M_re = reshape(arr, 2, 3); % Reshape into 2x3 matrix (Column-major order)

% Logical Indexing & Filtering
data = [10, -5, 22, -1, 8];
pos_mask = (data > 0);   % Logical Array: [1, 0, 1, 0, 1]
pos_data = data(pos_mask); % Filter automatically: [10, 22, 8]

idx = find(data < 0);    % Returns indices where condition is true: [2, 4]

disp('H_cat ='); disp(H_cat);
disp('V_cat ='); disp(V_cat);
disp('M_re =');  disp(M_re);
disp('pos_data ='); disp(pos_data);
disp('idx ='); disp(idx);
