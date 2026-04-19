%% Data Input/Output & Basic Variables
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
