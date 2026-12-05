with open('input.txt') as f:
    data = f.read()

data = data.split(' ')
nums = set()
queue = [0]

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

while queue:
    actual_value = queue.pop(0)
    nums.add(actual_value)
    for pressed in data:
        displayed_value = check(actual_value, pressed)
        if displayed_value > 9999:
            continue
        if displayed_value not in nums:
            queue.append(displayed_value)
            nums.add(displayed_value)
            
print(sum(nums))