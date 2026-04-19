%% Data Structures: Structs and Cell Arrays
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
disp(['Average grade: ', num2str(avg_grade)]);
disp('Cell contents:');
disp(myCell);
