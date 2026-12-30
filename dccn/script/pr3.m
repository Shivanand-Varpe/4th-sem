clc;
clear;
data = [1 0 1 1 0 0 1];
t = 0:0.01:1;
f = 2;
c = sin(2*pi*f*t);
psk = [];
for i = 1:length(data)
    if data(i) == 1
        psk = [psk c];
    else
        psk = [psk -c];
    end
end
plot(psk);
xlabel('time');
ylabel('amplitude');
title('PSK Modulation');
grid on;
