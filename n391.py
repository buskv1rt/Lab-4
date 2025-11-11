while True:
    try:
        s = input()
        if not s:
            break
        numbers = []
        num = ''
        for ch in s + ' ':         
            if ch.isdigit():
                num += ch
            elif num:
                numbers.append(num)
                num = ''
        print(', '.join(numbers))
    except EOFError:
        break