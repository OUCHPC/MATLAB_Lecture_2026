import re

with open('Slides.tex', 'r') as f:
    text = f.read()

# Define the replacement section
new_content = r"""    \begin{frame}{MATLAB Basics: Introduction}
        \begin{itemize}
            \item \textbf{MATLAB} (Matrix Laboratory) is a high-level language and interactive environment focused on numerical computing.
            \item \textbf{Key Features}:
            \begin{itemize}
                \item Matrices and arrays are the fundamental data types. No need to pre-declare dimensions or types.
                \item Highly optimized for linear algebra and large-scale data manipulation.
                \item Vast collections of built-in toolboxes (Signal Processing, Machine Learning, Control Systems, etc.).
            \end{itemize}
            \item \textbf{Workflow}: Provides an intuitive IDE containing the Command Window (for immediate execution), Workspace (variable inspector), and Editor (writing scripts/functions).
        \end{itemize}
    \end{frame}

    \begin{frame}[fragile]{Variables and Basic Computation}
        MATLAB handles basic arithmetic directly and supports dynamic typing for various data types (Double, Char, Logical, Cells, Structs).\par
        \begin{lstlisting}[language=Matlab]
            % Standard variables (Double precision by default)
            a = 5; b = 3;
            c = a + b;       % Addition
            d = a ^ 2;       % Power

            % Strings and formatted output
            str = 'Welcome to MATLAB';
            disp(['Result is: ', num2str(c)]);
            fprintf('a = %d, b = %d, a*b = %d\n', a, b, a*b);
            
            % Built-in functions
            val_sin = sin(pi/4);
            val_log = log(exp(2)); % Natural logarithm ln(e^2) = 2
        \end{lstlisting}
    \end{frame}

    \begin{frame}[fragile]{Array and Matrix Operations (1/2)}
        Vector and matrix creations are concise. Computations distinguish clearly between \textbf{matrix arithmetic} and \textbf{element-wise arithmetic}.\par
        \begin{lstlisting}[language=Matlab]
            % Array sequences and creation
            v1 = 1:2:9;              % [1, 3, 5, 7, 9]
            v2 = linspace(0, 1, 5);  % 5 linearly spaced points
            
            A = [1, 2; 3, 4];        % 2x2 Matrix
            B = zeros(2, 2);         % 2x2 Matrix of zeros
            I = eye(2);              % 2x2 Identity Matrix
            
            % Element-wise vs Matrix multiplication
            A_squared = A * A;       % Matrix product
            A_elem_sq = A .* A;      % Element-wise square
            A_div     = A ./ 2;      % Element-wise division
        \end{lstlisting}
    \end{frame}

    \begin{frame}[fragile]{Array and Matrix Operations (2/2)}
        MATLAB truly shines in advanced linear algebra computations with simple commands.\par
        \begin{lstlisting}[language=Matlab]
            % Basic Matrix Analytics
            A = [1, 2; 3, 4];
            
            A_inv   = inv(A);   % Inverse of Matrix A
            A_det   = det(A);   % Determinant of Matrix A
            A_trans = A';       % Conjugate transpose of Matrix A
            
            % Eigenvalues and Eigenvectors
            [V, D] = eig(A);    % V contains vectors, D contains values
            
            % Slicing and indexing (1-based index)
            first_col  = A(:, 1);  % Extract the first column
            second_row = A(2, :);  % Extract the second row
        \end{lstlisting}
    \end{frame}
    
    \begin{frame}[fragile]{Control Flow: Statements and Loops}
        MATLAB supports standard programming constructs formatted block-style like conditional statements and loops.\par
        \begin{lstlisting}[language=Matlab]
            % Conditional Statement
            x = 10;
            if x > 5
                disp('x is greater than 5');
            elseif x == 5
                disp('x equals 5');
            else
                disp('x is less than 5');
            end
            
            % Loop Construct
            total = 0;
            for i = 1:100
                total = total + i;    % Accumulate sum
            end
        \end{lstlisting}
    \end{frame}

    \begin{frame}[fragile]{Visualization: 2D Plotting}
        Below we plot typical functions, generating visualizations automatically. 
        \begin{columns}
            \begin{column}{0.5\textwidth}
                \begin{lstlisting}[language=Matlab, basicstyle=\footnotesize\ttfamily]
x = 0:0.1:2*pi;
y1 = sin(x); 
y2 = cos(x);

figure;
plot(x, y1, '-r', 'LineWidth', 2);
hold on;
plot(x, y2, '--b', 'LineWidth', 2);

xlabel('x'); ylabel('y');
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

    \begin{frame}[fragile]{Visualization: 3D Plotting}
        MATLAB easily renders surface and contour plots for 3D functions.
        \begin{columns}
            \begin{column}{0.55\textwidth}
                \begin{lstlisting}[language=Matlab, basicstyle=\footnotesize\ttfamily]
[X, Y] = meshgrid(-5:0.25:5);
R = sqrt(X.^2 + Y.^2);
Z = sin(R);

figure;
% Render a colored 3D surface
surf(X, Y, Z);
shading interp; % Smooth colors
title('3D Surface Plot');
xlabel('X-axis'); 
ylabel('Y-axis');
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

# Extract the frame starting at "MATLAB Basics: Introduction" and ending at just before "Mathematical Modelling Introduction"
pattern = re.compile(r'    \\begin\{frame\}\{MATLAB Basics: Introduction\}.*?(?=    \\begin\{frame\}\{Mathematical Modelling Introduction\})', re.DOTALL)

updated_text = pattern.sub(new_content, text)

with open('Slides.tex', 'w') as f:
    f.write(updated_text)

print("Replaced successfully!")
