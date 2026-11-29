import serial

# (Arduino port #, baud rate, timeout)
ser = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
ser.reset_input_buffer()

while True:
    if ser.in_waiting > 0:
        line = ser.readline().decode('latin1').rstrip()
        print(line)
