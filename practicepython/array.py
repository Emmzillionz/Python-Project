def square_sum(numbers: list[int]):
    #your code here    
    result = []
    for number in numbers:
        square = number ** 2
        result.append(square)

num = [1,2,2]
res = square_sum(num)
print(res)