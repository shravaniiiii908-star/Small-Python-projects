import array

voltage_stream = array.array('i', [230, 232, 229, 248, 231, 248, 230])
voltage_stream.append(233)
print(voltage_stream)
print("Count of 248:", voltage_stream.count(248))
print("First index position of 248:", voltage_stream.index(248))
try:
    print("After removing sensor error code 999:", voltage_stream.remove(999))
except ValueError:
    print("999 not present in array")
voltage_stream.insert(0, 220)
print("Inserted 220 at index 0", voltage_stream)
voltage_stream.reverse()
print("Newest to oldest readings:", voltage_stream)
final_list = voltage_stream.tolist()
print("Voltage Stream:", final_list)
print(type(final_list))
