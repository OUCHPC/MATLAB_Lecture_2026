import re

with open('Slides.tex', 'r') as f:
    content = f.read()

new_slides = r"""    \begin{frame}{MATLAB Basics: Introduction}
        \begin{itemize}
            \item \textbf{MATLAB} (Matrix Laboratory) is a high-level language and interactive environment focused on numerical computing.
            \item \textbf{Key Features}:
            \begin{itemize}
                \item Matrices and arrays are the fundamental data types. No need to pre-declare dimensions or types.
                \item Highly optimized for linear algebra and large-scale data manipulation.
                \item Vast collections of built-in \textbf{Toolboxes} (Signal Processing, Machine Learning, Control Systems, Optimization, etc.).
            \end{itemize}
            \item \textbf{IDE Workflow}: Provides an intuitive interface containing the \emph{Command Window} (for immediate execution), \emph{Workspace} (variable inspector), and \emph{Editor} (writing scripts/functions).
        \end{itemize}
    \end{frame}

    \begin{frame}[fragile]{Data Input/Output \& Basic Variables}
        MATLAB handles basic arithmetic directly and supports dynamic typing. You can interact with the user or read/write data easily.\par
        \begin{lstlisting}[language=Matlab, basicstyle=\footnotesize\ttfamily]
            % Standard basic variables (Double precision by default)
            a = 5; b = 3.14;       % Numbers
            str = 'MATLAB';        % Character array (String)
            
            % Console Interaction & Formatted Output
            % x = input('Enter a number: '); % Request user input
            disp(['The string is: ', str]);
            fprintf('Formatted output: a = %d, b = %.2f\n', a, b);
            
            % File I/O operations (Saving and Loading state/data)
            save('my_data.mat', 'a', 'b'); % Save variables to disk
            load('my_data.mat');           % Load variables into Workspace
            % data = readmatrix('data.csv'); % Load external CSV files
        \end{lstlisting}
    \end{frame}

    \begin{frame}[fragile]{Common Built-in \& Data Analysis Functions}
        MATLAB provides comprehensive built-in mathematical functions, particularly effective for statistical data analysis on arrays.\par
        \begin{lstlisting}[language=Matlab, basicstyle=\footnotesize\ttfamily]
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
        \end{lstlisting}
    \end{frame}

    \begin{frame}[fragile]{Data Structures: Structs and Cell Arrays}
        For heterogeneous data types (combining text, numbers, matrices), MATLAB utilizes \textbf{Structs} (structures) and \textbf{Cell Arrays}.\par
        \begin{lstlisting}[language=Matlab, basicstyle=\footnotesize\ttfamily]
            % Cell Arrays: Store different types/sizes in indexed cells
            myCell = { 'Text Data', [1, 2, 3], pi };
            textPart = myCell{1};      % Use curly braces {} to access contents
            myCell{2}(2) = 10;         % Modify the array inside the cell
            
            % Structs: Key-value paired fields
            student.name = 'Alice';
            student.age  = 21;
            student.grades = [95, 88, 92];
            
            % Accessing fields
            avg_grade = mean(student.grades);
            disp(['Student: ', student.name]);
        \end{lstlisting}
    \end{frame}

    \begin{frame}[fragile]{Array/Matrix Creation and Base Indexing}
        Vector and matrix creations are concise. Indexing in MATLAB is \textbf{1-based} and purely mathematical.\par
        \begin{lstlisting}[language=Matlab, basicstyle=\footnotesize\ttfamily]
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
        \end{lstlisting}
    \end{frame}

    \begin{frame}[fragile]{Matrix Operations \& Linear Algebra}
        Computations distinguish clearly between \textbf{matrix arithmetic} and \textbf{element-wise arithmetic}, shining in linear algebra.\par
        \begin{lstlisting}[language=Matlab, basicstyle=\footnotesize\ttfamily]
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
        \end{lstlisting}
    \end{frame}
    
    \begin{frame}[fragile]{Advanced Array Manipulation}
        Reshaping sizes and using logical indexing is heavily used to filter data efficiently without loops (Vectorization).\par
        \begin{lstlisting}[language=Matlab, basicstyle=\footnotesize\ttfamily]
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
        \end{lstlisting}
    \end{frame}

    \begin{frame}[fragile]{Control Flow \& User-Defined Functions}
        MATLAB supports standard control statements. Functions should ideally be defined in their own \texttt{.m} file or at the end of scripts.
        \begin{lstlisting}[language=Matlab, basicstyle=\footnotesize\ttfamily]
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
            
            % Function Definition (Typically at EOF or separate file)
            function [sum_val, diff_val] = myMathOps(a, b)
                sum_val  = a + b;
                diff_val = a - b;
            end
        \end{lstlisting}
    \end{frame}

    \begin{frame}[fragile]{Visualization: 2D Plotting Fundamentals}
        Plotting mathematically generated data or datasets is extremely straightforward.
        \begin{columns}
            \begin{column}{0.5\textwidth}
                \begin{lstlisting}[language=Matlab, basicstyle=\scriptsize\ttfamily]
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
                \end{lstlisting}
            \end{column}
            \begin{column}{0.5\textwidth}
                \begin{center}
                    \includegraphics[width=0.95\linewidth]{matlab_plot_2d.pdf}
                \end{center}
            \end{column}
        \end{columns}
    \end{frame}

    \begin{frame}[fragile]{Visualization: Specialized Charts \& Subplots}
        Use \texttt{subplot} to create grid matrices of plots within a single window.
        \begin{columns}
            \begin{column}{0.48\textwidth}
                \begin{lstlisting}[language=Matlab, basicstyle=\scriptsize\ttfamily]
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
                \end{lstlisting}
            \end{column}
            \begin{column}{0.52\textwidth}
                \begin{center}
                    \includegraphics[width=0.95\linewidth]{matlab_plot_subplots.pdf}
                \end{center}
            \end{column}
        \end{columns}
    \end{frame}

    \begin{frame}[fragile]{Visualization: 3D Surface \& Contour}
        MATLAB easily renders surface, mesh, and contour plots for 3D functions.
        \begin{columns}
            \begin{column}{0.55\textwidth}
                \begin{lstlisting}[language=Matlab, basicstyle=\scriptsize\ttfamily]
% Generate 2D grid coordinates
[X, Y] = meshgrid(-5:0.25:5);
% Compute Z values based on X, Y
R = sqrt(X.^2 + Y.^2);
Z = sin(R) ./ R; % Sinc function

figure;
% Render a colored 3D mapped surface
surf(X, Y, Z);
shading interp;  % Smooth colors
colormap(jet);   % Change color theme

title('3D Sinc Surface Plot');
xlabel('X-axis'); ylabel('Y-axis');
zlabel('Z-axis');
                \end{lstlisting}
            \end{column}
            \begin{column}{0.45\textwidth}
                \begin{center}
                    \includegraphics[width=0.95\linewidth]{matlab_plot_3d.pdf}
                \end{center}
            \end{column}
        \end{columns}
    \end{frame}
"""

start_marker = r'    \begin{frame}{MATLAB Basics: Introduction}'
end_marker = r'    \begin{frame}{Mathematical Modelling Introduction}'

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx != -1 and end_idx != -1:
    updated_content = content[:start_idx] + new_slides + "\n" + content[end_idx:]
    with open('Slides.tex', 'w') as f:
        f.write(updated_content)
    print("SUCCESS: File Slides.tex updated natively via python file rewrite!")
else:
    print("FAILED TO FIND MARKERS")
