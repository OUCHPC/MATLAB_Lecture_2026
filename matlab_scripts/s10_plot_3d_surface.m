%% Visualization: 3D Surface & Contour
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
