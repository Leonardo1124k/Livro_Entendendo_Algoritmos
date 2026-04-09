def regressive(i):
    print(i)
    if i <= 1:
        return
    else:
        regressive(i-1)
        
regressive(5)

# def regressivo(i):
#     print(i)
#     if i <= 1:
#         return
#     else:
#         regressivo(i - 1)
        
# regressivo(5)