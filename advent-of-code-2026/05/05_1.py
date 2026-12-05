with open('input.txt') as f:
    data = f.read()

data = data.split(' ')
nums = set()
value = 0          

def check(value, pressed_value):
    pressed_value = pressed_value.strip('[]')
    if '*' in pressed_value:
        value *= int(pressed_value.strip('*'))
    elif '/' in pressed_value:
            value //= int(pressed_value.strip('/'))
    elif '->' in pressed_value:
                new_values =''
                source, replaced = pressed_value.split('->')
                for i in str(value):
                    if source == i:
                        new_values += replaced
                    else:
                        new_values += i
                value = int(new_values)
    elif pressed_value == 'oct':
        value = int(oct(value)[2:])
    elif pressed_value == 'bksp':
        if len(str(value)) == 1:
            value = 0
        else:
            value = int(str(value)[:-1])
    else:
        value = int(str(value) + pressed_value)
    return value

for first_press in data:
    value = 0
    value = check(value, first_press)
    if value not in nums:
        nums.add(value)
    for second_press in data:
        second_value = value
        second_value = check(second_value, second_press)
        if second_value not in nums:
            nums.add(second_value)
        for third_press in data:
            third_value = second_value
            third_value = check(third_value, third_press)
            if third_value not in nums:
                nums.add(third_value)

print(sum(nums))