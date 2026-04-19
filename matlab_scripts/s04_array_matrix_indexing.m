%% Array/Matrix Creation and Base Indexing
% Array sequences and creation
v1 = 1:2:9;              % [1, 3, 5, 7, 9] (Start:Step:End)
v2 = linspace(0, 1, 5);  % [0, 0.25, 0.50, 0.75, 1.00]

A = [1, 2, 3; 4, 5, 6];  % 2x3 Matrix (semicolon separates rows)
B = zeros(3, 3);         % 3x3 Matrix of strictly zeros
I = eye(3);              % 3x3 Identity Matrix
R = rand(2, 2);          % 2x2 Matrix of uniform random [0,1]

% Slicing and indexing
val = A(2, 3);           % Element at Row 2, Column 3 (= 6)
first_col  = A(:, 1);    % Extract the entire first column [1; 4]
second_row = A(2, :);    % Extract the entire second row [4, 5, 6]

disp('v1 ='); disp(v1);
disp('v2 ='); disp(v2);
disp('A =');  disp(A);
disp('val ='); disp(val);
disp('first_col ='); disp(first_col);
disp('second_row ='); disp(second_row);
