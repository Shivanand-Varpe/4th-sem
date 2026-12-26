clc;
clear;
data = [1 0 1];
t = 0:0.01:1;
c = sin(2*pi*5*t);
ask = [];
for i = 1:length(data)
if data(i) == 1
ask = [ask c];
else
ask = [ask 0*c];
end
end
stem(data);
figure;
plot(ask);
