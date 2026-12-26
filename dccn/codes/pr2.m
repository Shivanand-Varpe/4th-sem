clc;
clear;
data = [1 0 1 1 1 0 0 1];
t = 0:0.01:1;
f0 = 1;
f1 = 5;
c0 = sin(2*pi*f0*t);
c1 = sin(2*pi*f1*t);
fsk = [];
for i = 1:length(data)
    if data(i) == 1
        fsk = [fsk c1];
    else
        fsk = [fsk c0];
    end
end
plot(fsk);
xlabel('time');
ylabel('amplitude');
title('FSK Modulation');
grid on;
