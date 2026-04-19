%% Matrix Operations & Linear Algebra
M = [1, 2; 3, 4];

% Element-wise vs Matrix Operators
M_squared = M * M;       % Matrix product (Linear Algebra multiplication)
M_elem_sq = M .* M;      % Element-wise square (Notice the DOT '.')
M_div     = M ./ 2;      % Element-wise division by scalar

% Advanced Linear Algebra
M_inv   = inv(M);        % Inverse of Matrix M (M * M_inv = I)
M_det   = det(M);        % Determinant of Matrix M
M_trans = M';            % Conjugate transpose of Matrix M

% Eigenvalues and Eigenvectors
[V, D] = eig(M);         % V contains eigenvectors, D diagonal eigenvalues

disp('M_squared ='); disp(M_squared);
disp('M_elem_sq ='); disp(M_elem_sq);
disp('M_inv =');     disp(M_inv);
disp('M_det =');     disp(M_det);
disp('Eigenvectors V ='); disp(V);
disp('Eigenvalues D =');  disp(D);
