import torch

a = torch.arange(12).reshape(3, 4)
b = torch.tensor([10, 20, 30, 40])
#c = torch.tensor([10,20,30])
d = torch.tensor([[10],[20],[30]])
e = torch.tensor([[[10],[20],[30]]])
x = a + b
#y = a + c
z = a + d
w = a + e
print(a)
print(x)
#print(y)
print(z)
print(w)
